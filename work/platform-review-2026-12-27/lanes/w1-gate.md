# Lane gate, wave 1: all gates pass, the browser check was skipped

Run on 2026-12-27 on the working tree as it stood (uncommitted changes included), with empty JINA keys.

## Results

| Gate | Exit | Result line |
|---|---|---|
| compose_prompts.py --check | 0 | 4 files in-sync (cti-run.md, verification.md, cti-research.md, cti-verification.md) |
| state_edit.py check | 0 | state/cves_seen.json and sources/sources.json canonical |
| adr.py check | 0 | 64 records, 0 problems |
| check_run.py --all (64 s) | 0 | 37 pass, 0 warn, 0 fail, 30 acknowledged |
| site/build.py (53 s) | 0 | site size: 393.2 MiB in 20201 files. No warning line. entries=1319, writes=17342, skips=2859 |
| site/test_build.py (7 s) | 0 | All tests passed. |

No WARN and no FAIL line in any gate.

## Browser check: skipped, not run

- Output line: "skip browser check: browser check skipped: no browser starts here". It did not hang.
- Cause: the macOS sandbox denies Chromium's Mach port registration. Chromium exits with SIGTRAP: "FATAL: mach_port_rendezvous_mac.cc:159 bootstrap_check_in ... Permission denied (1100)".
- Playwright is found (global, chromium_headless_shell-1260). Binding 127.0.0.1 works. Installation is not the problem.
- To run it, the operator or a session outside the sandbox runs: python3 site/test_build.py
- "All tests passed" therefore says nothing about layout or browser behavior.

## Side effects and blocked hosts

- git status (without work/platform-review*) is identical before and after the runs: 35 lines. The runs changed or created no file.
- The sandbox denied an outbound call to www.google.com:443 during check_run.py --all and to api.github.com:443 during site/build.py. Neither changed an exit code. I did not trace which step makes them.

## Skills

None used. There was no gate failure for engineering:debug to name.
