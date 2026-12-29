# Contributing

Fork the repository and create a branch from main. Keep one behavior change per pull request. Describe the problem, a reproduction and how the change was tested. Include before and after screenshots for interface work with private data removed.

Build with `cmd /c .\build-blood.cmd`. For UI changes also run `python headless.py blood` on Windows with Pillow and pywin32 installed. Unit tests live next to their Blood definitions. Use local fixtures for provider tests. Never submit real transcripts, credentials, usage snapshots or environment files.

## Code map

- native/main.blood owns the view, input and worker queues.
- native/session.blood owns per-project profiles and threads.
- native/jobs.blood runs Git and local CLIs.
- native/gateway.blood handles HTTP chat and response parsing.
- native/usage.blood tracks provider measurements and native/usage_view.blood renders them.

Keep stored provider IDs stable. Append new IDs and migrate old profiles before changing the catalog length. Include provenance and license terms for new artwork.

Priority work includes cancellable agent processes, crash-safe recovery and isolated worktrees. Performance changes need reproducible before and after measurements on the same machine with equivalent output.
