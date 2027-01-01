# Histórico de Otimizações — wario-shakeit (Wario Land: Shake It!)

## 2026-12-30 15:32 — Rodada 2 (Quedas de frame na fase do boss `PSL_A1_S5_L1_02_A`)

- **Gargalo medido no log real (`runs/1798653038-20424/app.stderr`):**
  - Fases normais: `12.8 – 20.0 fps` (méd. `17.0`), `~103` draws/frame, CPU `45 – 55 ms`.
  - Luta do boss: `6.87 – 9.11 fps`, `639 – 1114` draws/frame, CPU `69 – 117 ms`, `worker enc 15 – 26 ms`, `pres 2.7 – 3.0 ms`.
- **Viabilidade:** `60 FPS` inviável no A133P (teto nativo com `logic_steps=3` é `20 draw FPS` = `60` ciclos lógicos/s). `WARIO_LOGIC_STEPS` aceita apenas `1`, `2` ou `3`.
- **Alterações aplicadas em `E:\Roms\PORTS\Wario Land - Shake It!.sh`:**
  - Backup: `BACKUP/pre_otimizacao_20261230_153200/Wario Land - Shake It!.sh`
  - Adicionado: `WARIO_MATRIX_MEMO=1`, `WARIO_TEXTURE_GENERATIONS=1`, `SPM_TEV_LEAN=1`, `SPM_PIN_THREADS=1`, `SPM_REVERB_ASYNC=1`, `WARIO_REVERB_ASYNC=1`, `SPM_CPU_BATCH=1`, `SPM_DRAW_MEMO=1`, `SPM_CLIP_CULL=1`, `SPM_FAST_CLIP=1`.
- **Status:** Aguardando reteste no Trimui Smart Pro.
