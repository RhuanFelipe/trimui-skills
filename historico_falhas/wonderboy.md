# Histórico de Falhas — Wonder Boy: The Dragon's Trap (`wonderboy`)

- **Data:** 2026-12-14
- **Projeto:** `Wonder Boy: The Dragon's Trap` (`port_id`: `wonderboy`)
- **Origem:** `<PASTA_PORTS>\WONDER_BOY_DANI`
- **Engine / Runtime:** Biblioteca Android `native/libwb.so` (`GooglePlay Touch Mobile`, OpenGL ES 3.0, SoLoud) carregada via `wonderboy-host` + `libwonderboy.so` + `runtime/ld-linux-aarch64.so.1` (`GLIBC_2.17`).
- **Status final:** `DESFEITO` (`/trimui-desfazer`)

---

## Respostas do Questionário de Diagnóstico

1. **Não abriu / Tela preta ao iniciar:** Não
2. **Fechou sozinho (crash) durante a execução:** Sim (fecha ao entrar no menu / parte de iniciar)
3. **Travou / Congelou:** Não
4. **Engasgou (stuttering):** Não
5. **Queda de FPS / Lentidão constante:** Não
6. **Problema de áudio:** Não
7. **Problema nos controles:** Não
8. **Problema visual / gráfico:** Sim (abriu em quadrado menor `720x540` antes da T14; após T14 abriu em tela cheia `1280x720`, porém com imagens pixeladas/bugadas no menu)
9. **Observação geral / Outro motivo:** Não

---

## Tudo o que foi modificado, adicionado ou testado

### 1. Scripts e lançadores
- **`Roms/PORTS/Wonder Boy.sh`** (criado/reescrito em POSIX `/bin/sh`, `LF`, sem BOM):
  - Limpeza de variáveis conflitantes (`LD_PRELOAD`, `SDL_VIDEODRIVER`, `LIBGL_*`, `MESA_*`, `GALLIUM_DRIVER`, `__EGL_VENDOR_LIBRARY_FILENAMES`, `SDL_VIDEO_EGL_DRIVER`, `PYTHONHOME`, `PYTHONPATH`).
  - Variáveis testadas: `LD_LIBRARY_PATH="/usr/trimui/lib:/usr/lib"`, `SDL_VIDEO_GL_DRIVER="libGLESv2.so"`, `SDL_OPENGL_ES_DRIVER=1`, `DISPLAY_WIDTH=1280`, `DISPLAY_HEIGHT=720`, `SDL_GAMECONTROLLERCONFIG_FILE`.
  - Tuning de CPU (`scaling_governor=performance`, `scaling_max_freq` 2000/1800 MHz), `devfreq/*/governor=performance` e `zram0` `512M` (`lz4`) com `trap tsp_cleanup`.
  - Splash via `sdl2imgshow` (`2s`) e execução de `preparar.py` com `console-preparer/progress` quando necessário.
- **`Data/ports/wonderboy/tsp-launch.sh`** (criado em POSIX `/bin/sh`):
  - Variáveis: `MALLOC_ARENA_MAX=2`, `MALLOC_TRIM_THRESHOLD_=65536`, `MALLOC_MMAP_THRESHOLD_=65536`, `SDL_GAMECONTROLLER_USE_BUTTON_LABELS=0`, `ALSOFT_DRIVERS=alsa`, `PORT_FPS_HUD=0`, `unset WONDERBOY_LETTERBOX WONDERBOY_PANEL_STRETCH ALSA_CONFIG_*`.
  - Execução via `runtime/ld-linux-aarch64.so.1 --library-path "/usr/trimui/lib:$GAMEDIR/runtime/lib:/usr/lib" --preload "$GAMEDIR/libtsp_wb_fix.so:$GAMEDIR/libwonderboy.so" "$GAMEDIR/wonderboy-host"`.
- **`Data/ports/wonderboy/launch.sh`**: ajustado inicialmente no `/implementar` para fallback `PORTLANDIA_FIRMWARE=TrimUI` (substituído na prática pelo `tsp-launch.sh`).

### 2. Shim / Biblioteca adicionada (`libtsp_wb_fix.so`)
- Fonte em `<PASTA_PORTS>\WONDER_BOY_DANI\src\tsp_wb_fix.c`, compilado via Docker `quay.io/pypa/manylinux2014_aarch64` (`gcc -shared -fPIC -O2 -nostartfiles -Wl,-z,now -Wl,-z,relro -ldl`), `NEEDED` apenas `libdl.so.2` e `libc.so.6`, máximo `GLIBC_2.17`.
- Backups preservados em `<PASTA_PORTS>\WONDER_BOY_DANI\BACKUP\`:
  - `tentativa6`, `tentativa7_pthread_bug`, `tentativa8_lazybind_missing`, `tentativa9_weaksyms`, `tentativa10_sem_getprocaddress`, `tentativa11`, `tentativa12_unpack`, `tentativa13`, `tentativa14`.

### 3. Soluções tentadas e resultados observados (Tentativas 1 a 15)
1. **T1 (POSIX `sh`):** Corrigiu erro `bash: not found`; jogo passou a iniciar o preparador.
2. **T2 (extração prévia no PC + splash 2s):** Corrigiu travamento aparente durante `preparar.py` (`exit=125`).
3. **T3 (`libtsp_wb_fix.so` 1280x720 + no-op em `wonderboy_fullscreen_present`):** Eliminou `SIGBUS` de `glBlitFramebuffer` no primeiro frame.
4. **T4–T6 (hook `sigaction` + decodificador ETC1/ETC2→RGBA8):** Identificou `SIGBUS` em `glCompressedTexImage2D` para ETC2 não múltiplo de 4 (`765x345`), mas após decodificar em CPU passou a dar `SIGBUS` em `glTexImage2D` (`170x159`).
5. **T7–T11 (reescrita do shim, remoção de `libpthread`, `-Wl,-z,now`, `-nostartfiles`, interceptação via `SDL_GL_GetProcAddress`, logs em `stderr`):** Resolveu carregamento/interceptação no linker `ld-linux-aarch64.so.1`; crash em `170x159` (`libGLESv2.so+0xdec40`) persistiu.
6. **T12 (zerar `GL_UNPACK_*`/PBO + decisão só no nível 0):** Refutado pelo log (`unpack` já era padrão) e crash em `170x159` persistiu.
7. **T13 (`glGetIntegerv(GL_TEXTURE_BINDING_2D)` + spinlock):** Confirmou no log que `tex=81` (`170x159`) falhava já no `lvl=0` (e `libwb.so` não usa contexto GL na `loadingthread`); usuário também relatou tela em quadrado menor (`720x540`).
8. **T14 (hooks `SDL_GetCurrentDisplayMode`/`SDL_GetDisplayMode`/`SDL_GetDesktopDisplayMode` para `1280x720` + `glTexImage2D(NULL)` + `glTexSubImage2D` em faixas de 16 linhas + ring buffer GL):** Corrigiu a tela cheia `1280x720`, mas imagens do menu ficaram pixeladas (falta de modos ETC2 T/H/Planar na CPU) e deu `SIGBUS` em `glTexSubImage2D` (`libGLESv2.so+0xdd29c`, `fault=0x7f65998000`) em `tex=78` (`170x159`).
9. **T15 (envio direto em hardware via `glCompressedTexImage2D` no nível 0 alinhado a múltiplo de 4 + `MAX_LEVEL=0`):** Compilada e gravada em `E:\` (`sha256=767e25eccb8934b8ff0c7cc972285b389ad00ae7ba1aa8b0cdc635f9d67caaac`), não testada antes do `/desfazer`.

---

## Trechos relevantes de log (`game.log` da T14)

```
[wonderboy/display] native-sized 4:3 render=720x540
[tsp_wb_fix] SDL_GetCurrentDisplayMode (1280x720 -> 1280x720)
[tsp_wb_fix] SDL_CreateWindow -> 1280x720 win=0x7fafa223d0
...
Total texture footprint is now 67 MB
[tsp_wb_fix] decode tex=75 lvl=0 fmt=0x9278 970x90
[tsp_wb_fix] decode tex=77 lvl=0 fmt=0x9278 341x848
[tsp_wb_fix] decode tex=78 lvl=0 fmt=0x9278 170x159
[tsp_wb_fix/crash] sig=7 si_code=2 fault=0x7f65998000
[tsp_wb_fix/bt#02] 0x7f7bb9529c /usr/lib/libGLESv2.so+0xdd29c ?
```

## O que pesquisar caso o port seja tentado novamente

1. Validar se o envio hardware ETC2 alinhado a múltiplo de 4 (T15) evita o `SIGBUS` em `170x159`.
2. Se o crash for limite de memória CMA/GPU no Trimui Smart Pro (1 GB RAM), investigar redução/substituição das texturas `tex/UI/Platforms/Mobile/` (~35 MB de controles touch não usados no TSP) e liberação dos PNGs de introdução (`~25 MB`).
3. Preferir builds Linux nativos (sem camada Android `GooglePlay Touch Mobile` + wrapper 4:3 fechado).
