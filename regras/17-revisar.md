# Passo Extra — `/trimui-revisar` (Segunda Validação Cruzada com Todos os Jogos e Erros)

> **Importante:** `/trimui-revisar` funciona como um **segundo teste preventivo (somente leitura)** antes de levar o port novo ao Trimui Smart Pro. Ele revisa todos os erros, logs e soluções já registradas em **todos os outros jogos** do projeto e verifica se falta adicionar ou ajustar algo no port atual. **Não** altera, cria ou exclui arquivos do port — apenas relata e orienta o que adicionar via `/trimui-corrigir` ou `/trimui-implementar`.

## Objetivo

Evitar repetir erros que já aconteceram em outros ports do Trimui Smart Pro e reaproveitar automaticamente as soluções já confirmadas (ex.: flags, shims, ajustes de wrapper, `LD_LIBRARY_PATH`, áudio, controles, resolução `1280x720`, memória/RAM/ZRAM, `GLIBC`, `BusyBox sh`, cache de shaders, etc.).

## Fontes Obrigatórias de Consulta

1. **Port alvo (no cartão SD `<SD>:\`, `D:\` ou `E:\`):**
   - `<SD>:\Roms\PORTS\<Nome>.sh`
   - `<SD>:\Data\ports\<id>\` (`PORT_STATE.json`, `CHANGELOG.md`, `ERROR_DATABASE.md`, configs, `.env`, scripts, `logs\`, `lib\`)
   - `<SD>:\Imgs\PORTS\<Nome>.png`
2. **Histórico global de falhas e estados:**
   - `../historico_falhas/*.md` (todos os relatórios de ports pausados/desfeitos)
   - `../PAUSED_PORTS.json`, `../LAB_PORTS.json`, `../TESTING_PORTS.json`
3. **Erros e soluções de outros jogos já no projeto:**
   - `<SD>:\Data\ports\*\ERROR_DATABASE.md` e `CHANGELOG.md` (exceto o port alvo)
   - `logs\` relevantes de outros ports quando ajudarem a confirmar soluções já validadas
   - `C:\Rhuan\ports\*\` (ports finalizados, em laboratório ou pausados que tenham `ERROR_DATABASE.md` / `CHANGELOG.md`)
4. **Base técnica:**
   - `../regras/TrimuiSmartPro.md` (todas as armadilhas catalogadas de hardware, PowerVR, EGL/GLES/GL4ES, SDL2, áudio, controles, RAM, BusyBox `sh`).

## O que Cruzar e Revisar

1. **Logs e erros recorrentes de todos os jogos** (mesma engine/runtime primeiro, depois erros gerais de sistema do Trimui Smart Pro):
   - `GLIBC_*` acima de `2.28`, `DT_NEEDED` ausentes, arquitetura ou loader incorreto.
   - `BusyBox sh` / bashisms (`#!/bin/bash`, `source`, `[[ ]]`, `exec > >(...)`, `readlink -f`, CRLF, BOM).
   - Conflito `Emus/PORTS/launch.sh` (`System/lib`, GL4ES `libGL.so.1`/`libEGL.so.1`, `LIBGL_*`, `MESA_*`, `LD_PRELOAD`).
   - Armadilhas PowerVR GE8300 (`EGL/GLES`, `libtsp_gl_fix.so`, `SDL_GL_GetProcAddress`, cache de shaders de outra GPU).
   - Memória RAM (`~997 MiB` físicos, ausência de `zram0`, proibição de swapfile em exFAT, `Killed 137`, `MALLOC_TRIM_THRESHOLD_`).
   - Desempenho/clock (`scaling_governor=performance`, `scaling_max_freq`, `devfreq/*/governor=performance`, `tsp_cleanup()`).
   - Tela e proporção (`1280x720`, `16:9`, sem fundo preto/bezel se necessário, `sdl2imgshow`).
   - Controles e áudio (`gamecontrollerdb.txt`, `SDL_GAMECONTROLLERCONFIG` > `65536` bytes, `gptokeyb2`, `SELECT+START`, touch/swipe Android, backend de áudio/FFmpeg).
   - Falhas específicas de engine/runtime (Unity Android `ua_host`, GameMaker `gmloadernext`, NextOS V7, Portverse, Box64/Wine, etc.).
2. **Soluções já confirmadas em outros jogos:**
   - Identificar se uma correção que **funcionou** em outro jogo pode/deve ser adicionada ao port novo (e citar explicitamente de qual jogo veio a solução).

## Classificação Obrigatória de Cada Item

Classificar cada erro/solução encontrada nos outros jogos como:
- **`[FALTA ADICIONAR]`** — erro conhecido ou solução já validada que ainda **não** está presente no port novo (prioridade `ALTA` / `MÉDIA` / `BAIXA`).
- **`[JÁ COBERTO]`** — já aplicado/protegido no port novo (indicar onde).
- **`[RISCO NO APARELHO]`** — não pode ser confirmado no PC; observar no `tsp-launch.log` após testar.
- **`[NÃO APLICÁVEL]`** — específico de outra engine/arquitetura (listar resumidamente).

## Relatório Obrigatório

1. **Port revisado e escopo consultado** (quantos jogos em `historico_falhas/`, `<SD>:\Data\ports\` e `C:\Rhuan\ports\` foram lidos).
2. **Itens `[FALTA ADICIONAR]`** (priorizados): problema/solução, jogo(s) de referência onde ocorreu, o que está faltando no port atual, arquivo onde aplicar e recomendação objetiva.
3. **Itens `[JÁ COBERTO]`** (resumo rápido confirmando proteções herdadas/aplicadas).
4. **Itens `[RISCO NO APARELHO]`** (o que monitorar no primeiro teste real e no log).
5. **Resumo Final curto:**
   - Total de itens `[FALTA ADICIONAR]` (Alta / Média / Baixa).
   - Decisão clara:
     - Se houver itens críticos/altos faltando → recomendar **`/trimui-corrigir`** (ou **`/trimui-implementar`**) antes de testar no portátil.
     - Se não houver pendências críticas → informar que o port está **liberado para teste no Trimui Smart Pro**.
