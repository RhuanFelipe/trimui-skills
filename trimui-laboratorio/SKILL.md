---
name: trimui-laboratorio
description: >-
  Use this skill when the user invokes /trimui-laboratorio or /trimui-laboratorio, or says they are taking a
  Trimui port to test personally on the handheld over time before finalizing ("laboratório",
  "vou testar no portátil", "deixar em teste"). Preserves the game on D:\, saves a backup snapshot
  and full journey (all stages, fixes, files, libs, and flags) to C:\, updates PORT_STATE.json
  and CHANGELOG.md, and registers the port in LAB_PORTS.json so multiple games can stay in lab
  testing simultaneously until /trimui-finalizar.
---

# Trimui — Laboratório (`/trimui-laboratorio`)

> Os caminhos que começam com `../` partem da pasta desta skill. Antes de agir, leia a seção "Caminhos e configuração local" de `../regras/00-sistema-e-regras.md`.

Siga integralmente as regras de:
- `../regras/00-sistema-e-regras.md`
- `../regras/11-laboratorio.md`
- `../regras/TrimuiSmartPro.md`

## Procedimento

1. **Verificar contexto (`../LAB_PORTS.json`, `../TESTING_PORTS.json` e `C:\` / `<SD>:\` opcional):** o cartão SD (`D:\` ou `E:\`) **não é obrigatório** no `/trimui-laboratorio` — ler `../TESTING_PORTS.json` (jogos em teste no SD) e `C:\Rhuan\ports\` para listar e selecionar o jogo mesmo sem o cartão conectado. Se já houver jogos em laboratório e o usuário não tiver especificado na mensagem, usar `ask_question` para saber se deseja **colocar um novo jogo em laboratório** ou **dar feedback de um jogo já em laboratório** (listando-os).
2. **Modo A — Entrada em laboratório:**
   - Localizar o port em `../TESTING_PORTS.json` / `C:\` (e em `D:\`/`E:\` **apenas se o cartão estiver montado**, sem exigir o cartão e **sem** remover nada do cartão).
   - Consolidar todo o percurso (`PORT_STATE.json`, `CHANGELOG.md`, `ERROR_DATABASE.md`, e logs do cartão apenas se conectado), criar `C:\Rhuan\ports\laboratorio\` se não existir, mover a pasta do port para `C:\Rhuan\ports\laboratorio\<id_port>\`, sincronizar o snapshot do cartão se conectado (preservando `BACKUP/` e `_backup_original/`) e gravar `LABORATORIO_PERCURSO.md`.
   - Atualizar `PORT_STATE.json` (`EM_LABORATORIO`), `CHANGELOG.md`, adicionar em `../LAB_PORTS.json` e remover de `../TESTING_PORTS.json`.
3. **Modo B — Feedback de teste (aprovação ou correção):**
   - Selecionar o jogo em `../LAB_PORTS.json` e perguntar via `ask_question` se foi **Aprovado** ou se **Precisa de correções**.
   - **Se Aprovado:** registrar `APROVADO_NO_LABORATORIO` em `LABORATORIO_PERCURSO.md`, `PORT_STATE.json`, `CHANGELOG.md` e `../LAB_PORTS.json` (aguardando você chamar `/trimui-finalizar` quando quiser).
   - **Se Precisa de correções:** registrar o feedback em `LABORATORIO_PERCURSO.md`, `ERROR_DATABASE.md`, `PORT_STATE.json` (`LABORATORIO_COM_PENDENCIAS`) e `../LAB_PORTS.json`, orientando a rodar `/trimui-corrigir` para aplicar o ajuste sem perder o percurso.

**Regra crítica:** Nunca apagar o port de `D:\`, nunca executar `/trimui-corrigir` ou `/trimui-finalizar` automaticamente e nunca gravar na tabela definitiva de `TrimuiSmartPro.md` antes do `/trimui-finalizar`.
