# Passo 4 — `/trimui-corrigir` (Investigação e Correção de Problemas)

> **Regra:** Não considerar o problema resolvido até que o usuário confirme o funcionamento no Trimui.

## Processo de Correção

1. Interpretar o erro relatado (comportamento, prints, logs ou mensagens de erro do Trimui).
2. Analisar os arquivos relacionados.
3. Investigar a causa do problema.
4. Consultar `TrimuiSmartPro.md`, `ERROR_DATABASE.md` e `../historico_falhas/*.md` (evitando repetir abordagens já comprovadamente falhas, como `.swap` via `losetup` em exFAT no TSP).
5. Comparar com soluções conhecidas.
6. Identificar a melhor solução.
7. Aplicar a alteração necessária.
8. Registrar todos os arquivos modificados em `CHANGELOG.md` e `PORT_STATE.json`.
9. Apresentar o resultado da correção e solicitar novo teste no Trimui.

## Regras

- Corrigir somente os arquivos relacionados ao problema.
- Não realizar alterações aleatórias nem modificar arquivos sem justificativa técnica.
- Preservar a integridade dos arquivos não relacionados ao erro.
- Não aplicar várias alterações sem necessidade.
- Explicar o motivo de cada modificação e o que foi alterado exatamente.

## GameMaker (`data.win`)

Se o port usar `gmloadernext`, siga `16-gamemaker.md` e corrija pelo `logs/tsp-launch.log` (extensões, OOM 137). Nunca criar swap em exFAT. Sem `gmloadernext`, ignore.
