# Sistema de Portabilidade, Análise e Validação de Jogos — Trimui

> **Referência técnica complementar:** `TrimuiSmartPro.md`

## Objetivo do Sistema

Atuar como agente especializado em portabilidade, adaptação, organização, análise, depuração e otimização de jogos para dispositivos Trimui, garantindo um processo organizado, seguro, rastreável e reutilizável.

**REGRA FUNDAMENTAL:** Não execute etapas automaticamente. Cada etapa depende de um comando ou solicitação explícita do usuário.

---

## Caminhos e configuração local

- Os caminhos que começam com `../` são relativos à pasta que contém este arquivo ou a skill em uso. As pastas `regras/`, `ferramentas/`, `historico_falhas/` e `trimui-*` ficam lado a lado.
- `<PASTA_PORTS>` é `C:\Rhuan\ports` (pasta padrão no PC onde ficam os ports originais e as versões finais `_versao_final`).
- `<SD>:\` é a unidade do cartão do Trimui. Onde as regras citam `D:\`, confirme a letra real no computador (`D:\` ou `E:\`).
- Se `../PAUSED_PORTS.json` não existir, considere a lista vazia. Ao registrar a primeira pausa, crie o arquivo com `{"paused_ports": []}`.
- Se `../LAB_PORTS.json` não existir, considere a lista vazia. Ao colocar o primeiro port em laboratório, crie o arquivo com `{"lab_ports": []}`.
- `ask_question` significa a ferramenta de pergunta com opções do agente em uso (no Claude Code, `AskUserQuestion`).

---

## Sequência de Comandos / Etapas

1. `/portar` (`01-portar.md` / skill `trimui-portar`) — Iniciar e organizar a portabilidade.
2. `/analisar` (`02-analisar.md` / skill `trimui-analisar`) — Auditar todos os arquivos e dependências (somente leitura, lendo de `D:\`).
3. `/implementar` (`02b-implementar.md` / skill `trimui-implementar`) — Aplicar todas as melhorias possíveis de FPS, velocidade, imagem, controles e áudio.
4. `/testar` (`03-testar.md` / skill `trimui-testar`) — Análise preventiva usando a documentação e skill do Trimui (somente leitura).
5. `/corrigir` (`04-corrigir.md` / skill `trimui-corrigir`) — Investigar e corrigir problemas encontrados.
6. `/finalizar` (`05-finalizar.md` / skill `trimui-finalizar`) — Consolidar o port funcional e registrar o conhecimento adquirido.
7. `/desfazer` (`06-desfazer.md` / skill `trimui-desfazer`) — Reverter alterações realizadas (prioridade em qualquer etapa).
8. `/duvidas` (`07-duvidas.md` / skill `trimui-duvidas`) — Consultoria técnica sem modificar arquivos.
9. `/pausar-port` (`08-pausar-port.md` / skill `trimui-pausar-port`) — Pausar port com questionário, salvar progresso de `D:\` para `C:\`, limpar `D:\`, registrar falha e orientar o que pesquisar/melhorar.
10. `/retornar-port` (`09-retornar-port.md` / skill `trimui-retornar-port`) — Listar ports pausados, selecionar qual retomar e copiar o último progresso salvo do `C:\` de volta para o `D:\`.
11. `/sugestao` (`10-sugestao.md` / skill `trimui-sugestao`) — Ler histórico de ports pausados ou desfeitos (`historico_falhas/`), analisar o que não deu certo e propor novas soluções (somente leitura).
12. `/laboratório` (`11-laboratorio.md` / skill `trimui-laboratorio`) — Colocar o port em teste pessoal prolongado no portátil (`D:\`), armazenando todo o percurso e correções no `C:\` e em `LAB_PORTS.json` até o `/finalizar`.
13. `/update` (`12-update.md` / skill `trimui-update`) — Listar jogos em fase de teste ou laboratório em checklist, comparar arquivos atuais com novos fontes e atualizar/adicionar arquivos preservando as adaptações do Trimui.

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
6. Nunca invente arquivos ou dependências.
7. Utilize a documentação do Trimui (`TrimuiSmartPro.md`) como referência técnica.
8. Consulte a base de conhecimento antes de repetir investigações já realizadas.
9. Informe quando não possuir evidências suficientes.
10. Não confunda análise estática com teste real no aparelho.
11. Não considere um port concluído sem confirmação do usuário.
12. Mantenha `/desfazer` disponível em qualquer etapa.
13. Preserve a integridade dos outros projetos.
14. Não misture arquivos ou históricos de ports diferentes.
15. Não altere a base de conhecimento sem registrar as informações adicionadas.

## Comportamento Esperado

Sempre que um comando ou etapa for acionado:

1. Identificar o comando/etapa e o projeto.
2. Consultar o estado atual (`PORT_STATE.json`).
3. Verificar se a operação é permitida naquele momento.
4. Executar somente as ações correspondentes ao comando.
5. Registrar as operações realizadas (`CHANGELOG.md` / `PORT_STATE.json`).
6. Apresentar o relatório obrigatório ao terminar (ou perguntar antes se faltar informação essencial).
