# Estudo de Otimização — Katana ZERO (`katanazero`)

- **Port:** Katana ZERO (`D:\Roms\PORTS\Katana ZERO.sh` / `D:\Data\ports\katanazero`)
- **Modo:** A/B (Port já instalado no cartão SD `D:\` via PortMaster, sem histórico prévio no sistema)
- **Data:** 2026-12-17 → Finalizado em 2026-12-18
- **FPS Alvo Final:** **30 FPS** (atualizado após teste em 60 FPS)
- **Estimativas iniciais:** 60 FPS (`85%`) | 30 FPS (`95%`)
- **Status Final:** **`APROVADO / ACERTO`** (aprovado no laboratório e concluído via `/finalizar`)

## Gargalos Diagnosticados

- `Free memory = 4041016 bytes (3.85 MB)` e encerramento com `Killed` (OOM) no `log.txt`.
- Quedas de desempenho (`~!BELOW THRESHOLD: -78.52/70, lag dips:1`), `ALSA underrun` em 60 FPS e `///FLUSHING TEXTURE PAGES///`.
- Ausência de ZRAM no kernel, `devfreq` fora de `performance` e CPU limitada (`1200 MHz`).

## Soluções Vencedoras Comprovadas no Trimui Smart Pro

- **CPU & Bus:** `scaling_governor=performance` + `scaling_max_freq` até `2000 MHz` (fallback `1800 MHz`) e `/sys/class/devfreq/*/governor=performance` com restauração em `tsp_cleanup()`.
- **Trava estável de 30 FPS:** [libtsp_fps30.so](file:///D:/Data/ports/katanazero/lib/libtsp_fps30.so) (`aarch64`, `GLIBC_2.17`) carregada via `LD_PRELOAD` (substituindo 60 FPS que causava `ALSA underrun` e `lag dips`).
- **PowerVR / VRAM:** `"disable_depth": true` e `"disable_rumble": true` em `gmloader.json`.
- **Memória / Heap:** `MALLOC_TRIM_THRESHOLD_=65536` e `MALLOC_MMAP_THRESHOLD_=65536` (removido swapfile `dd` 256 MB em exFAT que causava lentidão na abertura).
- **Abertura & Ambiente:** `tools/splash` original em segundo plano (`&`), `LD_LIBRARY_PATH` isolado com `/usr/trimui/lib:/usr/lib` na frente e log rotativo em `logs/tsp-launch.log`.
