# Estudo de Otimização — `wario-shakeit` (*Wario Land: Shake It!*)

- **Data:** 2026-12-24
- **Modo:** A (port já em andamento no cartão SD `E:\`)
- **Foco:** Otimização geral (CPU/GPU/ZRAM)
- **FPS alvo escolhido:** 30 FPS (Modo Fluidez — `quality=auto` / `logic_steps=3`)
- **Estimativas pré-aplicação:**
  - 60 FPS: `2%` (gargalo de CPU `63.7–91.3 ms/frame` no Cortex-A53 @ 2.0 GHz)
  - 30 FPS: `25%` a 30 FPS fixos (`~70%` de velocidade jogável com `logic_steps=3`)
- **Status:** `APROVADO / ACERTO` (Finalizado via `/trimui-finalizar` em 2026-12-25)

## Alterações Aplicadas (Antes vs. Depois)

| Arquivo | Parâmetro | Antes | Depois | Motivo |
|---|---|---|---|---|
| `NEXTOSSETTINGS.txt` | `quality` | `high` (`logic_steps=2`) | `auto` (`logic_steps=3`) | Reduz ~33% do trabalho de renderização por ciclo lógico (teto de 20 draw FPS = 60 ciclos nativos/s) |
| `Wario Land - Shake It!.sh` | `WARIO_RENDER_PERCENT` | `80` | `80` (mantido) | Testar `70` causou abort fatal (`WARIO_RENDER_PERCENT must be 80 or 100`); `80` é o único valor reduzido aceito pelo runtime |
| `Wario Land - Shake It!.sh` | `zram0` init | `disksize == 0` + `lz4` | `reset` condicional + `zstd/lz4/lzo` + `512M/536870912` | Corrigir `zram=0` observado no `tsp-launch.log` |
| `UserData/Config.toml` | `rumble` | `true` | `false` | Evitar overhead de HLE/rumble no TSP |

## Desfecho no Aparelho
- **Resultado:** `APROVADO / ACERTO` — Testado no Trimui Smart Pro (`2026-12-24 17:14–17:16`, `D:\Data\ports\wario-shakeit\log.txt` e `tsp-launch.log`).
- **Métricas observadas:** `native_cycles=57.92/s`, `draw_cycles=18.97/s` (`steps=3`, alvo 30 FPS / Modo Fluidez), saída limpa com `SELECT+START` (`status=0`).
- **Pacote final:** `C:\Rhuan\ports\finalizar\Wario Land - Shake It!_versao_final\`.
