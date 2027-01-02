// ctipilot plugin for OpenCode. Tested with OpenCode 2.6.7 (npm @opencode/cli). Claude Code never loads it.
//
// It does under OpenCode what two Claude Code settings do:
//
// 1. `omitClaudeMd: true` in .claude/agents/<name>.md: that sub-agent starts without the project
//    instruction file. OpenCode gives AGENTS.md to every agent and has no switch per agent, so the `context`
//    hook cuts the AGENTS.md part out of the system prompt of the agents named below. The harness sheet
//    (.opencode/instructions/harness.md, named under `instructions` in opencode.jsonc) stays. The index of the
//    project memory (memory/MEMORY.md, also under `instructions`) is cut with AGENTS.md: under Claude Code only
//    the main agent gets it.
// 2. The PreCompact hook of .claude/settings.json: the compaction request gets what
//    .claude/hooks/precompact.sh prints. The script is run, so its text exists once.
//
// EXPERIMENTAL upstream: point 1 reads `metadata.experimental.instructions` of a system part, which the
// OpenCode documentation marks "experimental and may change"
// (https://opencode.ai/docs/build/plugins/server/, § Model requests, read 2026-12-31 for 2.6.7).
// So both hooks fail soft. Whatever is not as expected leaves the request as OpenCode built it: a sub-agent
// then reads AGENTS.md as well (about 32 KB more per request), and a compaction loses the script's lines.
// After an OpenCode update, run one fire with CTIPILOT_PLUGIN_TRACE=<file>: the plugin then appends one JSON
// line per hook call (which agent, which project file it cut, how much text the compaction got). A sub-agent
// line with an empty `cut` means that point 1 no longer works.
import { Plugin } from "@opencode/plugin"
import { execFileSync } from "node:child_process"
import { appendFileSync } from "node:fs"

// The sub-agents that start without the project instruction file. GENERATED LINE: tools/harness_files.py
// --write rewrites it from agents/*.md and config/harnesses.yaml (the roles whose Claude Code definition says
// `omitClaudeMd: true`), and --check fails when it differs. Do not edit it by hand.
const WITHOUT_PROJECT_FILE = new Set<string>(["cti-research", "cti-verification"])

// The project instruction file. OpenCode reads AGENTS.md. Where none exists it reads CLAUDE.md in its place,
// so that name is cut as well. MEMORY.md is the index of the project memory, for the main agent only.
const PROJECT_FILES = new Set<string>(["AGENTS.md", "CLAUDE.md", "MEMORY.md"])

// OpenCode starts each instruction file with this line, followed by the file's text.
const SOURCE_LINE = /^Instructions from: (.+)$/gm
const PRECOMPACT = ".claude/hooks/precompact.sh"

function trace(row: Record<string, unknown>): void {
  const file = process.env.CTIPILOT_PLUGIN_TRACE
  if (!file) return
  try {
    appendFileSync(file, JSON.stringify(row) + "\n")
  } catch {
    // a trace that cannot be written is no reason to touch the request
  }
}

// The text of the `core/instructions` source without the parts that came from a project instruction file.
// undefined when there is nothing to cut or the text is not laid out as expected.
function withoutProjectFile(text: string): { kept: string; cut: string[] } | undefined {
  const marks = [...text.matchAll(SOURCE_LINE)]
  if (marks.length === 0) return undefined
  let kept = text.slice(0, marks[0].index)
  const cut: string[] = []
  marks.forEach((mark, i) => {
    const end = i + 1 < marks.length ? marks[i + 1].index : text.length
    const path = mark[1].trim()
    if (PROJECT_FILES.has(path.split(/[\\/]/).pop() ?? "")) cut.push(path)
    else kept += text.slice(mark.index, end)
  })
  return cut.length > 0 ? { kept, cut } : undefined
}

export default Plugin.define({
  id: "ctipilot",
  async setup(ctx) {
    const directory: string = (ctx as any).location?.directory ?? process.cwd()

    await ctx.session.hook("context", (event) => {
      try {
        if (!WITHOUT_PROJECT_FILE.has(event.agent)) return
        const seen: string[] = []
        for (const part of event.system as any[]) {
          const list = part?.metadata?.experimental?.instructions
          if (!Array.isArray(list) || typeof part.text !== "string") continue
          for (const item of list) {
            if (item?.key !== "core/instructions" || typeof item.text !== "string") continue
            const at = part.text.indexOf(item.text)
            const found = withoutProjectFile(item.text)
            if (at < 0 || !found) continue
            part.text = part.text.slice(0, at) + found.kept + part.text.slice(at + item.text.length)
            seen.push(...found.cut)
          }
        }
        trace({ hook: "context", agent: event.agent, cut: seen })
      } catch (error) {
        trace({ hook: "context", agent: (event as any)?.agent, error: String(error) })
      }
    })

    await ctx.session.hook("compaction", (event) => {
      try {
        // A sub-agent's rules are its definition, and that is its system prompt: it survives a compaction.
        if (WITHOUT_PROJECT_FILE.has(event.agent)) return
        const text = execFileSync("bash", [PRECOMPACT], {
          cwd: directory,
          encoding: "utf8",
          timeout: 15_000,
          stdio: ["ignore", "pipe", "ignore"],
        }).trim()
        if (text) event.system.push({ type: "text", text })
        trace({ hook: "compaction", agent: event.agent, added: text.length })
      } catch (error) {
        trace({ hook: "compaction", agent: (event as any)?.agent, error: String(error) })
      }
    })
  },
})
