---
name: Sintax
description: CLI tutor that loads any Linux program's --help/man into an LLM and explains the syntax in plain English. Active development.
type: project
originSessionId: 6071f5e1-b94d-45dd-b172-e5286d9ef087
---

<!--
  Copyright (c) 2026 Jacob Douglas Parmenter. All Rights Reserved.
  Proprietary and Confidential.

  Unauthorized reproduction, copying, modification, distribution,
  redistribution, publication, reverse engineering, decompilation, or
  disassembly of this file, in whole or in part, via any medium, is
  strictly prohibited without explicit prior written authorization.
-->

**Sintax** — `sintax --tutor <program>` opens a REPL that explains a program's flags in plain English. Translates shorthand (the letters of `-iL`, `-sS`, etc.), uses everyday words, refuses to compose commands or recommend workflows. Stdlib-only at runtime; ships as a pipx package.

## Where
- Source: `/home/kali/00-Active-Products/Sintax/` (git repo, branch `master`)
- Build artifact: in-tree `sintax.egg-info` / `plain_cli.egg-info` (legacy name from the original "plain-cli" scaffold — renamed in 7b48c82)

## Architecture
- `sintax/cli.py` — argparse entry, dispatches to fetcher + REPL
- `sintax/help_fetcher.py` — runs `<program> --help`, then `-h`, then `man <program>`; returns text + source note
- `sintax/repl.py` — interactive loop; banner uses `shutil.get_terminal_size()` (capped 120); `:link` / `:help` / `exit` commands
- `sintax/llm.py` — stdlib-only HTTP wrapper for Gemini and Anthropic. Provider chosen from `--model` prefix, else from whichever API key is in env. **Gemini wins when both are set.**
- `sintax/onboarding.py` — first-run key prompt; classifies pasted key by prefix (`sk-ant-` → Anthropic, else Gemini); offers to append `export` to shell rc
- `sintax/prompts.py` — `TUTOR_SYSTEM_PROMPT`. Three rules: decode every flag's letters, use everyday words, three-piece flag explanations (plain English / etymology / concrete text example).

## Defaults
- LLM: `gemini-2.5-flash` (free tier) when `GEMINI_API_KEY` set, else `claude-sonnet-4-6`
- `max_tokens`: 2048 (was 1024 — was truncating mid-sentence)
- For offensive tools (nmap, metasploit, hashcat, etc.) the prompt appends a "authorized testing only" reminder line

## Status as of 2026-04-25
- 23 tests passing
- Working tree clean
- Last substantive commit `725bcf7` rewrote the tutor system prompt to actually decode shorthand instead of rewording the help page — this needs empirical validation in a real `nmap` / `msfconsole` session before declaring the prompt done
- Doc drift after the Gemini pivot was cleaned up post-`725bcf7` (README, cli.py docstring, --model help) — uncommitted as of this memory write

## Known gaps / open threads
- The new prompt has not been tested live against nmap or msfconsole yet — that's the next signal to chase
- README's example transcript predates the multi-provider pivot and the new prompt rules; it still reads fine but isn't a real session capture
- No PyPI publication yet — pipx install instructions assume a published package that doesn't exist
- `plain_cli.egg-info` is leftover from rename; harmless but could be deleted

## Author
Repo author/committer is `ironbred <contact@ironbred.io>` (per existing commits — keep using this attribution, not the user's real name; see feedback_name_attribution.md).
