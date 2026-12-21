# Passo 6 — `/trimui-desfazer` (Reversão de Alterações — Prioridade Máxima)

> Este comando possui prioridade sobre qualquer etapa do processo, independentemente da etapa atual (`/trimui-portar`, `/trimui-analisar`, `/trimui-testar`, `/trimui-corrigir`, etc.).

## Processo de Reversão

1. **Questionário de Diagnóstico Obrigatório (com exceção para reversão sem teste):**
   - **Exceção — Pular questionário após `/trimui-portar`, `/trimui-analisar` ou `/trimui-testar`:** se o `/trimui-desfazer` for chamado logo após `/trimui-portar`, `/trimui-analisar` ou `/trimui-testar` (antes de `/trimui-implementar` ou `/trimui-corrigir`, sem alterações aplicadas ou sem teste no Trimui Smart Pro), **não exibir o questionário completo** — executar a reversão diretamente e registrar no histórico que o port não chegou a ser testado no aparelho.
   - Nos demais casos (quando houve `/trimui-implementar`, `/trimui-corrigir` ou teste no aparelho), **antes** de restaurar arquivos, apresentar obrigatoriamente o questionário interativo (`ask_question`) com todas as categorias abaixo, cada uma contendo opções clicáveis **`Não`** e **`Sim`** (orientando o usuário a usar o campo aberto `"Outro"` da própria pergunta para escrever a observação / momento em que ocorreu):
     1. **Não abriu / Tela preta** logo ao iniciar? (`Não` / `Sim` + observação)
     2. **Fechou sozinho (crash)** durante a execução? (`Não` / `Sim` + em que parte/momento)
     3. **Travou / Congelou** (precisou forçar saída ou reiniciar)? (`Não` / `Sim` + em que momento)
     4. **Engasgou (stuttering)** em certos momentos? (`Não` / `Sim` + em que momento)
     5. **Queda de FPS / Lentidão** constante? (`Não` / `Sim` + em qual parte/cenário)
     6. **Problema de áudio** (sem som, chiado ou atraso)? (`Não` / `Sim` + observação)
     7. **Problema nos controles** (botões não respondem, invertidos ou atalho de sair não funciona)? (`Não` / `Sim` + observação)
     8. **Problema visual / gráfico** (resolução/proporção errada, artefatos, texturas quebradas)? (`Não` / `Sim` + observação)
     9. **Observação geral / Outro motivo** (erro na tela ou motivo livre da reversão).
   - Aguardar as respostas do usuário antes de executar a restauração.
2. Identificar o projeto atual.
3. Consultar o histórico de alterações (`CHANGELOG.md` e `PORT_STATE.json`).
4. Identificar os arquivos criados, modificados e substituídos.
5. Consultar os backups correspondentes em `BACKUP/`.
6. **Limpeza completa e obrigatória no cartão SD (`D:\` ou `E:\`):** verificar os dois discos (`D:\` e `E:\`) e **apagar todo e qualquer rastro do port no cartão SD do Trimui** (`<SD>:\Roms\PORTS\<Nome>.sh`, `<SD>:\Data\ports\<id_port>\`, `<SD>:\Imgs\PORTS\<Nome>.png` e a entrada correspondente em `<SD>:\Roms\PORTS\PORTS_cache7.db`), confirmando `Test-Path = False` para todos os itens no cartão.
7. No `C:\` (pasta de trabalho do projeto), restaurar/preservar os arquivos originais e manter `BACKUP/` intacto (nunca apagar arquivos originais do jogo ou backups no `C:\`).
8. **Gerar documentação completa de registro de falha (obrigatório antes/durante a reversão):**
   - Consolidar tudo o que foi trabalhado no port e **todas as soluções que foram tentadas e não deram certo** em:
     - `ERROR_DATABASE.md` e `CHANGELOG.md` dentro da pasta do projeto no `C:\`;
     - **E no arquivo dedicado `../historico_falhas/<id_port>.md`** (sem gravar falhas em `TrimuiSmartPro.md`).
     - **Se o jogo veio de `/trimui-otimizar-port` (`origem_otimizacao: true` no `PORT_STATE.json` ou `/trimui-otimizar-port` no `CHANGELOG.md`):** registrar também em `../historico_otimizacoes/<id_port>.md` (além de `../historico_falhas/<id_port>.md`) que **a otimização não deu certo (`ERRO / REVERTIDO`)**, guardando o nome do jogo, o FPS tentado (`60`/`30`), as otimizações aplicadas e os logs da falha para estudo futuro.
   - O documento deve conter:
     - Identificação do jogo, engine/runtime e data;
     - Respostas completas do questionário;
     - **Registro detalhado de tudo o que foi modificado no jogo/port:** arquivos alterados (scripts `.sh`, binários, shaders, configs, `gptk`, assets), o que foi alterado em cada um, **bibliotecas (`.so`), shims, runtimes ou pacotes baixados/adicionados** (com versão/origem), flags/variáveis de ambiente testadas (`Box64`, `GL4ES`, `EGL/GLES`, `LD_PRELOAD`, `patchelf`, etc.);
     - **Todas as soluções tentadas que não deram certo** e o erro/comportamento observado após cada modificação;
     - Trechos relevantes de logs (`tsp-launch.log`, `log.txt`, `runs/latest`) e o que pesquisar caso o port seja tentado novamente.
9. Restaurar a estrutura anterior, verificar a integridade da restauração e atualizar `PORT_STATE.json` (status `DESFEITO` / `DESISTIDO`).

## Regras Críticas

- Nunca apagar os backups durante a reversão.
- Nunca excluir arquivos que não pertençam ao processo atual.
- Não remover arquivos originais do jogo.
- Não executar reversão parcial sem informar claramente.
- Não considerar a operação concluída sem verificar o resultado.

## Relatório Final

Informar: arquivos restaurados, arquivos removidos, alterações revertidas, backups utilizados e resultado da restauração (ou se algum arquivo não pôde ser recuperado).
