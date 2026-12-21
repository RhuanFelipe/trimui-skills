# Estudo de Otimização — Limbo (`limbo`)

- **Data:** 2026-12-19
- **Modo:** A (Port existente no cartão SD `E:\`)
- **Foco:** Otimização geral (performance + métricas Trimui Smart Pro)
- **FPS alvo escolhido:** `30 FPS` (`vsync_hz=60`)
- **Estimativas iniciais:** 60 FPS = `35%` | 30 FPS = `92%`
- **Status:** `APROVADO / ACERTO`
- **Finalizado em:** `2026-12-21` (`/trimui-finalizar`)
- **Pacote final:** `C:\Rhuan\ports\finalizar\Limbo_versao_final\` (`limbo/`, `Limbo.png`, `Limbo.sh`)
- **FPS final atingido:** `30 FPS` estáveis (`vsync_hz=60` em `limbo.toml` + `use30hz = true` em `assets/settings.txt`)

## Métricas / Diagnóstico Anterior (log real `E:\Data\ports\limbo\log.txt`)
- Backend: Android nativo ARM64 (`limboloader`) + PowerVR Rogue GE8300 OpenGL ES 3.2.
- FPS real observado: `18–28 FPS` (`ft 0.031–0.057s`, mais de 40.100 eventos `LOW_FPS`).
- Log spam: `28.044` linhas / `2,0 MB` (`5.075` `opensl:` + `15.574` `ainput`).

## Alterações Aplicadas
1. `E:\Roms\PORTS\Limbo.sh`: POSIX `sh` (`LF`, sem BOM), `sdl2imgshow`, `tsp_cleanup()`, CPU `performance` + `1800/2000 MHz`, `devfreq=performance`, `zram0 512M lz4`, `LD_LIBRARY_PATH` priorizando `/usr/trimui/lib:/usr/lib`, remoção de `MESA_GLES_VERSION_OVERRIDE`, redirecionamento do spam de log para `/dev/null` (log leve em `logs/tsp-launch.log`).
2. `E:\Data\ports\limbo\limbo.toml`: `displayWidth=1280`, `displayHeight=720`, `vsync_hz=60`.
3. `E:\Data\ports\limbo\assets\settings.txt`: `use30hz = true`, `fluctuation_detectionon = false`.
4. `E:\Data\ports\limbo\assets\data\shaders\gles\renderobject.fx`: `precision highp float;` → `precision mediump float;`.

## Backup
- `C:\Rhuan\ports\otimizar-port\limbo\BACKUP\pre_otimizacao_20261219_192836\`

## Resultado no Aparelho (Finalizado)
- **2026-12-19 (1º teste):** `tsp-launch.log` confirmou boost de CPU `conservative->performance`, `1200000->2000000` e saída limpa (`rc=0`). Porém, a alteração `precision highp float;` → `precision mediump float;` em `assets/data/shaders/gles/renderobject.fx` deixou o personagem invisível (só pedaços visíveis) na PowerVR GE8300.
- **Lição aprendida:** **não** reduzir `precision highp float;` para `mediump` em `renderobject.fx` no Limbo (afeta vértices/pack/unpack de intensidade/alpha do personagem).
- **Correção aplicada (`/trimui-corrigir`):** `renderobject.fx` restaurado ao original (`highp`).
- **2026-12-21 (`/trimui-finalizar` — `APROVADO / ACERTO`):**
  - Log final confirmado no SD (`E:\Data\ports\limbo\logs\tsp-launch.log`): `cpu_gov=conservative->performance`, `cpu_max=1200000->2000000`, `mem_kb=997816`, `zram=0`, `game exited rc=0`, `cleanup done rc=0`.
  - Configuração final vencedora gravada no SD (`E:\`) e exportada para `C:\Rhuan\ports\finalizar\Limbo_versao_final\`:
    - `Limbo.sh`: POSIX `sh` (`LF`, sem BOM), `sdl2imgshow`, `tsp_cleanup()`, CPU `performance` até `2000 MHz`, `devfreq=performance`, `zram0 512M` condicional, limpeza GL4ES/Mesa, `LD_LIBRARY_PATH="/usr/trimui/lib:/usr/lib:$GAMEDIR/libs.${ARCH_DIR}"`, silenciamento do spam de `limboloader` (`>/dev/null 2>&1`).
    - `limbo.toml`: `displayWidth=800`, `displayHeight=600`, `vsync_hz=60` (versão real no SD).
    - `assets/settings.txt`: `use30hz = true`.
    - `assets/data/shaders/gles/renderobject.fx`: original (`precision highp float;`).
