# Passo 5 — `/trimui-finalizar` (Consolidação e Base de Conhecimento)

> **Pré-requisito:** O usuário confirmou que o port foi testado (em `/trimui-laboratorio` ou diretamente no Trimui) e está funcionando corretamente (ou confirmou o encerramento bem-sucedido sem mais alterações, conforme critério aberto de conclusão).

## Etapas

1. **Listar e selecionar qual jogo foi finalizado (por etapa, com prioridade para Laboratório):**
   - Ao receber `/trimui-finalizar`, coletar os jogos disponíveis em todas as etapas e **apresentar no chat de forma bem separada por bloco**, sempre colocando **Laboratório** em primeiro lugar (prioridade) e depois o restante:
     1. **Laboratório (Prioridade):** ports em `../LAB_PORTS.json` (`EM_LABORATORIO` / `APROVADO`).
     2. **Update / Otimizar:** ports em `C:\Rhuan\ports\update-port\`, em `../historico_otimizacoes/*.md` (excluindo os já marcados como `FINALIZADO` ou `APROVADO / ACERTO`) ou com `PORT_STATE.json` em `update` / `otimizar-port`.
     3. **Ports (em andamento):** ports presentes em `<SD>:\Data\ports\` (`D:\` ou `E:\`) cujo `PORT_STATE.json` ainda não esteja `FINALIZADO`, e pastas em `C:\Rhuan\ports\port\`.
     4. **Pausar Port / Retornar Port:** ports pausados em `../PAUSED_PORTS.json`.
   - Usar **`ask_question`** para o usuário escolher qual jogo deseja finalizar (listando os de **Laboratório** primeiro, seguidos das demais categorias, mais `"Outro port"` / `"Cancelar"`). Se o usuário já informar o nome do jogo no comando (`/trimui-finalizar <jogo>`), localizar o jogo diretamente na etapa correspondente.
   - Aguardar a escolha do usuário antes de prosseguir.
2. **Verificar a integridade da versão final direto no cartão SD (`D:\` ou `E:\`):**
   - A **versão final oficial** é sempre a que está funcionando no Trimui Smart Pro (cartão SD montado em `D:\` ou `E:\`):
     - Dados do jogo em `<SD>:\Data\ports\<id>\`
     - Capa em `<SD>:\Imgs\PORTS\<Nome>.png`
     - Launcher em `<SD>:\Roms\PORTS\<Nome>.sh`
   - Ler e consolidar **todo o percurso do port** a partir de `PORT_STATE.json`, `CHANGELOG.md`, `ERROR_DATABASE.md`, `LABORATORIO_PERCURSO.md`, `../LAB_PORTS.json` e `../PAUSED_PORTS.json` (todas as etapas percorridas, todas as correções aplicadas, arquivos/bibliotecas/flags modificados e observações).
3. **Copiar a versão final do SD para `C:\Rhuan\ports\finalizar\` e excluir cópias/backups anteriores:**
   - Criar `C:\Rhuan\ports\finalizar\` automaticamente caso não exista.
   - Copiar os arquivos do cartão SD (`<SD>:\`) para `C:\Rhuan\ports\finalizar\<NomeDoPort>_versao_final\` **no formato plano (PortMaster), sem criar subpastas `Roms/`, `Data/` ou `Imgs/`** (mantendo o cartão SD `<SD>:\` intacto para uso no aparelho):
   ```text
   C:\Rhuan\ports\finalizar\<NomeDoPort>_versao_final\
   ├── <id>/          # Pasta com os dados do jogo (de <SD>:\Data\ports\<id>\)
   ├── <Nome>.png     # Imagem da capa (de <SD>:\Imgs\PORTS\<Nome>.png)
   └── <Nome>.sh      # Script launcher (de <SD>:\Roms\PORTS\<Nome>.sh)
   ```
   - **Excluir todas as outras versões e backups desse jogo no `C:\`:** somente após validar a cópia íntegra em `C:\Rhuan\ports\finalizar\<NomeDoPort>_versao_final\`, excluir as cópias/versões anteriores e backups desse mesmo jogo nas pastas do `C:\` (`port\`, `portar\`, `laboratorio\`, `pausar-port\`, `retornar-port\`, `update\`, `update-port\`, `otimizar-port\`, `verificar\`, além de pastas `BACKUP/` / `_backup_original/` redundantes dentro do pacote final), deixando apenas a versão final em `finalizar\`.
4. **Registrar conclusão, percurso completo e remover das filas anteriores:**
   - Atualizar `PORT_STATE.json` (`FINALIZADO`, data de conclusão, resumo completo do percurso e versão final).
   - Criar um relatório técnico completo contendo **todo o percurso do port** (etapas, falhas encontradas, correções aplicadas e resultado do laboratório).
   - Registrar no `CHANGELOG.md` e em `ERROR_DATABASE.md` todos os problemas encontrados, soluções aplicadas e quais correções foram comprovadamente responsáveis pelo funcionamento.
   - Atualizar a base de conhecimento de portabilidade em `TrimuiSmartPro.md` (seção 7), sem duplicar entradas e sem registrar hipóteses como soluções comprovadas.
   - **Se o jogo veio de `/trimui-otimizar-port` (`origem_otimizacao: true` no `PORT_STATE.json` ou `/trimui-otimizar-port` no `CHANGELOG.md`):** registrar explicitamente em `TrimuiSmartPro.md` que **o port veio de otimização (`/trimui-otimizar-port`)** e atualizar `../historico_otimizacoes/<id_port>.md` com status **`APROVADO / ACERTO`**, FPS final atingido (`60` ou `30`), flags/configs vencedoras e logs de estudo.
   - Remover **apenas** o jogo finalizado de `../LAB_PORTS.json` e/ou `../PAUSED_PORTS.json` (mantendo intactos os demais jogos que continuam em laboratório ou pausados).

## Dados na Base de Conhecimento

- Nome do jogo, engine utilizada, arquitetura e bibliotecas necessárias.
- Estrutura de diretórios e configurações utilizadas.
- Problemas encontrados, causas identificadas e soluções aplicadas (comprovadas).
- Compatibilidade identificada e observações importantes.

> **Importante:** Se o usuário indicar que o port **não deu certo / não foi concluído**, não registrar as tentativas como soluções comprovadas em `TrimuiSmartPro.md`.
