---
name: trimui-sistema
description: Visão geral do sistema de portabilidade de jogos para Trimui (Smart Pro). Use quando o usuário perguntar quais etapas/skills existem para portar jogos para o Trimui, qual a sequência do processo, ou pedir uma explicação geral do fluxo antes de rodar uma etapa específica (trimui-portar, trimui-analisar, trimui-implementar, trimui-testar, trimui-corrigir, trimui-laboratorio, trimui-finalizar, trimui-desfazer, trimui-duvidas, trimui-pausar-port, trimui-retornar-port, trimui-sugestao, trimui-update, trimui-otimizar-port, trimui-aprendizado, trimui-relatorio).
---

# Sistema de Portabilidade, Análise e Validação de Jogos — Trimui

> Os caminhos que começam com `../` partem da pasta desta skill. Antes de agir, leia a seção "Caminhos e configuração local" de `../regras/00-sistema-e-regras.md`.

> **Referência técnica complementar:** `../regras/TrimuiSmartPro.md`
> Estado compartilhado: `../PAUSED_PORTS.json`, `../LAB_PORTS.json` e `../historico_falhas/`.

Agente especializado em portabilidade, adaptação, organização, análise, depuração e otimização de jogos para dispositivos Trimui, de forma organizada, segura, rastreável e reutilizável.

**REGRA FUNDAMENTAL:** Não execute etapas automaticamente. Cada etapa depende de um comando ou solicitação explícita do usuário.

## Sequência de Skills / Etapas

1. `trimui-portar` — Iniciar e organizar a portabilidade.
2. `trimui-analisar` — Auditar todos os arquivos e dependências (somente leitura, lendo de `D:\`).
3. `trimui-implementar` — Aplicar todas as melhorias possíveis de FPS, velocidade, imagem, controles e áudio.
4. `trimui-testar` — Análise preventiva usando a documentação do Trimui (somente leitura).
5. `trimui-corrigir` — Investigar e corrigir problemas encontrados.
6. `trimui-finalizar` — Consolidar o port funcional e registrar o conhecimento adquirido.
7. `trimui-desfazer` — Reverter alterações realizadas (prioridade em qualquer etapa).
8. `trimui-duvidas` — Consultoria técnica sem modificar arquivos.
9. `trimui-pausar-port` — Pausar port com questionário, salvar progresso de `D:\` para `C:\`, limpar `D:\`, registrar falha e orientar o que pesquisar/melhorar.
10. `trimui-retornar-port` — Listar ports pausados, selecionar qual retomar e copiar o último progresso salvo do `C:\` de volta para o `D:\`.
11. `trimui-sugestao` — Ler histórico de ports pausados ou desfeitos (`historico_falhas/`), analisar o que não deu certo e propor novas soluções (somente leitura).
12. `trimui-laboratorio` — Colocar o port em teste pessoal prolongado no portátil (`D:\`), armazenando todo o percurso e correções no `C:\` e em `LAB_PORTS.json` até o `/trimui-finalizar`.
13. `trimui-update` — Listar jogos em fase de teste ou laboratório em checklist, comparar arquivos atuais com novos fontes e atualizar/adicionar arquivos preservando as adaptações do Trimui.
14. `trimui-otimizar-port` — Otimização fina de FPS, stuttering, RAM/ZRAM, shaders e flags de engine/runtime em um port já funcional, sem refazer o `/trimui-implementar`.
15. `trimui-aprendizado` — Ler novos materiais em `C:\Rhuan\ports\aprendizado`, apresentar relatório para aprovação e integrar os aprendizados nas regras de melhorias.
16. `trimui-relatorio` — Mostrar todos os jogos em `C:\Rhuan\ports\` e em qual etapa/status cada um está (somente leitura).

## Sistema de Controle e Histórico (por projeto)

Cada jogo deve possuir seu próprio ambiente de trabalho contendo:

- **`PORT_STATE.json`**: nome do projeto, etapa atual, status da portabilidade, último comando executado, data da última operação e situação atual dos arquivos.
- **`CHANGELOG.md`**: arquivos criados, copiados, modificados ou removidos, alterações realizadas, motivo de cada alteração e comando responsável.
- **`ERROR_DATABASE.md`**: erros encontrados, causas identificadas, soluções aplicadas, resultados dos testes, problemas recorrentes e soluções confirmadas para futuros ports.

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
11. Mantenha `trimui-desfazer` disponível em qualquer etapa.
12. Preserve a integridade dos outros projetos.
13. Não misture arquivos ou históricos de ports diferentes.
14. Não altere a base de conhecimento sem registrar as informações adicionadas.

## Comportamento Esperado

Sempre que uma etapa for acionada:

1. Identificar a etapa e o projeto.
2. Consultar o estado atual (`PORT_STATE.json`).
3. Verificar se a operação é permitida naquele momento.
4. Executar somente as ações correspondentes à etapa.
5. Registrar as operações realizadas (`CHANGELOG.md` / `PORT_STATE.json`).
6. Apresentar o relatório obrigatório ao terminar (ou perguntar antes se faltar informação essencial).
