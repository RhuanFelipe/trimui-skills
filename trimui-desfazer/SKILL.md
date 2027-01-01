---
name: trimui-desfazer
description: >-
  Desfaz e reverte alterações feitas em um port Trimui restaurando arquivos de BACKUP/ via
  CHANGELOG.md e PORT_STATE.json, sem nunca apagar backups ou arquivos originais. Tem prioridade
  sobre qualquer etapa e verifica a integridade após restaurar.
  Use com /trimui-desfazer ou ao pedir "desfazer", "reverter" ou "voltar backup".
---

# Trimui — Desfazer (`/trimui-desfazer`)

> Os caminhos que começam com `../` partem da pasta desta skill. Antes de agir, leia a seção "Caminhos e configuração local" de `../regras/00-sistema-e-regras.md`.

Siga integralmente as regras de:
- `../regras/00-sistema-e-regras.md`
- `../regras/06-desfazer.md`

## Procedimento (Prioridade Máxima)

1. **Questionário antes de reverter (pular se não houve teste no aparelho):**
   - **Exceção:** se o `/trimui-desfazer` for chamado logo após `/trimui-portar`, `/trimui-analisar` ou `/trimui-testar` (sem `/trimui-implementar` ou `/trimui-corrigir` e sem teste no Trimui), **pular o questionário completo**, executar a reversão diretamente e registrar que o jogo não foi testado no aparelho.
   - Caso contrário (após `/trimui-implementar`, `/trimui-corrigir` ou teste no Trimui), usar `ask_question` para perguntar ao usuário cada sintoma com opções clicáveis **`Não`** e **`Sim`** (e campo aberto `"Outro"` para observação/momento exato):
   - Não abriu / Tela preta ao iniciar;
   - Fechou sozinho (crash) e em que parte;
   - Travou / Congelou e em que momento;
   - Engasgou (stuttering) e em que momento;
   - Queda de FPS / Lentidão constante e em qual parte;
   - Problema de áudio;
   - Problema nos controles;
   - Problema visual / gráfico;
   - Observação geral / Outro motivo.
2. Após receber as respostas, identificar o projeto atual e consultar `CHANGELOG.md` e `PORT_STATE.json`.
3. Localizar os backups correspondentes em `BACKUP/`.
4. **Apagar todo rastro do port no cartão SD (`D:\` ou `E:\`):** verificar os dois discos (`D:\` e `E:\`) e remover completamente `<SD>:\Roms\PORTS\<Nome>.sh`, `<SD>:\Data\ports\<id_port>\`, `<SD>:\Imgs\PORTS\<Nome>.png` e o registro em `<SD>:\Roms\PORTS\PORTS_cache7.db` (confirmando `False` após excluir). No `C:\`, restaurar/preservar os arquivos originais e manter `BACKUP/` intacto.
5. **Gerar documentação completa de tentativas, modificações e falhas:** antes de concluir, consolidar em `ERROR_DATABASE.md` / `CHANGELOG.md` do projeto e em `../historico_falhas/<id_port>.md` (sem gravar falhas em `TrimuiSmartPro.md`): tudo o que foi modificado no jogo (arquivos, scripts, binários, shaders, configs), quais bibliotecas/shims/runtimes foram baixados ou adicionados, variáveis/flags testadas, todas as soluções tentadas que não deram certo, respostas do questionário e trechos de logs.
6. Verificar a integridade da restauração e atualizar `PORT_STATE.json` (`DESFEITO`).
7. Apresentar relatório com arquivos restaurados, removidos, alterações revertidas, backups utilizados e o link do documento de registro gerado.

**Regra crítica:** Nunca apagar `BACKUP/` nem arquivos originais do jogo.
