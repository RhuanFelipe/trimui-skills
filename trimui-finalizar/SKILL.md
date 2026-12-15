---
name: trimui-finalizar
description: >-
  Use this skill when the user invokes /finalizar or confirms that a Trimui port is working
  and completed on the device ("finalizar", or open confirmation that the port succeeded and
  no more changes are needed). Verifies final integrity on D:\, exports the final flat package
  (<game_data>/, <Name>.png, <Name>.sh) without subfolders, writes the technical report, and
  updates ERROR_DATABASE.md and TrimuiSmartPro.md; skips saving if the port failed.
---

# Trimui — Finalizar (`/finalizar`)

> Os caminhos que começam com `../` partem da pasta desta skill. Antes de agir, leia a seção "Caminhos e configuração local" de `../regras/00-sistema-e-regras.md`.

Siga integralmente as regras de:
- `../regras/00-sistema-e-regras.md`
- `../regras/05-finalizar.md`
- `../regras/TrimuiSmartPro.md`

## Procedimento

1. Ler `../LAB_PORTS.json` e verificar os ports em laboratório (e eventual port ativo em `D:\`). Quando houver jogos em `../LAB_PORTS.json` (ou mais de uma opção), usar `ask_question` para perguntar ao usuário **qual jogo foi finalizado** antes de prosseguir.
2. Verificar no disco `D:\` onde estão os arquivos finais do port escolhido (`D:\Data\ports\<id>\`, `D:\Imgs\PORTS\<Nome>.png` e `D:\Roms\PORTS\<Nome>.sh`) e consolidar **todo o percurso** registrado (`PORT_STATE.json`, `CHANGELOG.md`, `ERROR_DATABASE.md`, `LABORATORIO_PERCURSO.md` e `../LAB_PORTS.json`).
3. Copiar tudo para a pasta final do port em `<PASTA_PORTS>\<NomeDoPort>_versao_final\` (sempre com o sufixo `_versao_final` sem acento, no formato plano, sem subpastas `Roms/`, `Data/` ou `Imgs/`): diretamente `<id>/` (dados do jogo), `<Nome>.png` (capa) e `<Nome>.sh` (launcher).
4. Atualizar `PORT_STATE.json`, registrar no `CHANGELOG.md`, gerar o relatório técnico final com **todo o percurso do port** e remover apenas esse jogo de `../LAB_PORTS.json` (preservando os demais em laboratório).
5. Registrar em `ERROR_DATABASE.md` e na seção 7 de `TrimuiSmartPro.md` (sem duplicar) apenas os erros reais encontrados e as soluções comprovadamente responsáveis pelo funcionamento.

**Regra crítica:** Não registrar hipóteses como soluções comprovadas e não salvar caso o usuário indique que o port falhou ou não foi concluído.
