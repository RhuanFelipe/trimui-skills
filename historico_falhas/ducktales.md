# Histórico de Falha — DuckTales: Remastered (`ducktales`)

- **Data:** 2026-12-22
- **Projeto:** `DuckTales: Remastered` (`port_id`: `ducktales`)
- **Origem:** `C:\Rhuan\ports\portar\DuckTales - Remastered - Universal - V7 1.1.0`
- **Etapa interrompida:** `/trimui-corrigir` → `/trimui-desfazer`
- **Engine / Runtime:** NextOS V7 (`0.7.37`, `nxrun` `0.7.14`) — **Pocket Native + Adaptado de Android** (`1.0.3` Google Play `com.disney.ducktalesremastered_goo`, `libDuckTales.so` + `libfmodex.so` + `libfmodevent.so` + `main.124` OBB 595 MB, **32-bit `armhf`** via ponte `muGL` no Trimui Smart Pro `aarch64` / Kernel `4.9.191`).
- **Status final:** `DESFEITO` (`/trimui-desfazer`)

---

## Questionário de Diagnóstico
1. **Não abriu / Tela preta logo ao iniciar?** Sim
2. **Fechou sozinho (crash) durante a execução?** Sim
3. **Travou / Congelou?** Sim
4. **Engasgou (stuttering)?** Não
5. **Queda de FPS / Lentidão constante?** Não
6. **Problema de áudio?** Não
7. **Problema nos controles?** Não
8. **Problema visual / gráfico?** Não
9. **Observação geral / Outro motivo:** Não

---

## Arquivos Criados/Modificados e Bibliotecas Adicionadas (Removidos do SD)
- **Wrapper público:** `Roms/PORTS/DuckTales - Remastered.sh` (POSIX `sh`, `LF`, `sdl2imgshow`, limpeza GL4ES, `performance` 2000 MHz, `devfreq`, `zram0` condicional).
- **Launcher `muGL`:** `Data/ports/ducktales/mugl-launch.sh` (`MUGL_PROFILE=gles2`, `MUGL_EGL_DEVICE=1`, `MUGL_PRESENT_PBUFFER=1`, `SDL_VIDEODRIVER=mugl`, `SDL_VIDEO_DRIVER=mugl`, `MALLOC_TRIM_THRESHOLD_=65536`, `MALLOC_MMAP_THRESHOLD_=65536`, symlinks `/lib/ld-linux-armhf.so.3` e `/lib/arm-linux-gnueabihf` → `/tmp/ducktales-armhf-libs`).
- **Bibliotecas `armhf` isoladas em `Data/ports/ducktales/host-libs/`:**
  - `libSDL2-2.0.so.0` (7.156.700 bytes, `SDL2 2.26.5` `muGL` copiada de `System/mugl/sdl32/`).
  - `libasound.so.2` (722.688 bytes, `ALSA time32` copiada de `System/mugl/ports/gow/lib/`).
- **Configuração:** `Data/ports/ducktales/NEXTOSSETTINGS.txt` (`quality=low`, `video.aspect=auto`).
- **Capa:** `Imgs/PORTS/DuckTales - Remastered.png` (`848x1229` PNG, Steam AppID `237630`).

---

## Tentativas Realizadas e Resultados Observados
1. **Tentativa 1 (`armhf-session`):** falhou com `GoW muGL: disponibilizar caminho ARM32 ausente: Invalid argument` (`status=78`), pois `unshare(CLONE_NEWNS)` + `mount` retorna `EINVAL` no kernel `4.9.191` do TSP.
2. **Tentativa 2 (symlink `/lib/ld-linux-armhf.so.3`):** `nxextract-ui` abriu em `1280x720` via `muGL`, mas `prepare-ducktales.sh` falhou com `python3.13.exe: libpthread.so.0: wrong ELF class: ELFCLASS64` (`status=77`), pois `helper-python.sh` limpa `LD_LIBRARY_PATH`.
3. **Tentativa 3 (symlink `/lib/arm-linux-gnueabihf`):** `python3.13.exe` extraiu os 595 MB, mas `prepare-low-textures.py` falhou ao chamar `runtime/ducktales` com `libSDL2-2.0.so.0: wrong ELF class: ELFCLASS64`.
4. **Tentativa 4 (`/tmp/ducktales-armhf-libs` → `/lib/arm-linux-gnueabihf`):** preparo `NXExtract` (`690.861.597 bytes`, 920.2 s) concluiu com sucesso! Jogo fechou com `status=31`: `[gfx] SDL video: offscreen not available`, pois a `libSDL2-2.0.so.0` do `muGL` registra o driver offscreen como `mugl`.
5. **Tentativa 5 (`SDL_VIDEODRIVER=mugl`):** `PowerVR Rogue GE8300` (`OpenGL ES 2.0 mugl`, `1280x720`) abriu, controle `Xbox 360 Controller` foi admitido e Frame 1 foi apresentado (`mugl: presenting SDL offscreen pbuffer 1280x720 on host window`). Após `18.2 s`, caiu com `SIGSEGV` (`status=139`, `address=(nil)`) em `libDuckTales.so + 0x45aedc` (`wfSfxManager::GetGroup`), pois `m_pEventProject` do **FMOD** permaneceu `NULL` (`LoadEventFile` retornou `0` eventos; `opensles_shim` não chegou a ser chamado).
6. **Tentativa 6 (`quality=low` + `MALLOC_*`):** `[texture-low] uploads=2` funcionou, mas repetiu exatamente o mesmo `SIGSEGV` em `libDuckTales.so + 0x45aedc`.

---

## O que pesquisar caso o port seja tentado novamente
1. Investigar por que `FMOD::EventSystem::init` / `FMOD::EventSystem::load` (`libfmodex.so` / `libfmodevent.so`) falha silenciosamente sem chamar `opensles_shim` (`engine_CreateAudioPlayer`) dentro do loader `ducktales` no ambiente `armhf` / kernel `4.9.191`.
2. Verificar se o `wfSfxManager` falha por `pthread_attr_setschedparam` / `setrlimit` ou se há atualização futura do `ducktales` NextOS V7 ou versão nativa `aarch64` / `box64` (PC).
