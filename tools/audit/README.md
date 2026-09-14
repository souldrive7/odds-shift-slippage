# Audit helpers (private working branch only)

Scripts used for the external-model audit rounds of the ECIR revision (see `docs/audit_response_ecir_2026-09.md`).
They are not part of the release and are not exported to the anonymous mirror.

Local models on the university GPU pod are reached through an SSH tunnel, and **the author must be asked before the
pod is used**:

```bash
ssh -o ServerAliveInterval=30 -N -L 11434:localhost:11434 kgpod      # leave running; check: curl http://localhost:11434/api/tags
```

## Inputs

Both scripts read plain-text renderings placed in THIS directory (they resolve paths relative to the script):

```bash
cd C:/dev/odds-shift-slippage
pdftotext publications/ecir/main.pdf       tools/audit/r5_main_body.txt     # whole-paper script
pdftotext publications/ecir/supplement.pdf tools/audit/r5_supp_all.txt
cp tools/audit/r5_main_body.txt tools/audit/r6_main_body.txt                # changed-passages script
cp tools/audit/r5_supp_all.txt  tools/audit/r6_supp_all.txt
# r6_changed.diff: a sentence-level diff between the previous and the current PDF text (any diff tool)
```

Do not commit the `r5_*` / `r6_*` inputs or the model outputs.

## Run

```bash
.venv/Scripts/python tools/audit/llm_audit_whole_paper.py gpt-oss:120b ir     tools/audit/out_gptoss_ir.md
.venv/Scripts/python tools/audit/llm_audit_whole_paper.py gpt-oss:120b theory tools/audit/out_gptoss_theory.md
.venv/Scripts/python tools/audit/llm_audit_whole_paper.py qwen3:32b    ir     tools/audit/out_qwen_ir.md --short
.venv/Scripts/python tools/audit/llm_audit_changed_passages.py gpt-oss:120b   tools/audit/out_changed.md
```

Codex (ChatGPT quota) or, when the quota is exhausted, Codex in OSS mode on the pod's gpt-oss:

```bash
CODEX=$(ls ~/.vscode/extensions/openai.chatgpt-*/bin/windows-x86_64/codex.exe | tail -n 1)
"$CODEX" exec -s read-only -C C:/dev/odds-shift-slippage -o out_codex.md - < tools/audit/codex_prompt_template.md
"$CODEX" exec --oss --local-provider=ollama -m gpt-oss:120b -s read-only -C C:/dev/odds-shift-slippage -o out_codex.md - < tools/audit/codex_prompt_template.md
```

Edit `codex_prompt_template.md` for the round's remit before running it.

## Reading the output

In rounds 5-8 every numeric dispute raised by a local model (gpt-oss, Qwen, Codex in OSS mode) was a hallucination:
recompute each claimed number from `artifacts/results/canonical/*.json` before accepting anything, and grep every
spelling of a symbol before refuting a finding.
