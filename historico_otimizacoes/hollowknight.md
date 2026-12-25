# Histórico de Otimização — Hollow Knight (`hollowknight`)

- **Modo:** B (port externo via `C:\Rhuan\ports\otimizar-port\hollowknight`)
- **Data:** 2026-12-23T10:56:12-03:00
- **Foco:** FPS baixo / quedas de frame (CPU/GPU) — relatado rodando a no máximo 20 FPS
- **FPS alvo escolhido:** `60 FPS` (estimativas diagnósticas: `60 FPS = 20%`, `30 FPS = 85%`)
- **Status:** `EM_TESTE_AGUARDANDO_LABORATORIO`

## Otimizações Aplicadas
1. Wrapper `HollowKnight.sh` em POSIX `sh` (`LF`, sem BOM) com `sdl2imgshow`, `tsp_cleanup()`, isolamento PowerVR/GLES (`/usr/trimui/lib:/usr/lib`) e limpeza de GL4ES/Mesa.
2. CPU `scaling_governor=performance`, `scaling_max_freq` até `2000 MHz` (fallback `1800 MHz`), `devfreq/*/governor=performance` e `zram0 512M` (`lz4`) condicional.
3. `LOWMEM=1` (`MALLOC_ARENA_MAX=2`, `MALLOC_TRIM_THRESHOLD_=65536`, `MALLOC_MMAP_THRESHOLD_=65536`, `GC_FORCE_UNMAP_ON_GCOLLECT=1`).
4. `hk.toml`: `textureMaxDim = 2048`.
5. `GraphicsSettings.txt`: `Low:1`, `Medium:0`, `High:0`, `Resolution(Height):480`, `DisableBlackBars:1`, `FXAA:0`.
6. `com.TeamCherry.HollowKnight.v2.playerprefs.json`: `ShaderQuality=0`, `VidParticles=0`, `VidTFR=60`, `VidVSync=0`.

## Atualização 2026-12-23 11:19 (Correção de Tela Magenta)
- No primeiro teste no TSP: `gov_changed=1`, `freq_changed=1`, `exit_status=0`, mas o mundo renderizou em magenta (`#FF00FF`) atrás do HUD.
- Ajustado `TEXDIM=0` (`textureMaxDim=0`), `ShaderQuality=1` e `Medium:1` (`480p`), mantendo `VidParticles=0`, `VidTFR=60`, `LOWMEM=1` e CPU `2000 MHz`.
