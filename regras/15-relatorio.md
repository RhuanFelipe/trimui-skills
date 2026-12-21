# Passo 15 — `/trimui-relatorio` (Relatório Geral de Jogos e Etapas)

> Modo **estritamente somente leitura**. Use `/trimui-relatorio` (ou `/trimui-relatorio`) para visualizar todos os jogos em `C:\Rhuan\ports\`, em qual pasta cada um está, sua etapa atual, status e último comando executado.

## Procedimento (Somente Leitura)

1. **Varrer todas as pastas de `C:\Rhuan\ports\`:**
   - `portar\`, `pausar-port\`, `retornar-port\`, `laboratorio\`, `otimizar-port\`, `update\`, `finalizar\`, `update-port\`, `aprendizado\`, `verificar\`.
2. **Consultar índices e estados:**
   - Ler `PORT_STATE.json` de cada jogo encontrado (inclusive em subpastas como `<jogo>\<id_port>\PORT_STATE.json`).
   - Cruzar com `../PAUSED_PORTS.json` e `../LAB_PORTS.json`.
   - Se o cartão SD (`D:\` ou `E:\`) estiver montado, verificar apenas a presença do jogo em `<SD>:\Data\ports\` / `<SD>:\Roms\PORTS\` (sem modificar nada).
3. **Entregar o relatório estruturado:**
   - Exibir uma tabela/lista clara com:
     - **Jogo**
     - **Pasta no `C:\`** (`portar\`, `pausar-port\`, `laboratorio\`, `finalizar\`, etc.)
     - **Etapa Atual / Status** (`etapa_atual`, `status` ou `Sem PORT_STATE.json`)
     - **Último Comando / Data**
     - **No SD?** (`D:\`, `E:\`, ou `Não / Desconectado`)
   - Agrupar ou destacar resumos por etapa (em andamento, em laboratório, pausados, otimizados, finalizados) e listar pacotes pendentes em `update-port\` e `aprendizado\`.

## Regras Críticas

- Nunca criar, mover, editar ou excluir arquivos durante `/trimui-relatorio`.
- Nunca executar outra etapa automaticamente após exibir o relatório.
