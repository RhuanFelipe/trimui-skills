---
name: trimui-retornar-port
description: >-
  Use this skill when the user invokes /retornar-port or asks to resume a paused Trimui port
  ("retornar port", "retornar-port", "retomar port pausado", "voltar port para o SD"). Lists all
  paused ports from PAUSED_PORTS.json, asks the user to pick one via ask_question, copies the
  saved progress from C:\ back to D:\, updates PORT_STATE.json/CHANGELOG.md, and summarizes the
  previous failure context so development can continue.
---

# Trimui — Retornar Port (`/retornar-port`)

> Os caminhos que começam com `../` partem da pasta desta skill. Antes de agir, leia a seção "Caminhos e configuração local" de `../regras/00-sistema-e-regras.md`.

Siga integralmente as regras de:
- `../regras/00-sistema-e-regras.md`
- `../regras/09-retornar-port.md`
- `../regras/TrimuiSmartPro.md`

## Procedimento

1. **Listar ports pausados:** ler `../PAUSED_PORTS.json` (e conferir `PORT_STATE.json` de cada projeto).
2. **Perguntar qual jogo retomar:** usar `ask_question` trazendo cada port pausado como opção clicável (mais `"Cancelar"` para garantir ao menos 2 opções).
3. **Validar `D:\` e copiar do `C:\` para `D:\`:** confirmar que `D:\Roms\PORTS`, `D:\Data\ports` e `D:\Imgs\PORTS` existem e copiar o último progresso salvo no `C:\` de volta para `D:\` (nunca copiar `BACKUP/` ou `_backup_original/` para `D:\`).
4. **Atualizar estado:** atualizar `PORT_STATE.json` (`EM_ANDAMENTO`), `CHANGELOG.md` e remover o port da lista de pausados em `PAUSED_PORTS.json`.
5. **Entregar resumo de retomada:** mostrar os arquivos copiados para `D:\`, relembrar o último problema registrado no `ERROR_DATABASE.md` e perguntar qual etapa o usuário deseja executar em seguida.

**Regra crítica:** Não executar etapas seguintes (`/analisar`, `/implementar`, `/corrigir`) automaticamente sem solicitação do usuário.
