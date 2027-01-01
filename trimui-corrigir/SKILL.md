---
name: trimui-corrigir
description: >-
  Aplica correções direcionadas em um port Trimui com bugs, crash, tela preta, problemas de
  áudio/controles ou lentidão, com base em TrimuiSmartPro.md. Registra as alterações em
  CHANGELOG.md e PORT_STATE.json e pede novo teste no aparelho.
  Use com /trimui-corrigir ou ao dizer "corrigir", "consertar", "não abre" ou "travou".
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
