---
name: trimui-desfazer
description: >-
  Use this skill when the user invokes /desfazer or asks to revert/undo changes made to a
  Trimui port ("desfazer", "reverter", "voltar backup"). Has priority over any stage, restores
  files from BACKUP/ using CHANGELOG.md/PORT_STATE.json, never deletes backups or original
  game files, and verifies restoration integrity.
---

# Trimui — Desfazer (`/desfazer`)

Siga integralmente as regras de:
- `C:\Users\09165616405\.gemini\config\rules\Trimui\00-sistema-e-regras.md`
- `C:\Users\09165616405\.gemini\config\rules\Trimui\06-desfazer.md`

## Procedimento (Prioridade Máxima)

1. **Questionário obrigatório antes de reverter:** usar `ask_question` para perguntar ao usuário cada sintoma com opções clicáveis **`Não`** e **`Sim`** (e campo aberto `"Outro"` para observação/momento exato):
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
4. Restaurar os arquivos originais e remover apenas arquivos criados no processo atual quando seguro.
5. **Gerar documentação completa de tentativas, modificações e falhas:** antes de concluir, consolidar em `ERROR_DATABASE.md` / `CHANGELOG.md` do projeto e em `C:\Users\09165616405\.gemini\config\rules\Trimui\historico_falhas\<id_port>.md` (sem gravar falhas em `TrimuiSmartPro.md`): tudo o que foi modificado no jogo (arquivos, scripts, binários, shaders, configs), quais bibliotecas/shims/runtimes foram baixados ou adicionados, variáveis/flags testadas, todas as soluções tentadas que não deram certo, respostas do questionário e trechos de logs.
6. Verificar a integridade da restauração e atualizar `PORT_STATE.json` (`DESFEITO`).
7. Apresentar relatório com arquivos restaurados, removidos, alterações revertidas, backups utilizados e o link do documento de registro gerado.

**Regra crítica:** Nunca apagar `BACKUP/` nem arquivos originais do jogo.
