# Vela

A native Windows workspace for running local coding agents and chatting with models in your project folder. Written in [Blood](https://github.com/anomalyco/blood). Early preview for Windows 11 x64.

[Build status](https://github.com/govu/vela/actions/workflows/windows.yml) · [Guía en español](BLOOD.md) · [Contributing](CONTRIBUTING.md)

![Vela start screen](docs/blood-home.png)

## First session

1. Install Git and sign in to a supported local CLI (Codex, Claude Code or Gemini CLI). Alternatively run an OpenAI-compatible server such as Ollama.
2. [Build from source](#build-from-source) or extract the [portable archive](https://github.com/govu/vela/releases). Keep brand, fonts, marks and Sky.png beside the executable.
3. Open PowerShell in a trusted project directory. Run `& "C:\path\to\VelaBlood.exe"`. The current directory determines where agents run.
4. Select the provider name. For HTTP, enter your model ID and the **name** of an environment variable for the key. Keep secrets out of the URL. Save and press Ctrl+Enter to send.

CLI agents start in read-only or plan mode. Editing is opt-in. Each CLI request starts a new process without session resume. HTTP chat has no file tools and sends contiguous conversation history for the same provider and endpoint. A connection test sends a real prompt and may incur charges.

## Understand your usage

Open **Usage** with Ctrl+U. The current folder has its own counters. Vela reads Codex JSON events and compatible chat usage fields. Only OpenRouter responses from its built-in URL contribute reported USD costs. Limits show the last HTTP rate-limit headers when available. These snapshots do not track subscription renewals. Attempts include connection tests and failures.

![Limits from a local test fixture, not account data](docs/blood-limits.png)

## Build from source

Install Python 3, [Blood 0.0.25](https://github.com/anomalyco/blood/releases/tag/v0.0.25), LLVM with Clang and lld-link, Visual Studio C++ build tools and a Windows SDK. See [Windows prerequisites](https://github.com/anomalyco/blood/blob/v0.0.25/docs/windows-bootstrap.md).

```powershell
git clone https://github.com/govu/vela.git
Set-Location vela
cmd /c .\build-blood.cmd
```

The build uses the dependency revisions in native/package.lock. Python 3 embeds the Windows icon during packaging. Install Pillow and pywin32, then run `python headless.py blood`. This test needs a Windows graphics session and a 1120 by 740 client area. It uses a temporary profile, a loopback fixture and a separate desktop.

## Customize

Choose one of eight palettes, choose Geist, system or Geist Mono, adjust line spacing and reading width or reduce motion. For a custom build, change native/palette.blood or replace Sky.png. Provider art is mapped in [marks/SOURCES.md](marks/SOURCES.md).

![Appearance](docs/blood-appearance.png)

## Preview boundaries

Vela writes drafts, conversations, settings and usage in plaintext under %LOCALAPPDATA%\VelaBlood on normal exit. Allow a running turn to finish before closing. There is no process cancellation or crash recovery yet. Git views list changes, recent commits and worktrees. The app does not create worktrees or include a terminal. No ADEMark score is claimed.

## License

Vela code is MIT. Geist is under [SIL OFL](fonts/Geist-OFL.txt). See [Blood notices](notices/THIRD-PARTY-NOTICES.md) and [icon sources](marks/SOURCES.md). Provider trademarks belong to their respective owners. No affiliation or endorsement is implied.
