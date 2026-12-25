# Passo 11 — `/trimui-laboratorio` (Teste Pessoal no Portátil, Feedback e Percurso)

> Skill separada do `/trimui-finalizar`. Use `/trimui-laboratorio` em dois momentos:
> 1. **Entrada em laboratório:** quando o port passou pelas etapas iniciais (`/trimui-analisar`, `/trimui-implementar`, `/trimui-testar` ou `/trimui-corrigir`) e você vai **ficar um tempo testando pessoalmente no Trimui**;
> 2. **Feedback de laboratório:** quando você volta dos testes no portátil para **relatar problemas (para correção)** ou **aprovar o funcionamento** de um jogo que já está em laboratório.

Diferente do `/trimui-pausar-port` (que remove o jogo de `D:\` por erro) e do `/trimui-finalizar` (que encerra e publica na base definitiva), o `/trimui-laboratorio` **mantém o jogo no portátil (`D:\`)**, **armazena todo o percurso e correções** e **gerencia os feedbacks** de vários jogos simultaneamente (`LAB_PORTS.json`).

## Fluxo Inicial ao Acionar `/trimui-laboratorio`

- **Cartão SD (`D:\` / `E:\`) opcional:** o usuário **não precisa** conectar o cartão de memória para registrar um jogo em laboratório ou informar o resultado depois. Se o cartão não estiver conectado, trabalhar normalmente com os dados e histórico em `C:\Rhuan\ports\` e com o nome/jogo informado pelo usuário.
- Verificar `../LAB_PORTS.json` (criando `{"lab_ports": []}` se não existir).
- Se já existirem jogos em `../LAB_PORTS.json` **e** o usuário não especificou na mensagem, usar **`ask_question`** para perguntar o que deseja fazer:
  - **Registrar feedback** de um dos jogos já em laboratório (listando cada jogo de `../LAB_PORTS.json`, ex.: `Mario`, `Sonic`, `Zelda`);
  - **Colocar um novo jogo em laboratório** (selecionando entre os jogos em teste registrados em `../TESTING_PORTS.json`, os ports em `C:\Rhuan\ports\` ou o port ativo em `<SD>:\` se conectado).

---

## Modo A — Colocar um Novo Jogo em Laboratório

1. **Identificar o port atual (`C:\` e `<SD>:\` se conectado):**
   - Identificar a pasta de trabalho do jogo no `C:\` (via `PORT_STATE.json` ou escolha do usuário). Se o cartão `<SD>:\` (`D:\` ou `E:\`) estiver montado, identificar também os arquivos no cartão (`Roms/PORTS/<Nome>.sh`, `Data/ports/<id>/`, `Imgs/PORTS/<Nome>.png`) — **sem remover** o jogo do cartão e **sem exigir** que o cartão esteja conectado.
   - Se o cartão **não** estiver conectado, prosseguir usando apenas os arquivos e históricos já salvos em `C:\Rhuan\ports\`.

2. **Coletar e consolidar todo o percurso do port até o momento:**
   - Ler `PORT_STATE.json`, `CHANGELOG.md` e `ERROR_DATABASE.md` do projeto (e logs recentes no `<SD>:\`, caso o cartão esteja conectado).
   - Consolidar:
     - Todas as etapas já percorridas (`/trimui-portar`, `/trimui-analisar`, `/trimui-implementar`, `/trimui-testar`, `/trimui-corrigir`, etc.);
     - Todas as correções aplicadas, arquivos modificados (`.sh`, binários, shaders, configs, `gptk`), bibliotecas/shims/runtimes adicionados e variáveis/flags testadas;
     - Erros encontrados durante o desenvolvimento e como foram resolvidos até este ponto.

3. **Salvar snapshot de segurança e mover para `C:\Rhuan\ports\laboratorio\`:**
   - Criar a pasta `C:\Rhuan\ports\laboratorio\` automaticamente caso ainda não exista (fora de `portar/`).
   - Se o projeto estava em `C:\Rhuan\ports\portar\<id_port>\` (ou em outra pasta de estado), **mover** a pasta do projeto para `C:\Rhuan\ports\laboratorio\<id_port>\` (preservando `BACKUP/` e `_backup_original/` intactos).
   - Se o cartão `<SD>:\` estiver conectado, sincronizar os arquivos atuais do port do cartão para `C:\Rhuan\ports\laboratorio\<id_port>\`.
   - Gerar/atualizar `C:\Rhuan\ports\laboratorio\<id_port>\LABORATORIO_PERCURSO.md` contendo toda a linha do tempo, etapas, alterações, correções e seção aberta para feedbacks do laboratório.

4. **Atualizar controle do projeto e índice central de laboratório:**
   - Atualizar `PORT_STATE.json` (`status: "EM_LABORATORIO"`, `etapa_atual: "laboratorio"`, `ultimo_comando: "/trimui-laboratorio"`, data e resumo de etapas/correções).
   - Registrar no `CHANGELOG.md` do projeto e em `../LAB_PORTS.json`.
   - **Não** gravar ainda na tabela definitiva de `TrimuiSmartPro.md`.

5. **Relatório ao usuário:**
   - Confirmar que o jogo entrou em **Laboratório** e continua pronto no `D:\`, mostrar o resumo do percurso salvo e listar os demais jogos em `../LAB_PORTS.json`.

---

## Modo B — Receber Feedback de Jogo em Laboratório (Correção ou Aprovação)

1. **Selecionar o jogo (`ask_question`):** caso o usuário não tenha dito qual jogo está avaliando, listar os jogos de `../LAB_PORTS.json` via `ask_question`.
2. **Coletar o resultado do teste (`ask_question`):** perguntar ao usuário qual foi o resultado do teste pessoal no portátil:
   - **Aprovado no laboratório (funcionando 100%)**
   - **Precisa de correções (encontrou bug, lentidão, áudio, controle, etc.)**
   - **Desistir / Pausar por enquanto**
3. **Executar conforme o feedback:**
   - **Se Aprovado:**
     - Registrar a aprovação e observações do teste em `LABORATORIO_PERCURSO.md`, `CHANGELOG.md`, `PORT_STATE.json` (`status: "APROVADO_NO_LABORATORIO"`) e em `../LAB_PORTS.json` (`status_lab: "APROVADO"`).
     - Informar que o percurso está salvo e o jogo está pronto para quando o usuário quiser rodar `/trimui-finalizar` (sem finalizar automaticamente).
   - **Se Precisa de Correções:**
     - Coletar os detalhes do problema observado (e logs de `D:\`, se conectado).
     - Registrar o feedback em `LABORATORIO_PERCURSO.md`, `ERROR_DATABASE.md`, `CHANGELOG.md`, `PORT_STATE.json` (`status: "LABORATORIO_COM_PENDENCIAS"`) e `../LAB_PORTS.json` (`status_lab: "PENDENTE_CORRECAO"`).
     - Não editar arquivos do jogo automaticamente: apresentar o diagnóstico inicial e orientar a rodar `/trimui-corrigir` para aplicar o ajuste (mantendo todo o histórico do percurso).
   - **Se Pausar / Desistir:**
     - Orientar a usar `/trimui-pausar-port` (para salvar no `C:\` e limpar `D:\`) ou `/trimui-desfazer` (para reverter ao backup).

## Regras Críticas

- Nunca apagar o jogo de `D:\` no `/trimui-laboratorio`.
- Nunca apagar `BACKUP/` ou `_backup_original/` no `C:\`.
- Nunca misturar arquivos ou históricos de jogos diferentes em `../LAB_PORTS.json`.
- Nunca executar `/trimui-corrigir` ou `/trimui-finalizar` automaticamente sem comando explícito do usuário.
- Nunca gravar na tabela definitiva de `TrimuiSmartPro.md` antes do `/trimui-finalizar`.
