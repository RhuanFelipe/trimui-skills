# Registro de Aprendizados Absorvidos (`/aprendizado`)

## 2026-12-15 — `aprender-mugl` (`C:\Rhuan\ports\aprendizado\aprender-mugl`)
- **Escopo aprovado:** aplicável **exclusivamente a jogos futuros com executável ELF 32-bit ARM (`armhf`)**.
- **Arquivos analisados:** `leia-me-mugl.txt`, `MUGL-Port-Kit-CrossMix/LEIA-ME.txt`, `mugl-port.sh`, `mugl/mugl/run.sh`, `mugl/mugl/server.sh`, `mugl/mugl/nxv7-mugl.sh`, `armhf/*`, `lib32/*`, `daemon/mugl-server`, `ports/*`.
- **Conhecimento integrado:**
  - Fluxo `muGL` (`System/mugl/run.sh` + `ld-linux-armhf.so.3` + `lib32/` + `daemon/mugl-server`).
  - Inspeção e criação de `mugl-launch.sh` com `mugl-port.sh` (`MUGL_PROFILE`, `MUGL_PORT_LIBS`).
  - Integração NextOS V7 ARM32 (`nxv7-mugl.sh`, `SDL_VIDEODRIVER=offscreen`, `armhf-session`), `unset SDL_GAMECONTROLLERCONFIG` quando `> 65536` bytes e referência `alsa-time32/libasound.so.2`.
- **Arquivos atualizados:** `regras/TrimuiSmartPro.md` (seção `6.3` e catálogo) e `regras/02b-implementar.md` (item `4`).
