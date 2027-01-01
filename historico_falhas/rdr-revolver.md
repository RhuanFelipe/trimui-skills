# Histórico de Falha — Red Dead Revolver (`rdr-revolver`)

## 2026-12-25 — Nova tentativa (`/trimui-portar` → `/trimui-analisar` → `/trimui-implementar` → `/trimui-testar` → `/trimui-desfazer`)
- **Testado no aparelho nesta tentativa?** **Não** (reversão executada diretamente antes de aplicar alterações no aparelho; questionário completo omitido conforme regra de exceção do `/trimui-desfazer`).
- **Resultado da auditoria (`/trimui-analisar`):** **35% — REPROVADO** (`GLIBC_2.38`, `libdrm.so.2`, `libgbm.so.1`, script R36S e bloqueio `DRM/KMS + GBM` -> `display: no connected output`).
- **Verificação do código-fonte (`/trimui-implementar`):**
  - Verificado `TGP482/RDR-XBERecomp` e seus forks públicos no GitHub: o repositório upstream é exclusivo para **Windows** (Win32 + DX11/DX12/Vulkan).
  - O fork Linux/GLES (`RDR` para R36S) foi feito de forma privada por **Fabricio Bastos - TuxBHz** e não está público no GitHub, inviabilizando a recompilação direta via Docker para `GLIBC <= 2.28` + `fbdev`/EGL sem reescrever o backend gráfico/janela do zero.
- **Validação preventiva (`/trimui-testar`):** `bash --posix -n` passou no script original, mas confirmado o bloqueio de hardware/runtime.
- **Reversão (`/trimui-desfazer`):** Arquivos preservados em `C:\Rhuan\ports\portar\Red Dead Revolver`, `PORT_STATE.json` atualizado para `DESFEITO` e todo rastro removido de `E:\`.

---

- **Projeto:** `Red Dead Revolver` (`port_id`: `rdr-revolver`)
- **Data da reversão (`/desfazer`):** `2026-12-18T11:42:00-03:00`
- **Pasta no PC:** `C:\Rhuan\ports\portar\Red Dead Revolver`
- **Engine / Runtime:** Recompilação estática Xbox (`RDR-XBERecomp` / `XboxXBE-Recomp`, binário `RDR` `aarch64` compilado para R36S / dArkOS Debian 13 com `GLIBC_2.38` + `GLIBCXX_3.4.32` e SDL3 + `libdrm` + `libgbm`)
- **Testado no aparelho?** **Sim** (Trimui Smart Pro, `CFW_NAME=TrimUI`, `CFW_VERSION=1.0.4`, Kernel `4.9.191`)

## Respostas do Questionário (`/desfazer`)
1. **Não abriu / Tela preta ao iniciar:** `Sim` *(exibia o launcher e fechava em seguida)*
2. **Fechou sozinho (crash):** `Sim` *(saída com código `1`)*
3. **Travou / Congelou:** `Não`
4. **Engasgou (stuttering):** `Não`
5. **Queda de FPS / Lentidão:** `Não`
6. **Problema de áudio:** `Não`
7. **Problema nos controles:** `Não`
8. **Problema visual / gráfico:** `Não`
9. **Observação geral / Outro motivo:** `Não`

## Tudo que foi Modificado / Baixado / Testado
1. **Bibliotecas baixadas do Debian 13 (`arm64`) em `libs/` (removidas na reversão):**
   - `libc6_2.41-12+deb13u6_arm64.deb` (`ld-linux-aarch64.so.1`, `libc.so.6` `min_kernel=3.7.0`, `libm.so.6`, `libpthread.so.0`, `libdl.so.2`, `librt.so.1`, `libresolv.so.2`, `libutil.so.1`, `libanl.so.1`, `libnss_*.so.2`, etc.)
   - `libgcc-s1_14.2.0-19_arm64.deb` (`libgcc_s.so.1`)
   - `libstdc++6_14.2.0-19_arm64.deb` (`libstdc++.so.6`, `GLIBCXX_3.4.32`)
   - `libgbm1_25.0.7-2+deb13u1_arm64.deb` (`libgbm.so.1`)
   - `libexpat1_2.9.0-1~deb13u1_arm64.deb` (`libexpat.so.1`)
   - `libdrm.so.2` copiada de `D:\System\lib\libdrm.so.2` (`GLIBC_2.17`).
2. **Alterações no launcher `Red Dead Revolver.sh` (restaurado do backup):**
   - Reescrito em POSIX `sh` (`LF`, sem BOM) com `sdl2imgshow`, CPU/devfreq `performance`, `zram0` `512M` `lz4`, `tsp_cleanup()` e execução via `ld-linux-aarch64.so.1 --library-path ...`.
   - Testadas as variáveis `SDL_VIDEO_EGL_DRIVER="libEGL.so"`, `SDL_VIDEO_GL_DRIVER="libGLESv2.so"`, `SDL_OPENGL_ES_DRIVER=1` e symlink `/tmp/rdr_egl/libMali.so -> /usr/lib/libEGL.so`.

## Evolução dos Logs e Causa Raiz Confirmada
1. **Tentativa 1:** `error while loading shared libraries: libdrm.so.2: cannot open shared object file` (`exit 127`).
2. **Tentativa 2/3:** `error: gles: cannot load libEGL (libMali.so: cannot open shared object file)` (causado por `Emus/PORTS/launch.sh` injetando `/mnt/SDCARD/System/lib` e pelo backend `mali` do SDL3 embutido no `RDR` pedir `libMali.so`).
3. **Tentativa 4:** `error: gles: cannot load libEGL (/lib/libpthread.so.0: undefined symbol: __pthread_cond_destroy, version GLIBC_PRIVATE)` (resolvido ao extrair todas as libs companheiras do `libc6 2.41`).
4. **Tentativa 5:** `error: gles: gbm_create_device missing` (resolvido ao adicionar `libgbm.so.1` + `libexpat.so.1`).
5. **Tentativa 6 (Bloqueio definitivo de hardware/kernel):**
   ```text
   [    0.407] Game: default.xbe in /mnt/SDCARD/Data/ports/rdr-revolver/assets/Red Dead Revolver (USA).iso, sha1 6e4f5a20b34afd30eddf34ae258c584f6d49f181
   [    0.960] error: display: no connected output
   [    0.960] error: d3d: renderer init failed
   [    0.960] Exit (1)
   ```
   - **Causa raiz:** O binário `RDR` foi compilado exclusivamente para saída de vídeo **DRM/KMS + GBM** (R36S / RK3326). O Trimui Smart Pro (Allwinner A133P / PowerVR GE8300 / Kernel `4.9.191`) **não expõe conectores DRM/KMS** (usa `fbdev` + PowerVR `libEGL.so`).

## O que NÃO repetir e o que tentar no futuro (`/sugestao`)
- **Não repetir:** tentar rodar esse mesmo binário `RDR` do R36S com libs externas — mesmo resolvendo `GLIBC_2.38`, `GLIBCXX_3.4.32`, `libdrm`, `libEGL` e `libgbm`, ele falha em `display: no connected output`.
- **Alternativa única:** recompilar `TGP482/RDR-XBERecomp` a partir do código-fonte usando janela EGL/SDL sobre `fbdev` (e mirando `GLIBC <= 2.28`), lembrando ainda que no R36S ele já roda a apenas `10–14 FPS`.
