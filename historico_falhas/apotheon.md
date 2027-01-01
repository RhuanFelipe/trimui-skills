# Histórico de Falhas / Reversão — Apotheon (`apotheon`)

- **Jogo:** Apotheon (`apotheon`)
- **Engine / Runtime:** FNA (`Apotheon.exe` .NET/Mono) + `mono-6.12.0.122-aarch64.squashfs` + `libFNA3D.so.0` + `libFAudio.so.0`
- **Origem:** Port manual R36S dArkOS (`C:\Rhuan\ports\portar\Apotheon-final-R36S-20261222`)
- **Data da reversão:** `2026-12-26T10:55:00-03:00`
- **Status:** `DESFEITO` (`/trimui-desfazer`)

---

## Respostas do Questionário Diagnóstico
1. **Não abriu / Tela preta logo ao iniciar?** Sim *(travava na tela de loading da campanha)*
2. **Fechou sozinho (crash) durante a execução?** Sim *(`Killed / exit_status=137` logo após a cutscene / durante `Loading village-act1`)*
3. **Travou / Congelou?** Sim *(tela de `LOADING` da campanha)*
4. **Engasgou (stuttering) em certos momentos?** Sim
5. **Queda de FPS / Lentidão constante?** Não
6. **Problema de áudio?** Não *(após substituição de `libFAudio.so.0`)*
7. **Problema nos controles?** Não
8. **Problema visual / gráfico?** Não *(após remoção de `fake640.so`)*
9. **Observação geral / Outro motivo?** Não

---

## Modificações, Bibliotecas e Soluções Tentadas (que não deram certo)

### 1. Compilação / Adaptação de Bibliotecas (`GLIBC <= 2.28` via Docker `debian:buster-slim`)
- Originais do R36S exigiam `GLIBC_2.29` / `GLIBC_2.34`. Foram recompiladas/substituídas em `GLIBC_2.17`:
  - `alsa_pace.so`, `astc_swizzle.so`, `libtheorafile.so` (compiladas via `aarch64-linux-gnu-gcc`).
  - `libvorbis.so.0` (`libvorbis0a:arm64` Debian Buster).
  - `libMonoPosixHelper.so` (`GLIBC_2.34`) removida de `libs/` para usar a nativa do `mono-6.12.0.122-aarch64.squashfs`.
  - `libFAudio.so.0` original (`282 KB`) falhou com `OpenAudioDevice failed: Operation not permitted` e loop de `ALSA underrun`; substituída pela `libFAudio.so.0` (`1,16 MB`, `GLIBC_2.17`) de `steelassault`, o que resolveu o áudio e permitiu iniciar a cutscene.

### 2. Variáveis, Flags e Ajustes no Wrapper (`Roms/PORTS/Apotheon.sh`)
- `SDL_VIDEO_GL_DRIVER="libGLESv2.so"`, `SDL_OPENGL_ES_DRIVER=1`, `FNA3D_FORCE_DRIVER=OpenGL`, `FNA3D_OPENGL_FORCE_ES3=1`, `FNA3D_FORCE_MODES=1280x720`.
- **Tentativa 1 (`ALSA_CONFIG_PATH="$GAMEDIR/asound-dmix.conf"` + `fake640.so`):** `fake640.so` (`1280x720` -> `640x360`) causou zoom/corte na tela no driver `mali` fbdev da PowerVR.
- **Tentativa 2 (remoção de `fake640.so` e `ALSA_CONFIG_PATH`, `soft-heap-limit=256m`):** tela ficou correta em `1280x720`, mas ainda travou/morreu com `Killed / exit_status=137` em `Loading village-act1`.
- **Tentativa 3 (troca de `libFAudio.so.0` + `soft-heap-limit=320m`):** áudio corrigido, rodou a cutscene (`Skipped opening_720p`), mas morreu com `Killed / exit_status=137` ao entrar em `village-act1`.
- **Tentativa 4 (`soft-heap-limit=200m`, `MALLOC_ARENA_MAX=1`, `MALLOC_TRIM_THRESHOLD_=32768`):** avançou muito mais no carregamento de texturas de `village-act1` (927 linhas no log), mas ainda encerrou com `Killed / exit_status=137`.
- **Tentativa 5 (`soft-heap-limit=160m`, `nursery-size=4m`, `MALLOC_TRIM_THRESHOLD_=16384`):** ainda travou na tela de loading da campanha.

---

## Trechos Relevantes de Logs (`tsp-launch.log`)
```text
=== Apotheon | Trimui Smart Pro | Sat Dec 26 00:14:42 -03 2026 ===
cpu_gov=conservative->performance max=1200000->2000000
MemTotal=997816kB swap_active=0 ZRAM_CREATED=0
OpenGL Renderer: PowerVR Rogue GE8300
OpenGL Driver: OpenGL ES 3.2 build 1.19@6345021
...
Loading village-act1
Uploading texture 37815, 2880x1080 with 777600 bytes
Uploading texture 37815, 2520x1080 with 680400 bytes
...
Killed
exit_status=137
```

---

## Diagnóstico Final e O que Pesquisar se Tentar Novamente
- **Causa raiz:** Limite físico de RAM do Trimui Smart Pro (`997816 kB` / ~974 MiB sem `zram0` no kernel `4.9.191`). Mesmo com texturas ASTC 4x4 do port R36S e `soft-heap-limit=160m–200m`, o carregamento da fase `village-act1` excede a memória física disponível e dispara o OOM Killer (`Killed 137`).
- **Para tentar novamente no futuro:** reduzir no PC a resolução das texturas maiores em `gamedata/Content/` (ex.: `2880x1080`, `2520x1080`, `2248x1452`, `1920x1080`) ou testar em um kernel/firmware que possua `zram0` ativo.
