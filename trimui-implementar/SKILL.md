---
name: trimui-implementar
description: >-
  Aplica em D:\ todas as melhorias de desempenho, FPS, clock, gráficos, imagem, áudio e controles
  de TrimuiSmartPro.md após a análise (/trimui-analisar), registrando cada alteração em
  CHANGELOG.md e PORT_STATE.json.
  Use com /trimui-implementar ou ao pedir "implementar" / "aplicar melhorias".
---

# Trimui — Implementar (`/trimui-implementar`)

> Os caminhos que começam com `../` partem da pasta desta skill. Antes de agir, leia a seção "Caminhos e configuração local" de `../regras/00-sistema-e-regras.md`.

Siga integralmente as regras de:
- `../regras/00-sistema-e-regras.md`
- `../regras/02b-implementar.md`
- `../regras/TrimuiSmartPro.md`
- `../regras/16-gamemaker.md` — **só se houver `data.win`/`gmloadernext`** (conversão `game.droid`, wrapper aarch64, RAM sem swap em exFAT)

## Procedimento

1. Ler o port diretamente do disco `D:\` (`D:\Roms\PORTS\`, `D:\Data\ports\`, `D:\Imgs\PORTS\`) e revisar o resultado do `/trimui-analisar`.
2. **Instalar dependências e adaptar via Docker (quando aplicável):** baixar/instalar todos os arquivos e libs faltantes identificados no `/trimui-analisar` (oficiais primeiro; alternativa mais próxima se não houver oficial). Se precisar de **Docker** para compilar/adaptar algum runtime ou lib (`GLIBC <= 2.28`), confirmar com o usuário antes de usar o Docker, validar com `tsp_elfinfo.py` e instalar no port.
   - **GameMaker (`data.win`):** é nesta etapa que o port testável é montado — baixar `gmloadernext.aarch64` + wrapper da mesma versão, instalar libs aarch64 e converter os dados do usuário para `assets/game.droid`, conforme `../regras/16-gamemaker.md`.
3. Aplicar todas as melhorias possíveis de desempenho/FPS (CPU `scaling_max_freq` até `2000 MHz`, `scaling_governor=performance`, `devfreq/*/governor=performance`, `zram` condicional), vídeo/imagem (`1280x720`, `LIBGL_FB=2`, `EGL/GLES` nativo ou otimizações `gl4es`/shaders, splash `sdl2imgshow` se pesado) e controles/áudio — **verificando sempre se o jogo é Android ou PC** para adaptar os controles aos botões físicos do Trimui Smart Pro (em jogos Android touch/swipe, mapear D-Pad/Analógico Esquerdo para deslize e Analógico Direito + `R2`/`R3` para cursor/toque; em PC, `gamecontrollerdb.txt`/`gptokeyb`).
   - **Capa obrigatória:** se `D:\Imgs\PORTS\<Nome>.png` ainda não existir, buscar a **arte conceitual/oficial** do jogo e gerar a capa em `848x1229` px (PNG, sem distorcer) no padrão **cabeçalho preto no topo** (`TRIMUI SMART PRO` + silhueta do portátil + `CROSSMIX` com detalhes em **roxo suave** `#A78BFA` / `#B388FF`) + arte abaixo + rodapé `adaptação feita por ig: @rhuanfelipee` conforme `TrimuiSmartPro.md`.
4. Validar `LF` sem BOM e sintaxe POSIX `sh` dos scripts editados.
5. **Atualizar cache de ports (`<SD>:\Roms\PORTS\PORTS_cache7.db`):** quando existir no cartão montado (`D:\` ou `E:\`), verificar quantos jogos estão registrados em `PORTS_roms`, adicionar/atualizar o port atual (`<Nome>.sh` + `Imgs/PORTS/<Nome>.png`), validar `PRAGMA integrity_check = ok` e reportar o total atualizado.
6. Registrar as alterações em `CHANGELOG.md` e `PORT_STATE.json`.
7. **Recalcular Percentual de Acerto e Resumo Final obrigatório:** após implementar todas as adaptações, refazer o cálculo do **Percentual de Acerto (`0%` a `100%`)** nos 4 blocos (estrutura `20%`, binários/libs `30%`, scripts/vídeo `25%`, configs/riscos `25%`), exibir um resumo objetivo do que foi implementado e encerrar com um bloco final curto contendo o **TOTAL (`XX%`) atualizado**, o status (`APROVADO`, `APROVADO COM RESSALVAS` ou `REPROVADO`) e a orientação para o próximo passo (`/trimui-testar`).

**Regra crítica:** Nunca modificar arquivos protegidos por SHA-256 no NextOS V7 (`nxrun.plan`, `runtime/*`, launcher interno).
