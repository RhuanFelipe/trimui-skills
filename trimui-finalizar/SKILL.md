---
name: trimui-finalizar
description: >-
  Use this skill when the user invokes /trimui-finalizar or confirms that a Trimui port is working
  and completed on the device ("finalizar", or open confirmation that the port succeeded and
  no more changes are needed). Verifies final integrity on D:\, exports the final flat package
  (<game_data>/, <Name>.png, <Name>.sh) without subfolders, writes the technical report, and
  updates ERROR_DATABASE.md and TrimuiSmartPro.md; skips saving if the port failed.
---

# Trimui — Finalizar (`/trimui-finalizar`)

> Os caminhos que começam com `../` partem da pasta desta skill. Antes de agir, leia a seção "Caminhos e configuração local" de `../regras/00-sistema-e-regras.md`.

Siga integralmente as regras de:
- `../regras/00-sistema-e-regras.md`
- `../regras/05-finalizar.md`
- `../regras/TrimuiSmartPro.md`

## Procedimento

1. **Listar jogos elegíveis por etapa (com prioridade para Laboratório):** ao iniciar `/trimui-finalizar`, coletar e exibir no chat a lista **separada por bloco/etapa**, sempre colocando **Laboratório** no topo (prioridade) e depois os demais:
   - **1. Laboratório (Prioridade):** jogos em `../LAB_PORTS.json` (`EM_LABORATORIO` / `APROVADO`).
   - **2. Update / Otimizar:** jogos em `C:\Rhuan\ports\update-port\`, `../historico_otimizacoes/*.md` ou com etapa `update` / `otimizar-port` no `PORT_STATE.json`.
   - **3. Ports (em andamento):** jogos em `<SD>:\Data\ports\` (`D:\` ou `E:\`) e pastas em `C:\Rhuan\ports\port\`.
   - **4. Pausar Port / Retornar Port:** jogos listados em `../PAUSED_PORTS.json`.
   - Em seguida, usar `ask_question` (com os jogos de **Laboratório** primeiro, seguidos dos demais) para o usuário escolher **qual jogo foi finalizado** (se o usuário já informou o nome do jogo junto com `/trimui-finalizar`, localizar diretamente na etapa correspondente).
2. **Ler e validar a versão final direto do cartão SD (`D:\` ou `E:\`):** localizar o jogo escolhido diretamente no Trimui (`<SD>:\Data\ports\<id>\`, `<SD>:\Imgs\PORTS\<Nome>.png`, `<SD>:\Roms\PORTS\<Nome>.sh`) — a versão que está no cartão SD é a versão final oficial — e consolidar todo o percurso registrado (`PORT_STATE.json`, `CHANGELOG.md`, `ERROR_DATABASE.md`, `LABORATORIO_PERCURSO.md`, `../LAB_PORTS.json` e `../PAUSED_PORTS.json`).
3. **Copiar a versão final do SD para `C:\Rhuan\ports\finalizar\` e excluir cópias/backups anteriores:** criar `C:\Rhuan\ports\finalizar\` automaticamente caso não exista, copiar a versão do cartão SD para `C:\Rhuan\ports\finalizar\<NomeDoPort>_versao_final\` (sempre com o sufixo `_versao_final` sem acento, no formato plano, sem subpastas `Roms/`, `Data/` ou `Imgs/`: diretamente `<id>/`, `<Nome>.png` e `<Nome>.sh`, preservando o cartão SD `D:\`/`E:\` intacto) e, somente após validar a cópia, **excluir todas as outras versões e backups desse jogo** que estavam nas pastas anteriores do `C:\` (`port\`, `portar\`, `laboratorio\`, `pausar-port\`, `retornar-port\`, `update\`, `update-port\`, `otimizar-port\`, `verificar\`, além de eventuais `BACKUP/` / `_backup_original/` redundantes).
4. Atualizar `PORT_STATE.json` (`FINALIZADO`), registrar no `CHANGELOG.md`, gerar o relatório técnico final com **todo o percurso do port** e remover o jogo finalizado de `../LAB_PORTS.json` e/ou `../PAUSED_PORTS.json` (preservando os demais).
5. Registrar em `ERROR_DATABASE.md` e na seção 7 de `TrimuiSmartPro.md` (sem duplicar) apenas os erros reais encontrados e as soluções comprovadamente responsáveis pelo funcionamento.

**Regra crítica:** Não registrar hipóteses como soluções comprovadas e não salvar caso o usuário indique que o port falhou ou não foi concluído.
