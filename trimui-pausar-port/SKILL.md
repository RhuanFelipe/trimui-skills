---
name: trimui-pausar-port
description: >-
  Use this skill when the user invokes /trimui-pausar-port or asks to pause a Trimui port that is not
  working yet ("pausar port", "pausar-port", "salvar progresso e tirar do SD"). Runs the same
  interactive diagnostic questionnaire as /trimui-desfazer, saves the current development from D:\ back
  to the port's folder on C:\, cleans only that port from D:\, logs what failed, and provides
  technical analysis on what is missing, what to research, and how to improve it later.
---

# Trimui — Pausar Port (`/trimui-pausar-port`)

> Os caminhos que começam com `../` partem da pasta desta skill. Antes de agir, leia a seção "Caminhos e configuração local" de `../regras/00-sistema-e-regras.md`.

Siga integralmente as regras de:
- `../regras/00-sistema-e-regras.md`
- `../regras/08-pausar-port.md`
- `../regras/TrimuiSmartPro.md`

## Procedimento

1. **Selecionar qual port pausar (OBRIGATÓRIO primeiro):** antes do questionário, escanear **todas** as pastas de ports ativos em `C:\Rhuan\ports\` (`portar\`, `retornar-port\`, `laboratorio\`, `otimizar-port\`, `update\`) e também verificar o que está em `<SD>:\Data\ports\` (`D:\` ou `E:\`). Listar os ports encontrados com a sua etapa/estado atual e usar `ask_question` para o usuário **escolher exatamente qual port deseja pausar**. Nunca assumir um port automaticamente.
2. **Questionário obrigatório (mesmo do `/trimui-desfazer`):** após o usuário escolher o port, usar `ask_question` para perguntar ao usuário cada sintoma com opções clicáveis **`Não`** e **`Sim`** (e campo aberto `"Outro"` para observação/momento exato):
   - Não abriu / Tela preta ao iniciar;
   - Fechou sozinho (crash) e em que parte;
   - Travou / Congelou e em que momento;
   - Engasgou (stuttering) e em que momento;
   - Queda de FPS / Lentidão constante e em qual parte;
   - Problema de áudio;
   - Problema nos controles;
   - Problema visual / gráfico;
   - Observação geral / Outro motivo.
2. **Coletar logs e identificar caminhos:** ler logs recentes no `D:\` (`tsp-launch.log`, `log.txt`, `runs/latest`) e localizar a pasta de trabalho do port no `C:\`.
3. **Salvar progresso do `D:\` em `C:\Rhuan\ports\pausar-port\<id_port>\` e limpar `D:\`:** criar `C:\Rhuan\ports\pausar-port\` se não existir, mover a pasta do port de `portar\` para `pausar-port\<id_port>\`, copiar todo o port atual de `D:\` (`Roms/PORTS/<Nome>.sh`, `Data/ports/<id>/`, `Imgs/PORTS/<Nome>.png`) preservando `BACKUP/` e `_backup_original/`, validar a cópia e só então remover esse port de `D:\`.
4. **Registrar o ocorrido e gerar documentação completa:** atualizar `PORT_STATE.json` (`PAUSADO`), `CHANGELOG.md`, `ERROR_DATABASE.md` do projeto, o índice central `../PAUSED_PORTS.json` e o relatório em `../historico_falhas/<id_port>.md` consolidando: tudo o que foi modificado no jogo (arquivos, scripts, binários, shaders, configs), quais bibliotecas/shims/runtimes foram baixados ou adicionados, variáveis/flags testadas, todas as soluções tentadas que não deram certo, respostas do questionário e logs (sem salvar falhas na tabela definitiva de `TrimuiSmartPro.md`).
5. **Relatório de retomada:** explicar o diagnóstico provável (renderização, incompatibilidade, libs, controles, RAM, etc.), o que está faltando, o que pesquisar e o que fazer para melhorar o port quando retomar.

**Regra crítica:** Nunca apagar o port de `D:\` antes de confirmar a cópia íntegra no `C:\`, e nunca apagar `BACKUP/` ou `_backup_original/`.
