---
name: trimui-revisar
description: >-
  Faz um segundo teste preventivo (somente leitura) antes de testar um port novo no Trimui Smart Pro:
  revisa todos os erros, logs e soluções já registrados em historico_falhas/*.md e nos outros jogos
  em <SD>:\Data\ports\ e C:\Rhuan\ports\, comparando com o port atual para apontar o que ainda falta
  adicionar ou corrigir. Use com /trimui-revisar ou ao pedir "revisar port" / "segundo teste".
---

# Trimui — Revisar (`/trimui-revisar`)

> Os caminhos que começam com `../` partem da pasta desta skill. Antes de agir, leia a seção "Caminhos e configuração local" de `../regras/00-sistema-e-regras.md`.

Siga integralmente as regras de:
- `../regras/00-sistema-e-regras.md`
- `../regras/17-revisar.md`
- `../regras/TrimuiSmartPro.md`

## Procedimento (Somente Leitura)

1. Identificar o port alvo em `<SD>:\` (`D:\` ou `E:\`); se o usuário não informar qual jogo e houver mais de um em teste, perguntar com `ask_question`.
2. Ler o estado completo do port alvo (`Roms/PORTS/<Nome>.sh`, `Data/ports/<id>/`, `PORT_STATE.json`, `CHANGELOG.md`, `ERROR_DATABASE.md`, configs e logs).
3. Revisar **todos** os erros, logs e soluções de outros jogos:
   - `../historico_falhas/*.md`
   - `../PAUSED_PORTS.json`, `../LAB_PORTS.json`, `../TESTING_PORTS.json`
   - `<SD>:\Data\ports\*\ERROR_DATABASE.md` e `CHANGELOG.md` (outros jogos)
   - `C:\Rhuan\ports\*\` quando contiver `ERROR_DATABASE.md` / `CHANGELOG.md`
   - `../regras/TrimuiSmartPro.md`
4. Cruzar cada erro conhecido e cada solução já validada com o port atual, classificando em `[FALTA ADICIONAR]`, `[JÁ COBERTO]`, `[RISCO NO APARELHO]` ou `[NÃO APLICÁVEL]`.
5. Entregar o relatório objetivo com o que falta adicionar (citando sempre o jogo de referência onde o erro ocorreu ou a solução funcionou) e o resumo final indicando se deve aplicar ajustes (`/trimui-corrigir` ou `/trimui-implementar`) ou se já está liberado para teste no portátil.

**Regra crítica:** Modo estritamente somente leitura — não editar, criar, baixar ou excluir arquivos do port durante `/trimui-revisar`.
