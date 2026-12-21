# Histórico de Falhas / Pausa — Dust: An Elysian Tail (`dustelysiantail`)

- **Jogo:** Dust: An Elysian Tail (`dustelysiantail`)
- **Engine / Runtime:** FNA (`DustAET.exe` .NET/Mono) + `mono-6.12.0.122-aarch64.squashfs` + `MMLoader.exe` + `MonoMod` + `FNARepacker.exe` (`ASTC_QUALITY=30.0`, `libastcUtil.so`)
- **Data da pausa:** `2026-12-19T13:16:00-03:00`
- **Caminho salvo no PC:** `C:\Rhuan\ports\pausar-port\dustelysiantail`
- **Snapshot completo do SD (`E:\`):** `C:\Rhuan\ports\pausar-port\dustelysiantail\sd_snapshot` (939/939 arquivos + `mapTexture_7.xnb` copiado à parte — originais intactos preservados em `dustelysiantail/`)
- **Status:** `PAUSADO` (`/trimui-pausar-port`)

---

## Respostas do Questionário Diagnóstico
1. **Não abriu / Tela preta logo ao iniciar?** Sim *(não chegou a abrir a tela do jogo porque o `FNARepacker.exe` ainda estava na otimização inicial de texturas ASTC, em `11%`)*
2. **Fechou sozinho (crash) durante a execução?** Não
3. **Travou / Congelou?** Não
4. **Engasgou (stuttering) em certos momentos?** Não
5. **Queda de FPS / Lentidão constante?** Não
6. **Problema de áudio?** Não
7. **Problema nos controles?** Não
8. **Problema visual / gráfico?** Não
9. **Observação geral / Outro motivo?** Não

---

## Modificações, Bibliotecas e Arquivos Adicionados
- **Origem das bibliotecas `aarch64`:** pacote oficial PortMaster `PortsMaster/PortMaster-New` release `2025-07-24_0745/dustaet.zip` (MD5 `996f987a341ee365fd913d2ad1c51b76`, `trimui-smart-pro:ALL`).
- **`libs/` (`ELF64 aarch64`):** `libFNA3D.so.0` (`GLIBC_2.17`), `libFAudio.so.0` (`GLIBC_2.17`), `hacksdl.so` (`GLIBC_2.17`), `libastcUtil.so` (`GLIBC_2.27`), `libtheorafile.so` (`GLIBC_2.17`/`2.29` — apenas `pow`/`log`/`exp`).
- **`dlls/`:** `DotNetZip.dll`, `FNA.dll`, `FNA.dll.config`, `FNA.dll.so` (AOT `aarch64`), `OpenAL-CS.dll`, `OpenAL-CS.dll.config`, `SDL2-CS.dll`, `SDL2-CS.dll.config`, `SDL2-CS.dll.so` (AOT `aarch64`).
- **Ferramentas e patches:** `monomod/`, `patches/` (`DustAET.patches.mm.dll`, `.pdb`), `tools/` (`FNARepacker.exe`, `hacksdl.conf`, `asoundrc`, `patchscript`), `MMLoader.exe`, `licenses/`.
- **`Roms/PORTS/Dust - An Elysian Tail.sh`:** reescrito em POSIX `sh` (`LF`, sem BOM) com `sdl2imgshow`, limpeza GL4ES, `LD_LIBRARY_PATH` limpo, `SDL_VIDEO_GL_DRIVER=libGLESv2.so`, `SDL_OPENGL_ES_DRIVER=1`, `FNA3D_FORCE_MODES=1280x720`, `FNA3D_FORCE_DRIVER=OpenGL`, `FNA3D_OPENGL_FORCE_ES3=1`, `mono-6.12.0.122-aarch64.squashfs`, `gptokeyb` + `sleep 0.6`, `scaling_governor=performance` + `2000 MHz` + `devfreq` + `zram0` condicional, e **splash de progresso ao vivo** (`Otimizando texturas (1a vez): X% - aguarde`).
- **`Imgs/PORTS/Dust - An Elysian Tail.png`:** capa oficial Steam AppID `236090` (`848x1229` px PNG RGBA) com rodapé padrão.
- **Backups preservados:** `BACKUP/` dentro de `sd_snapshot/Data/ports/dustelysiantail/BACKUP/` e pasta original intacta em `C:\Rhuan\ports\pausar-port\dustelysiantail\dustelysiantail\`.

---

## Trechos Relevantes de Logs
### `logs/tsp-launch.log`
```text
=== Dust: An Elysian Tail | Trimui Smart Pro | Sat Dec 19 13:04:27 -03 2026 ===
gov_before=ondemand gov_after=performance max_before=1200000 max_after=2000000
MemTotal=997816kB swap_active=0 ZRAM_CREATED=0
CFW_NAME=TrimUI | CFW_VERSION=1.0.4 | DEVICE_ARCH=aarch64 | DISPLAY_WIDTH=1280 | DISPLAY_HEIGHT=720
Executando patch inicial (FNARepacker ASTC + MonoMod)...
```
### `logs/patchlog.txt`
```text
'backgrounds/mapTexture_19.xnb' [7%] -> w: 4096, h: 4096
...
'backgrounds/mapTexture_6.xnb' [11%] -> w: 4096, h: 3404
'backgrounds/mapTexture_7.xnb' [11%] -> w: 4096, h: 4092
```

---

## Diagnóstico, O que Falta e Próximos Passos na Retomada (`/trimui-retornar-port`)
- **Diagnóstico:** **não houve crash nem erro de biblioteca.** O Mono `aarch64`, CPU `2,0 GHz`, splash de progresso e `FNARepacker.exe` + `libastcUtil.so` funcionaram normalmente no Trimui Smart Pro. O jogo ainda não abriu apenas porque o patch inicial ASTC parou em **`[11%]`** (`mapTexture_7.xnb`).
- **Atenção na retomada:** `mapTexture_7.xnb` tinha 393.216 bytes com entrada duplicada/parcial na pausa — ao retomar, **restaurar `mapTexture_7.xnb` a partir da pasta original intacta** `dustelysiantail/gamedata/Content/gfx/backgrounds/mapTexture_7.xnb` antes de deixar o `FNARepacker.exe` continuar.
- **O que fazer ao retomar:**
  1. Deixar o `FNARepacker.exe` concluir de `11%` → `100%` (com o TSP no carregador — ou rodar `FNARepacker.exe` mais rápido no PC via Linux/WSL se quiser economizar tempo no portátil!).
  2. Confirmar criação de `MONOMODDED_DustAET.exe`, carregamento de `libtheorafile.so` (`GLIBC_2.29` — `pow`/`log`/`exp`) em cutscenes `.ogv`, uso de RAM e shaders PowerVR (`bloom`, `blur`, `refract`).
