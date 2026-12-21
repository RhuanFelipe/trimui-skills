---
name: trimui-retornar-port
description: >-
  Use this skill when the user invokes /trimui-retornar-port or asks to resume a paused Trimui port
  ("retornar port", "retornar-port", "retomar port pausado", "voltar port para o SD"). Lists all
  paused ports from PAUSED_PORTS.json, asks the user to pick one via ask_question, copies the
  saved progress from C:\ back to D:\, updates PORT_STATE.json/CHANGELOG.md, and summarizes the
  previous failure context so development can continue.
---

# Trimui — Retornar Port (`/trimui-retornar-port`)

> Os caminhos que começam com `../` partem da pasta desta skill. Antes de agir, leia a seção "Caminhos e configuração local" de `../regras/00-sistema-e-regras.md`.

Siga integralmente as regras de:
- `../regras/00-sistema-e-regras.md`
- `../regras/09-retornar-port.md`
- `../regras/TrimuiSmartPro.md`

## Procedimento

1. **Listar ports pausados:** ler `../PAUSED_PORTS.json` (e conferir `PORT_STATE.json` de cada projeto).
2. **Perguntar qual jogo retomar:** usar `ask_question` trazendo cada port pausado como opção clicável (mais `"Cancelar"` para garantir ao menos 2 opções).
3. **Validar `D:\`, mover de `pausar-port` para `retornar-port\` e copiar para `D:\`:** confirmar que `D:\Roms\PORTS`, `D:\Data\ports` e `D:\Imgs\PORTS` existem, criar `C:\Rhuan\ports\retornar-port\` se não existir, mover a pasta de `C:\Rhuan\ports\pausar-port\<id_port>\` para `C:\Rhuan\ports\retornar-port\<id_port>\` e copiar o último progresso salvo para `D:\` (nunca copiar `BACKUP/` ou `_backup_original/` para `D:\`).
4. **Atualizar estado:** atualizar `PORT_STATE.json` (`EM_ANDAMENTO`), `CHANGELOG.md` e remover o port da lista de pausados em `PAUSED_PORTS.json`.
5. **Entregar resumo de retomada:** mostrar os arquivos copiados para `D:\`, relembrar o último problema registrado no `ERROR_DATABASE.md` e perguntar qual etapa o usuário deseja executar em seguida.

**Regra crítica:** Não executar etapas seguintes (`/trimui-analisar`, `/trimui-implementar`, `/trimui-corrigir`) automaticamente sem solicitação do usuário.
