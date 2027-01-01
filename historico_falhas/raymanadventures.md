# Registro de Falha e Reversão — Rayman Adventures (`raymanadventures`)

- **Jogo:** Rayman Adventures (`raymanadventures`)
- **Engine / Runtime:** Portverse (`raymanadv` `aarch64`, `GLIBC_2.17`) + motor Android UbiArt Framework (`libuaf.so`, 38 MB) + `main.2086.com.ubisoft.raymanadventures.obb` (423 MB), PowerVR Rogue GE8300 (`OpenGL ES 3.2`)
- **Data da reversão:** 2026-12-25 22:25
- **Status final:** `DESFEITO` (vindo de `/trimui-otimizar-port`, `origem_otimizacao: true`)

---

## Respostas do Questionário (`/trimui-desfazer`)
1. **Não abriu / Tela preta logo ao iniciar?** Não
2. **Fechou sozinho (crash) durante a execução?** Não
3. **Travou / Congelou?** Não
4. **Engasgou (stuttering) em certos momentos?** **Sim**
5. **Queda de FPS / Lentidão constante?** **Sim**
6. **Problema de áudio?** Não
7. **Problema nos controles?** **Sim**
8. **Problema visual / gráfico?** Não
9. **Observação geral / Outro motivo:** Não — apenas lentidão/engasgos já informados

---

## Tudo o que foi modificado e testado

### 1. Arquivos alterados / criados durante o port
- `Roms/PORTS/Rayman Adventures.sh`: reescrito em POSIX `sh` (`LF`, sem BOM) com `sdl2imgshow`, CPU `performance` (até `2000 MHz`), `devfreq/*/governor=performance`, ZRAM condicional `512M` (`zstd/lz4/lzo` fallback), `tsp_cleanup()`, limpeza de `LIBGL_*`/`MESA_*`/`LD_PRELOAD`, `LD_LIBRARY_PATH="/usr/trimui/lib:/usr/lib:$DIR/libs"`, `SDL_VIDEO_GL_DRIVER="libGLESv2.so"`, `SDL_OPENGL_ES_DRIVER=1`, `MALLOC_TRIM_THRESHOLD_=65536`, `MALLOC_MMAP_THRESHOLD_=65536`.
- `portverse/fonte/bionic.c`: `pthread_setname_np` no-op, atraso ampliado em `b_create` (`0x1800000..0x1ae0000`), `b_setjmp`/`b_longjmp` em assembly puro, proteções nulas em `pthread_join`/`detach`/`cancel`/`kill`/mutex/cond.
- `portverse/fonte/main.c`: `SIMULAR_WIFI`, `MOEDAS_INFINITAS` (9999 gemas / 50 frangos), neutralização de `RLC_SocialManager::openMenuAskFriendsOrWatchVideo`, swipe Android no D-Pad/Analógico Esquerdo e conexão de `RESOLUCAO` (`PV_RESOLUCAO`) a `setTargetScreenResolution` + `setEnableResolutionLimitation(1)`.
- `portverse/config.txt`: testados `PERFIL=leve`, `QUALIDADE=1`, `TEXTURAS=16bits` → `meia` → `16bits`, `LIMITE_FPS=60` → `30`, `VSYNC=sim` → `nao`, `TRAVAR_30=auto` → `sim`, `RESOLUCAO=auto` → `65` → `75`.
- `raymanadv`: recompilado via Docker (`quay.io/pypa/manylinux2014_aarch64`, `GLIBC_2.17`).

### 2. Soluções tentadas que não resolveram o desempenho
- **Redução de texturas (`TEXTURAS=meia`) + `LIMITE_FPS=30` + `VSYNC=nao` (`21:29:54`):** reduziu envio de texturas de `128 MB` para `30 MB`, menus travaram em `30.2 FPS`, mas gameplay continuou em **`20.8 – 24.5 FPS`** (`pior quadro 76 – 141 ms`).
- **Redução de resolução interna (`RESOLUCAO=65` via `setTargetScreenResolution(0, 0.65f)` + `setEnableResolutionLimitation(1)`, confirmado em `saves/deviceconfig.benchmark`) (`21:46:38`):** gameplay permaneceu em **`21.2 – 24.7 FPS`** (`pior quadro 53 – 155 ms`, `~598 MB` RAM livres).
- **Conclusão técnica:** O motor `libuaf.so` (UbiArt Framework) é **CPU-bound** no Allwinner A133P (`4× Cortex-A53`), levando ~`40–45 ms` por quadro na lógica/animações/chamadas de desenho (`1200–1970 draw calls/s`), além de engasgos na decodificação síncrona de texturas DXT em CPU (`gl.c`) e limitações de controle touch/swipe.

### 3. Trechos de Logs (`tsp-launch.log`)
```text
[PV 0.98] escala interna: 0.65 (65%)
[PV 28.38] fps 30.2, pior quadro 20 ms, RAM do jogo 211 MB (motor 174), livre 612 MB
[PV 58.49] fps 24.7, pior quadro 155 ms, RAM do jogo 208 MB (motor 165), livre 615 MB | desenhos 9043, texturas 1756 (20890 KB enviados)
[PV 68.53] fps 21.2, pior quadro 140 ms, RAM do jogo 225 MB (motor 183), livre 597 MB | desenhos 12016, texturas 2785 (28626 KB enviados)
[PV 98.57] fps 23.1, pior quadro 134 ms, RAM do jogo 224 MB (motor 179), livre 598 MB | desenhos 19705, texturas 3025 (30768 KB enviados)
```

### 4. O que pesquisar caso o port seja tentado novamente no futuro
- Avaliar remoção do dithering com divisões (`q8`) em `gl.c` e uso de `SDL_GL_DEPTH_SIZE=16` / `enableVHSFX=false` para reduzir picos de `134–155 ms`, além de revisão do mapeamento de controles (Analógico/D-Pad vs swipe touch). Porém, dificilmente sustentará `30 FPS` constantes em gameplay no A133P devido à carga de CPU de `libuaf.so`.
