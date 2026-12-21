# Passo 8 — `/trimui-pausar-port` (Pausar Port, Salvar Progresso no `C:\` e Limpar `D:\`)

> Use este comando quando um port estiver dando trabalho, travado em algum erro ou precisar ser pausado sem perder o progresso feito até o momento. Diferente do `/trimui-desfazer` (que reverte para o backup original), o `/trimui-pausar-port` **salva o estado atual do desenvolvimento no `C:\`**, **limpa o port do cartão `D:\`**, **registra o que deu errado** e **entrega um plano técnico de pesquisa e próximos passos**.

## Processo de Pausa

0. **Seleção obrigatória do port a pausar (sempre primeiro):**
   - Escanear **todas** as pastas de trabalho ativas em `C:\Rhuan\ports\` (`portar\`, `retornar-port\`, `laboratorio\`, `otimizar-port\`, `update\`) e checar `<SD>:\Data\ports\` (`D:\` ou `E:\`).
   - Exibir os ports encontrados com sua pasta/etapa atual via `ask_question` e **aguardar o usuário escolher qual port deseja pausar**. Nunca presumir o port em uso (mesmo que tenha sido trabalhado nesta conversa).

1. **Questionário de Diagnóstico Obrigatório (mesmo formato do `/trimui-desfazer`):**
   - Antes de mover ou apagar qualquer arquivo, apresentar obrigatoriamente o questionário interativo (`ask_question`) com todas as categorias abaixo, cada uma contendo opções clicáveis **`Não`** e **`Sim`** (orientando o usuário a usar o campo aberto `"Outro"` da própria pergunta para escrever a observação / momento em que ocorreu):
     1. **Não abriu / Tela preta** logo ao iniciar? (`Não` / `Sim` + observação)
     2. **Fechou sozinho (crash)** durante a execução? (`Não` / `Sim` + em que parte/momento)
     3. **Travou / Congelou** (precisou forçar saída ou reiniciar)? (`Não` / `Sim` + em que momento)
     4. **Engasgou (stuttering)** em certos momentos? (`Não` / `Sim` + em que momento)
     5. **Queda de FPS / Lentidão** constante? (`Não` / `Sim` + em qual parte/cenário)
     6. **Problema de áudio** (sem som, chiado ou atraso)? (`Não` / `Sim` + observação)
     7. **Problema nos controles** (botões não respondem, invertidos ou atalho de sair não funciona)? (`Não` / `Sim` + observação)
     8. **Problema visual / gráfico** (resolução/proporção errada, artefatos, texturas quebradas)? (`Não` / `Sim` + observação)
     9. **Observação geral / Outro motivo** (erro na tela ou motivo livre da pausa).
   - Aguardar as respostas do usuário antes de prosseguir.

2. **Identificar o projeto e os caminhos (`D:\` e `C:\`):**
   - Identificar o port atual em `D:\` (`D:\Roms\PORTS\<Nome>.sh`, `D:\Data\ports\<id>\`, `D:\Imgs\PORTS\<Nome>.png`) e a pasta de trabalho/origem correspondente no `C:\` (via `PORT_STATE.json` ou confirmando com o usuário caso não esteja registrada).
   - Consultar logs recentes no `D:\` (ex.: `logs/tsp-launch.log`, `log.txt`, `runs/latest`, `/tmp/*`) antes de remover de `D:\`.

3. **Salvar o progresso atual do `D:\` para `C:\Rhuan\ports\pausar-port\<id_port>\`:**
   - Criar a pasta `C:\Rhuan\ports\pausar-port\` automaticamente caso ainda não exista (fora de `portar/`).
   - Se a pasta do port estava em `C:\Rhuan\ports\portar\<id_port>\` (ou em outra pasta de estado em `C:\Rhuan\ports\`), **mover** a pasta do projeto (preservando `BACKUP/` e `_backup_original/`) para `C:\Rhuan\ports\pausar-port\<id_port>\`.
   - Copiar todo o desenvolvimento atual do port que está em `D:\` (`Roms/PORTS/<Nome>.sh`, `Data/ports/<id>/`, `Imgs/PORTS/<Nome>.png`) para `C:\Rhuan\ports\pausar-port\<id_port>\`, mantendo exatamente o ponto em que o port parou.
   - **Validar obrigatoriamente** a integridade dos arquivos copiados em `C:\Rhuan\ports\pausar-port\<id_port>\` antes de apagar qualquer coisa no `D:\`.

4. **Remover o port do cartão `D:\`:**
   - Excluir **apenas** os arquivos deste port no `D:\` (`D:\Roms\PORTS\<Nome>.sh`, `D:\Data\ports\<id>\`, `D:\Imgs\PORTS\<Nome>.png`).
   - Nunca tocar em outros ports nem em pastas do sistema (`D:\System\`, `D:\Emus\`, `D:\Apps\`, `D:\RetroArch\`, `D:\BIOS\`).

5. **Registrar o estado e o diagnóstico:**
   - Atualizar `PORT_STATE.json` (status `PAUSADO`, etapa atual, motivo/sintomas, caminho salvo no `C:\`).
   - Registrar o port pausado no índice central `../PAUSED_PORTS.json` (com `id_port`, `nome_jogo`, `caminho_c`, `pausado_em`, `etapa_anterior` e `resumo_problema`) para que o comando `/trimui-retornar-port` possa listá-lo.
   - Registrar em `CHANGELOG.md` e `ERROR_DATABASE.md` do projeto, **e** gerar/atualizar o relatório completo em `../historico_falhas/<id_port>.md` contendo:
     - Identificação do jogo, engine/runtime e data da pausa;
     - Todas as respostas do questionário;
     - **Registro detalhado de tudo o que foi modificado no jogo/port:** arquivos alterados (scripts `.sh`, binários, shaders, configs, `gptk`, assets), o que foi alterado em cada um, **bibliotecas (`.so`), shims, runtimes ou pacotes baixados/adicionados** (com versão/origem), flags/variáveis de ambiente testadas (`Box64`, `GL4ES`, `EGL/GLES`, `LD_PRELOAD`, `patchelf`, etc.);
     - **Todas as soluções tentadas que não deram certo** e o erro/resultado observado após cada modificação;
     - Trechos relevantes de logs (`tsp-launch.log`, `log.txt`, `runs/latest`);
     - O que está faltando e o que pesquisar na retomada.
   - **Não** gravar tentativas ou falhas na tabela definitiva de `TrimuiSmartPro.md` (conforme seção 7).

6. **Análise Técnica e Próximos Passos (para retomada):**
   - Cruzar os sintomas do questionário + logs + binários com `TrimuiSmartPro.md` e `ERROR_DATABASE.md`.
   - Entregar ao usuário:
     - **O que deu errado (diagnóstico provável):** renderização (GLES vs GL4ES), `GLIBC`, Box64, 1 GB RAM, controles, áudio, etc.
     - **O que está faltando** no port atual.
     - **O que pesquisar e testar** na próxima tentativa para destravar e melhorar o port.

## Regras Críticas

- Nunca apagar `BACKUP/` ou `_backup_original/` no `C:\`.
- Nunca apagar os arquivos de `D:\` antes de confirmar que todo o progresso foi copiado com sucesso para o `C:\`.
- Nunca remover outros ports ou pastas do sistema em `D:\`.
