# Passo 12 — `/trimui-update` (Atualizar Fontes e Adicionar Arquivos Novos em Ports em Teste/Laboratório)

> Use `/trimui-update` quando um jogo que já está em **fase de teste ou laboratório** receber uma atualização do jogo original (novos arquivos, patches, assets, scripts ou binários atualizados) e você quiser comparar com os arquivos atuais do port e aplicar apenas o que mudou ou foi adicionado, sem perder as adaptações feitas para o Trimui.

## Fluxo Obrigatório ao Acionar `/trimui-update`

### 1. Listar Updates em `C:\Rhuan\ports\update-port` e Perguntar para Qual Jogo Aplicar

Antes de comparar ou alterar qualquer arquivo, execute nesta ordem:

1. **Listar os updates disponíveis SOMENTE de `C:\Rhuan\ports\update-port`:**
   - Varrer **apenas** `C:\Rhuan\ports\update-port` e exibir o que foi encontrado lá (subpastas, arquivos, data de modificação e tamanho) — **não** varrer o disco `D:\` ou `E:\` nesta etapa de listagem.
   - Se `C:\Rhuan\ports\update-port` estiver vazia ou não existir, informar ao usuário e aguardar ele colocar os arquivos lá.
2. **Listar os jogos em laboratório (checklist):**
   - Consultar **somente** `../LAB_PORTS.json` (`EM_LABORATORIO`, `LABORATORIO_COM_PENDENCIAS`, `APROVADO_NO_LABORATORIO`, `AGUARDANDO_REENTRADA_LAB`) — **não** varrer `C:\Rhuan\ports\*\PORT_STATE.json`, `D:\` ou `E:\` nesta etapa.
   - Exibir o checklist com `[ ]` nome do jogo, `port_id` e `status_lab`.
3. **Perguntar explicitamente ao usuário (via `ask_question`):**
   - Qual **update** de `C:\Rhuan\ports\update-port` deve ser usado (caso haja mais de um);
   - **Para qual jogo** do checklist esse update será aplicado (e confirmar o momento de iniciar).
   - O disco `D:\` ou `E:\` só será acessado **depois** dessa escolha, na etapa de comparação e aplicação.

> Nunca aplique nenhuma atualização antes de o usuário responder para qual jogo o update vai e confirmar o início.

---

### 2. Comparar Arquivos Atuais (`D:\` ou `E:\`) vs. Novos Fontes (`C:\Rhuan\ports\update-port`)

Quando o usuário confirmar o jogo e o pacote em `C:\Rhuan\ports\update-port`:

1. **Detectar o disco do cartão SD e mapear o projeto atual:**
   - Identificar automaticamente se o port está montado em `D:\` ou `E:\` (`<SD>:\Data\ports\<id>\` e `<SD>:\Roms\PORTS\<Nome>.sh`), conferindo também `PORT_STATE.json` e a pasta de trabalho no `C:\` (`CHANGELOG.md`, `ERROR_DATABASE.md`, `LABORATORIO_PERCURSO.md`).
   - Se o cartão SD (`D:\` ou `E:\`) não estiver conectado, informar e parar antes de aplicar no SD.
2. **Aplicar todo o aprendizado de instalação do port:**
   - Ler `../regras/TrimuiSmartPro.md` e o histórico do projeto (`CHANGELOG.md`, `ERROR_DATABASE.md`, `LABORATORIO_PERCURSO.md`) para respeitar a estrutura exata do port no Trimui (subpastas de dados, isolamento de libs em `libs/`, wrappers `.sh`, mapeamentos `.gptk`/`gamecontrollerdb.txt`, fim de linha LF em scripts e case-sensitivity).
3. **Comparar arquivo a arquivo** (tamanho, hash SHA-256 ou conteúdo/data de modificação) entre a **origem em `C:\Rhuan\ports\update-port\<...>`** e o **port atual no SD (`D:\` ou `E:\`)**:
   - **Novos arquivos:** existem na origem da atualização, mas não existem no port atual → serão **adicionados**.
   - **Arquivos modificados (fontes atualizados):** existem nos dois lados, mas com conteúdo/hash diferente → candidatos a **atualização**.
   - **Arquivos idênticos:** mesmo conteúdo/hash → **mantidos sem alteração**.
   - **Arquivos exclusivos do port Trimui:** existem apenas no port atual (ex.: `.sh` wrapper, `gptk`, `gamecontrollerdb.txt`, shims/libs em `lib/` ou `libs/`, `PORT_STATE.json`, `CHANGELOG.md`, `ERROR_DATABASE.md`, `LABORATORIO_PERCURSO.md`, `BACKUP/`, `_backup_original/`) → **preservados intactos**.
4. **Detectar conflitos com adaptações do Trimui:**
   - Consultar `CHANGELOG.md` para verificar se algum arquivo modificado na atualização também havia sido editado para o Trimui (ex.: configs, shaders, scripts de launch, executável/runtime).
   - Se houver conflito, **listar explicitamente** os arquivos em conflito e perguntar ao usuário via `ask_question` se deseja:
     - **Sobrescrever** com o arquivo novo (fazendo backup antes);
     - **Manter a versão adaptada do Trimui**;
     - **Mesclar manualmente/inspecionar** antes de aplicar.
5. **Apresentar o plano de comparação** (contagem e lista de arquivos novos, modificados, conflitos e preservados) e confirmar com o usuário antes de gravar, caso haja sobrescritas críticas ou conflitos.

---

### 3. Backup de Segurança e Aplicação da Atualização

1. **Snapshot pré-update (obrigatório antes de sobrescrever):**
   - Salvar cópia dos arquivos que serão substituídos em `<pasta_do_port_no_C>\BACKUP\pre_update_<YYYYMMDD_HHMMSS>\`.
   - Nunca apagar `BACKUP/` ou `_backup_original/`.
2. **Aplicar alterações no disco `D:\` ou `E:\` e mover para `C:\Rhuan\ports\update\`:**
   - Criar a pasta `C:\Rhuan\ports\update\` automaticamente caso ainda não exista (fora de `portar/` e separada de `C:\Rhuan\ports\update-port\`, que é a entrada dos pacotes de atualização).
   - Mover a pasta do port no `C:\` (ex.: de `portar/` ou `laboratorio/`) para `C:\Rhuan\ports\update\<id_port>\` (preservando `BACKUP/` e `_backup_original/`).
   - Copiar os **arquivos novos** e atualizar os **fontes modificados** (aprovados) no caminho correto do port no cartão SD (`D:\Data\ports\<id>\` ou `E:\Data\ports\<id>\`) seguindo a estrutura e aprendizado de instalação do port (`TrimuiSmartPro.md` + `CHANGELOG.md`), mantendo também `C:\Rhuan\ports\update\<id_port>\` sincronizada.
   - Nunca copiar arquivos temporários/lixo ou sobrescrever `PORT_STATE.json`, `CHANGELOG.md`, `ERROR_DATABASE.md`, `LABORATORIO_PERCURSO.md` ou o launcher `.sh` sem necessidade.

---

### 4. Atualizar Registros e Histórico

1. **`PORT_STATE.json`:** atualizar `ultimo_comando: "/trimui-update"`, `etapa_atual: "update"`, `status: "ATUALIZADO_AGUARDANDO_LABORATORIO"`, `data_ultima_operacao` e resumo da atualização.
2. **`CHANGELOG.md`:** registrar a entrada de `/trimui-update` listando todos os **arquivos adicionados**, **arquivos atualizados**, **arquivos preservados por conflito** e o caminho do backup criado.
3. **Se o jogo já estiver em `../LAB_PORTS.json` e `LABORATORIO_PERCURSO.md`:**
   - Atualizar `last_updated` e `status_lab: "AGUARDANDO_REENTRADA_LAB"` em `../LAB_PORTS.json`.
   - Acrescentar a seção da atualização em `LABORATORIO_PERCURSO.md` para manter a rastreabilidade completa dos testes.
4. **Não** gravar na tabela definitiva de `TrimuiSmartPro.md` (isso só ocorre no `/trimui-finalizar`).

---

### 5. Relatório Final e Próximo Passo Obrigatório (`/trimui-laboratorio`)

Apresentar ao usuário:

- Resumo dos arquivos **adicionados** e **atualizados**;
- Arquivos **preservados** (adaptações do Trimui / conflitos mantidos);
- Local do backup pré-update;
- **Próximo passo obrigatório:** após o `/trimui-update`, o jogo precisa ser enviado novamente para `/trimui-laboratorio` (para consolidar o novo snapshot e percurso de testes no portátil). Se houve mudança em binários, bibliotecas ou scripts, recomendar rodar `/trimui-analisar` ou `/trimui-testar` antes de mandar para o `/trimui-laboratorio` — sempre aguardando o comando explícito do usuário, sem executar nenhuma etapa automaticamente.

## Regras Críticas

- Sempre listar os jogos em teste/laboratório em **checklist** primeiro e aguardar o usuário dizer qual jogo e quando atualizar.
- Nunca apagar `BACKUP/` ou `_backup_original/`.
- Nunca sobrescrever silenciosamente adaptações do Trimui registradas no `CHANGELOG.md`.
- Nunca executar `/trimui-laboratorio`, `/trimui-analisar`, `/trimui-testar`, `/trimui-corrigir` ou `/trimui-finalizar` automaticamente após o `/trimui-update` — apenas orientar o usuário a rodar `/trimui-laboratorio` em seguida.
