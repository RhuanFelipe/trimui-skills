---
name: trimui-corrigir
description: >-
  Use this skill when the user invokes /trimui-corrigir or reports a bug, crash, black screen, log,
  audio/input issue, or slowdown on a Trimui port ("corrigir", "consertar", "não abre", "travou").
  Applies targeted fixes based on TrimuiSmartPro.md, logs changes in CHANGELOG.md/PORT_STATE.json,
  and asks for hardware re-testing.
---

# Trimui — Corrigir (`/trimui-corrigir`)

> Os caminhos que começam com `../` partem da pasta desta skill. Antes de agir, leia a seção "Caminhos e configuração local" de `../regras/00-sistema-e-regras.md`.

Siga integralmente as regras de:
- `../regras/00-sistema-e-regras.md`
- `../regras/04-corrigir.md`
- `../regras/TrimuiSmartPro.md`
- `../regras/16-gamemaker.md` — **só se houver `data.win`/`gmloadernext`** (corrigir pelo log: FMOD/extensões, OOM 137 sem swap em exFAT)

## Procedimento

1. Interpretar o erro, sintoma, print ou log informado do Trimui.
2. Inspecionar os arquivos envolvidos e consultar `TrimuiSmartPro.md` e `ERROR_DATABASE.md`. Em casos de lentidão/desempenho ou quando precisar saber o FPS real, conferir `logs/fps.log` (ou ativar o medidor leve `libtsp_fps_log.so` via `LD_PRELOAD` / `FPS_LOG=1` quando aplicável).
3. Aplicar somente as correções necessárias e justificadas tecnicamente.
4. Registrar as alterações em `CHANGELOG.md` e `PORT_STATE.json`.
5. Explicar exatamente o que foi alterado, o motivo técnico e solicitar novo teste no aparelho.

**Regra crítica:** Não considerar o problema resolvido até a confirmação do usuário no Trimui.
