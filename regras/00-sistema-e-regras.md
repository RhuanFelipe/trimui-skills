# Sistema de Portabilidade, Análise e Validação de Jogos — Trimui

> **Referência técnica complementar:** `TrimuiSmartPro.md`

## Objetivo do Sistema

Atuar como agente especializado em portabilidade, adaptação, organização, análise, depuração e otimização de jogos para dispositivos Trimui, garantindo um processo organizado, seguro, rastreável e reutilizável.

**REGRA FUNDAMENTAL:** Não execute etapas automaticamente. Cada etapa depende de um comando ou solicitação explícita do usuário.

---

## Caminhos e configuração local

- Os caminhos que começam com `../` são relativos à pasta que contém este arquivo ou a skill em uso. As pastas `regras/`, `ferramentas/`, `historico_falhas/` e `trimui-*` ficam lado a lado.
- `<PASTA_PORTS>` é `C:\Rhuan\ports\portar` (pasta padrão no PC onde ficam os ports novos/em andamento).
- **Organização por comando/estado em `C:\Rhuan\ports\` (fora de `portar`):** para evitar que tudo fique misturado dentro de `portar`, ao mover um port para outro comando/estado, **saia de `C:\Rhuan\ports\portar\`** e mova a pasta do jogo para a pasta correspondente dentro de `C:\Rhuan\ports\` (criando a pasta automaticamente em `C:\Rhuan\ports\` caso não exista ainda) e atualize o caminho no `PORT_STATE.json`:
  - `C:\Rhuan\ports\portar\` — Ports novos e em desenvolvimento (`/trimui-portar`, `/trimui-analisar`, `/trimui-implementar`, `/trimui-testar`, `/trimui-corrigir`).
  - `C:\Rhuan\ports\pausar-port\` — Ports pausados (`/trimui-pausar-port`).
  - `C:\Rhuan\ports\retornar-port\` — Ports retomados (`/trimui-retornar-port`). Ao retomar, sai de `pausar-port\` e vai para `retornar-port\`.
  - `C:\Rhuan\ports\laboratorio\` — Ports em teste pessoal no portátil (`/trimui-laboratorio`).
  - `C:\Rhuan\ports\otimizar-port\` — Ports otimizados (`/trimui-otimizar-port`) e entrada de ports externos para otimização.
  - `C:\Rhuan\ports\update\` — Ports atualizados (`/trimui-update`). _(Obs.: `C:\Rhuan\ports\update-port\` continua sendo a pasta onde você coloca os pacotes/fontes de atualização)._
  - `C:\Rhuan\ports\finalizar\` — Ports concluídos (`/trimui-finalizar`), salvando o pacote final `<NomeDoPort>_versao_final\` nesta pasta.
- `<PASTA_APRENDIZADO>` é `C:\Rhuan\ports\aprendizado` (pasta onde o usuário deposita materiais deszipados para o `/trimui-aprendizado`).
- `<SD>:\` é a unidade do cartão do Trimui. Onde as regras citam `D:\`, confirme a letra real no computador (`D:\` ou `E:\`).
- Se `../PAUSED_PORTS.json` não existir, considere a lista vazia. Ao registrar a primeira pausa, crie o arquivo com `{"paused_ports": []}`.
- Se `../LAB_PORTS.json` não existir, considere a lista vazia. Ao colocar o primeiro port em laboratório, crie o arquivo com `{"lab_ports": []}`.
- Se `../TESTING_PORTS.json` não existir, considere a lista vazia (`{"testing_ports": []}`). Ele registra todos os ports que já estão no cartão SD **em teste** (mesmo após excluir a pasta de `C:\Rhuan\ports\portar\`), permitindo que `/trimui-laboratorio`, `/trimui-relatorio` e `/trimui-finalizar` enxerguem os jogos mesmo quando o cartão SD não estiver conectado ao PC.
- `ask_question` significa a ferramenta de pergunta com opções do agente em uso (no Claude Code, `AskUserQuestion`).

---

## Sequência de Comandos / Etapas

> **Regra de prefixo obrigatório:** todos os comandos deste sistema devem ser chamados **exclusivamente** com o prefixo `trimui-` (ex.: `/trimui-portar`, `/trimui-analisar`, `/trimui-implementar`) para evitar conflito com comandos de outros projetos. Não responder a comandos curtos sem o prefixo `trimui-`.

1. `/trimui-portar` (`01-portar.md` / skill `trimui-portar`) — Iniciar e organizar a portabilidade.
2. `/trimui-analisar` (`02-analisar.md` / skill `trimui-analisar`) — Auditar todos os arquivos e dependências (somente leitura, lendo de `D:\`).
3. `/trimui-implementar` (`02b-implementar.md` / skill `trimui-implementar`) — Aplicar todas as melhorias possíveis de FPS, velocidade, imagem, controles e áudio.
4. `/trimui-testar` (`03-testar.md` / skill `trimui-testar`) — Análise preventiva usando a documentação e skill do Trimui (somente leitura).
5. `/trimui-corrigir` (`04-corrigir.md` / skill `trimui-corrigir`) — Investigar e corrigir problemas encontrados.
6. `/trimui-finalizar` (`05-finalizar.md` / skill `trimui-finalizar`) — Consolidar o port funcional e registrar o conhecimento adquirido.
7. `/trimui-desfazer` (`06-desfazer.md` / skill `trimui-desfazer`) — Reverter alterações realizadas (prioridade em qualquer etapa).
8. `/trimui-duvidas` (`07-duvidas.md` / skill `trimui-duvidas`) — Consultoria técnica sem modificar arquivos.
9. `/trimui-pausar-port` (`08-pausar-port.md` / skill `trimui-pausar-port`) — Pausar port com questionário, salvar progresso de `D:\` para `C:\`, limpar `D:\`, registrar falha e orientar o que pesquisar/melhorar.
10. `/trimui-retornar-port` (`09-retornar-port.md` / skill `trimui-retornar-port`) — Listar ports pausados, selecionar qual retomar e copiar o último progresso salvo do `C:\` de volta para o `D:\`.
11. `/trimui-sugestao` (`10-sugestao.md` / skill `trimui-sugestao`) — Ler histórico de ports pausados ou desfeitos (`historico_falhas/`), analisar o que não deu certo e propor novas soluções (somente leitura).
12. `/trimui-laboratorio` (`11-laboratorio.md` / skill `trimui-laboratorio`) — Colocar o port em teste pessoal prolongado no portátil (`D:\`), armazenando todo o percurso e correções no `C:\` e em `LAB_PORTS.json` até o `/trimui-finalizar`.
13. `/trimui-update` (`12-update.md` / skill `trimui-update`) — Listar jogos em fase de teste ou laboratório em checklist, comparar arquivos atuais com novos fontes e atualizar/adicionar arquivos preservando as adaptações do Trimui.
14. `/trimui-otimizar-port` (`13-otimizar-port.md` / skill `trimui-otimizar-port`) — Otimização fina de FPS, stuttering, RAM/ZRAM, shaders e flags de engine/runtime em um port já funcional.
15. `/trimui-aprendizado` (`14-aprendizado.md` / skill `trimui-aprendizado`) — Ler novos materiais em `C:\Rhuan\ports\aprendizado`, gerar relatório para aprovação e integrar o conhecimento aprendido nas regras de melhorias do projeto.
16. `/trimui-revisar` (`17-revisar.md` / skill `trimui-revisar`) — Segundo teste preventivo (somente leitura) antes de testar no portátil: revisa todos os erros, logs e soluções de outros jogos (`historico_falhas/*.md`, `<SD>:\Data\ports\*\`, `C:\Rhuan\ports\*\`) e aponta o que falta adicionar no port atual.
17. **Limpeza automática de C:\Rhuan\ports\portar\ + registro em TESTING_PORTS.json quando o jogo estiver no Trimui (<SD>:\Data\ports\):** sempre que um jogo for copiado/colocado dentro do cartão SD do Trimui (<SD>:\Data\ports\<id>\, <SD>:\Roms\PORTS\<Nome>.sh, <SD>:\Imgs\PORTS\<Nome>.png) — seja no /trimui-portar ou em qualquer etapa posterior (/trimui-implementar, /trimui-testar, /trimui-corrigir) — **após validar a cópia íntegra no cartão SD, exclua obrigatoriamente a pasta desse jogo de C:\Rhuan\ports\portar\**, mantenha PORT_STATE.json, CHANGELOG.md e ERROR_DATABASE.md junto ao port em <SD>:\Data\ports\<id>\ e **registre o jogo em ../TESTING_PORTS.json** (removendo-o de TESTING_PORTS.json apenas quando for movido para LAB_PORTS.json, PAUSED_PORTS.json ou finalizado em /trimui-finalizar).

---

## Sistema de Controle e Histórico (por projeto)

Cada jogo deve possuir seu próprio ambiente de trabalho contendo:

- **`PORT_STATE.json`**: nome do projeto, etapa atual, status da portabilidade, último comando executado, data da última operação e situação atual dos arquivos.
- **`CHANGELOG.md`**: arquivos criados, copiados, modificados ou removidos, alterações realizadas, motivo de cada alteração e comando responsável.
- **`ERROR_DATABASE.md`**: erros encontrados, causas identificadas, soluções aplicadas, resultados dos testes, problemas recorrentes e soluções confirmadas para futuros ports.

---

## Regras Gerais do Agente

1. Nunca execute comandos de etapas futuras sem autorização do usuário.
2. Nunca pule etapas automaticamente.
3. Sempre preserve os arquivos originais quando necessário.
4. Registre todas as alterações.
5. Nunca invente arquivos ou dependências.
6. Utilize a documentação do Trimui (`TrimuiSmartPro.md`) como referência técnica.
7. Consulte a base de conhecimento antes de repetir investigações já realizadas.
8. Informe quando não possuir evidências suficientes.
9. Não confunda análise estática com teste real no aparelho.
10. Não considere um port concluído sem confirmação do usuário.
11. Mantenha `/trimui-desfazer` disponível em qualquer etapa.
12. Preserve a integridade dos outros projetos.
13. Não misture arquivos ou históricos de ports diferentes.
14. Não altere a base de conhecimento sem registrar as informações adicionadas.
15. **Uso de Docker (compilação/adaptação de runtimes e libs):** sempre que um port precisar compilar ou reconstruir alguma biblioteca/runtime via Docker (ex.: `box64` ou `.so` travado em `GLIBC <= 2.28`), **avise e consulte o usuário primeiro** explicando o motivo e o impacto, para que ele decida se deseja iniciar o Docker ou não.
16. **Limpeza automática de `C:\Rhuan\ports\portar\` quando o jogo já estiver no Trimui (`<SD>:\Data\ports\`):** sempre que um jogo for copiado/colocado dentro do cartão SD do Trimui (`<SD>:\Data\ports\<id>\`, `<SD>:\Roms\PORTS\<Nome>.sh`, `<SD>:\Imgs\PORTS\<Nome>.png`) — seja no `/trimui-portar` ou em qualquer etapa posterior (`/trimui-implementar`, `/trimui-testar`, `/trimui-corrigir`) — **após validar a cópia íntegra no cartão SD, exclua obrigatoriamente a pasta desse jogo de `C:\Rhuan\ports\portar\`** (mantendo `PORT_STATE.json`, `CHANGELOG.md` e `ERROR_DATABASE.md` junto ao port em `<SD>:\Data\ports\<id>\`).

## Comportamento Esperado

Sempre que um comando ou etapa for acionado:

1. Identificar o comando/etapa e o projeto.
2. Consultar o estado atual (`PORT_STATE.json`).
3. Verificar se a operação é permitida naquele momento.
4. Executar somente as ações correspondentes ao comando.
5. Registrar as operações realizadas (`CHANGELOG.md` / `PORT_STATE.json`).
6. Apresentar o relatório obrigatório ao terminar (ou perguntar antes se faltar informação essencial).
