# Passo 9 — `/trimui-retornar-port` (Retomar Port Pausado do `C:\` para o `D:\`)

> Use este comando para retomar um port que foi pausado anteriormente com `/trimui-pausar-port`. Ele lista todos os ports pausados, permite selecionar qual jogo retomar e copia todo o último progresso salvo do `C:\` de volta para o cartão `D:\`.

## Processo de Retomada

1. **Consultar a lista de ports pausados:**
   - Ler `../PAUSED_PORTS.json` (e validar os respectivos `PORT_STATE.json` nas pastas de projeto no `C:\`).
   - Se não houver nenhum port pausado registrado, informar claramente ao usuário (e oferecer a opção de informar manualmente o caminho da pasta no `C:\`).

2. **Perguntar qual port retomar (`ask_question`):**
   - Apresentar um seletor interativo (`ask_question`) listando **cada port pausado** como opção clicável (ex.: `<Nome do Jogo> (<id_port>) — pausado em <data>`), além de uma opção `"Cancelar"` (garantindo mínimo de 2 opções no `ask_question` e permitindo `"Outro"` caso queira informar um caminho manualmente).
   - Aguardar a escolha do usuário antes de copiar qualquer arquivo.

3. **Verificar `D:\` e localizar os arquivos em `C:\Rhuan\ports\pausar-port\`:**
   - Confirmar que `D:\` está montado e possui `D:\Roms\PORTS`, `D:\Data\ports` e `D:\Imgs\PORTS`. Se `D:\` não estiver disponível, avisar o usuário e não copiar.
   - Localizar a pasta do projeto em `C:\Rhuan\ports\pausar-port\<id_port>\` (ou caminho registrado em `PAUSED_PORTS.json`) e conferir os módulos salvos do último progresso (`Roms/PORTS/<Nome>.sh`, `Data/ports/<id>/`, `Imgs/PORTS/<Nome>.png`).

4. **Mover de `pausar-port` para `C:\Rhuan\ports\retornar-port\` e copiar para o `D:\`:**
   - Criar a pasta `C:\Rhuan\ports\retornar-port\` automaticamente caso ainda não exista (fora de `portar/`).
   - Mover a pasta do projeto de `C:\Rhuan\ports\pausar-port\<id_port>\` para `C:\Rhuan\ports\retornar-port\<id_port>\` (preservando `BACKUP/` e `_backup_original/` no `C:\`).
   - Copiar todo o desenvolvimento salvo no `C:\` de volta para:
     - `D:\Roms\PORTS\<Nome>.sh`
     - `D:\Data\ports\<id>\`
     - `D:\Imgs\PORTS\<Nome>.png`
   - **Nunca** copiar `BACKUP/` ou `_backup_original/` para dentro de `D:\` (devem permanecer apenas no `C:\`).
   - Validar que os arquivos foram gravados corretamente em `D:\`.

5. **Atualizar controle e histórico:**
   - Atualizar `PORT_STATE.json` do projeto (status `EM_ANDAMENTO`, data da retomada e último comando `/trimui-retornar-port`).
   - Registrar a retomada no `CHANGELOG.md` do projeto.
   - Atualizar `../PAUSED_PORTS.json`, removendo o port da lista de pausados ativos.

6. **Relatório de Retomada:**
   - Apresentar ao usuário:
     - Arquivos restaurados no `D:\`;
     - Resumo do último problema registrado no `ERROR_DATABASE.md` / `CHANGELOG.md` quando o port foi pausado;
     - Próximos passos sugeridos (ex.: `/trimui-analisar`, `/trimui-implementar`, `/trimui-testar` ou `/trimui-corrigir`), sem executar nenhuma etapa automaticamente.

## Regras Críticas

- Nunca copiar `BACKUP/` ou `_backup_original/` para `D:\`.
- Nunca alterar outros ports ou pastas do sistema em `D:\`.
- Nunca executar `/trimui-analisar`, `/trimui-implementar` ou `/trimui-corrigir` automaticamente após `/trimui-retornar-port` sem autorização do usuário.
