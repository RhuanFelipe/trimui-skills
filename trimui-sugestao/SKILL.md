---
name: trimui-sugestao
description: >-
  Propõe ideias concretas de solução para ports Trimui pausados ou revertidos em modo somente
  leitura, cruzando historico_falhas/*.md, PAUSED_PORTS.json e TrimuiSmartPro.md para indicar o
  que tentar a seguir sem alterar arquivos.
  Use com /trimui-sugestao ou ao pedir "sugestão" ou "ideias para resolver port parado".
---

# Trimui — Sugestão (`/trimui-sugestao` / `/trimui-sugestao`)

> Os caminhos que começam com `../` partem da pasta desta skill. Antes de agir, leia a seção "Caminhos e configuração local" de `../regras/00-sistema-e-regras.md`.

Siga integralmente as regras de:
- `../regras/00-sistema-e-regras.md`
- `../regras/10-sugestao.md`
- `../regras/TrimuiSmartPro.md`

## Procedimento (Somente Leitura)

1. **Ler registros de falhas e pausas:** consultar `../PAUSED_PORTS.json` e os arquivos em `../historico_falhas/*.md`.
2. **Selecionar jogo (se necessário):** se houver mais de um jogo e o usuário não tiver especificado qual, usar `ask_question` para o usuário escolher qual port analisar.
3. **Analisar e cruzar referências:** revisar modificações feitas, bibliotecas baixadas, flags testadas e erros de log; cruzar com `TrimuiSmartPro.md` (soluções novas já validadas em outros ports) e pesquisar alternativas se necessário.
4. **Entregar sugestões objetivas:** listar o que não repetir, as soluções sugeridas em ordem de prioridade e, se o port estiver pausado, lembrar que `/trimui-retornar-port` traz o projeto de volta para o `D:\`.

**Regra crítica:** Modo estritamente consultivo — não modificar arquivos nem iniciar o port automaticamente.
