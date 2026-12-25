# Set D2: pin the container's Python packages (sonnet, mechanical)

Working directory `/home/user/ctipilot`. Read `work/platform-review-2026-12-25/wave2/I.md` idea 3 and `.claude/hooks/setup-deps.sh`. Blank the reader keys: `export JINA_API_KEYS= JINA_API_KEY=`.

The hook installs unpinned packages in every fresh container. Pin them.

1. Write `tools/requirements.txt` with the exact versions installed now for the packages the hook installs and their dependencies (`pip freeze` filtered to that set). No new package.
2. Change `.claude/hooks/setup-deps.sh` to install from that file. If the pinned install fails, it must still leave a working container: fall back to the old unpinned install and print one clear warning line. Keep the script's other behaviour as it is.
3. Prove it: create a fresh virtual environment under `/tmp`, run the pinned install there, import each package, and run `python3 tools/test_fetch_source_extract.py` with that interpreter. Then run the hook script itself once in this container and confirm it exits 0 and prints no error.
4. Edit only those two files. Do not commit. Write `work/platform-review-2026-12-25/wave2/D2.md` (what you pinned, the proof output in a few lines) and return at most 8 lines. If the fresh install fails, restore the hook with `git checkout -- .claude/hooks/setup-deps.sh`, delete the requirements file and say why.
