// ctipilot plugin for OpenCode. Tested with OpenCode 2.6.7 (npm @opencode/cli). Claude Code never loads it.
//
// It does under OpenCode what two Claude Code settings do:
//
// 1. `omitClaudeMd: true` in .claude/agents/<name>.md: that sub-agent starts without CLAUDE.md. OpenCode gives
//    CLAUDE.md to every agent and has no switch per agent, so the `context` hook cuts the CLAUDE.md part out
//    of the system prompt of the agents named below. The files of `instructions` in opencode.jsonc
//    (.opencode/instructions/harness.md) stay.
// 2. The PreCompact hook of .claude/settings.json: the compaction request gets what
//    .claude/hooks/precompact.sh prints. The script is run, so its text exists once.
//
// EXPERIMENTAL upstream: point 1 reads `metadata.experimental.instructions` of a system part, which the
// OpenCode documentation marks "experimental and may change"
// (https://opencode.ai/docs/build/plugins/server/, § Model requests, read 2026-12-31 for 2.6.7).
// So both hooks fail soft. Whatever is not as expected leaves the request as OpenCode built it: a sub-agent
// then reads CLAUDE.md as well (about 32 KB more per request), and a compaction loses the script's lines.
// After an OpenCode update, run one fire with CTIPILOT_PLUGIN_TRACE=<file>: the plugin then appends one JSON
// line per hook call (which agent, which CLAUDE.md it cut, how much text the compaction got). A sub-agent
// line with an empty `cut` means that point 1 no longer works.
import { Plugin } from "@opencode/plugin"
import { execFileSync } from "node:child_process"
import { appendFileSync } from "node:fs"

// The agents whose definition says `omitClaudeMd: true`. GENERATED LINE: tools/harness_files.py --write
// rewrites it from .claude/agents/*.md, and --check fails when it differs. Do not edit it by hand.
const OMIT_CLAUDE_MD = new Set<string>(["cti-research", "cti-verification"])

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

// The text of the `core/instructions` source without the parts that came from a CLAUDE.md.
// undefined when there is nothing to cut or the text is not laid out as expected.
function withoutClaudeMd(text: string): { kept: string; cut: string[] } | undefined {
  const marks = [...text.matchAll(SOURCE_LINE)]
  if (marks.length === 0) return undefined
  let kept = text.slice(0, marks[0].index)
  const cut: string[] = []
  marks.forEach((mark, i) => {
    const end = i + 1 < marks.length ? marks[i + 1].index : text.length
    const path = mark[1].trim()
    if (path.split(/[\\/]/).pop() === "CLAUDE.md") cut.push(path)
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
        if (!OMIT_CLAUDE_MD.has(event.agent)) return
        const seen: string[] = []
        for (const part of event.system as any[]) {
          const list = part?.metadata?.experimental?.instructions
          if (!Array.isArray(list) || typeof part.text !== "string") continue
          for (const item of list) {
            if (item?.key !== "core/instructions" || typeof item.text !== "string") continue
            const at = part.text.indexOf(item.text)
            const found = withoutClaudeMd(item.text)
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
        if (OMIT_CLAUDE_MD.has(event.agent)) return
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
