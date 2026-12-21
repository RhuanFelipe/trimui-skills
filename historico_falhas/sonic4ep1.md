# Histórico de Falha — Sonic 4 Episode I (`sonic4ep1`)

- **Data:** 2026-12-18
- **Projeto:** `Sonic 4 Episode I` (`port_id`: `sonic4ep1`)
- **Origem:** `C:\Rhuan\ports\port\SONIC 4 EP 1`
- **Etapa interrompida:** `/analisar` → `/desfazer`
- **Engine / Runtime:** Port R36S/PortMaster **Adaptado de Android** (Marmalade / Airplay `s3e`: `libs3e_android.so`, `libs3eAPKExpansion.so`, `libs3eDialog.so`, `libs3eFlurry.so` extraídas de `sonic-4-episode-i-v1-5-0.apk`, carregadas pelo binário ARM32 `sonic4ep1` com `libcp15emul.so` e `libsonic_bridge.so`).
- **Status final:** `DESFEITO` (`/trimui-desfazer`)

---

## Questionário de Diagnóstico
- **Não testado no aparelho:** `/desfazer` executado diretamente após `/analisar` (sem `/implementar`, sem `/corrigir` e sem teste físico no Trimui Smart Pro).

---

## Motivos Técnicos Identificados no `/analisar` (45% — `APROVADO COM RESSALVAS`)
1. **Arquitetura ELF32 (`armhf`) sem runtime 32-bit no Trimui Smart Pro (`aarch64`):**
   - `sonic4ep1` (`GLIBC_2.27`) e `exit_watch` (`GLIBC_2.4`) exigem `/lib/ld-linux-armhf.so.3`, `libSDL2-2.0.so.0`, `libEGL.so.1`, `libGLESv1_CM.so.1`, `libGLESv2.so.2`, `libmpg123.so.0`, `libz.so.1` em 32-bit (`armhf`).
   - A pasta `libs.armhf/` estava ausente no pacote original e o Trimui Smart Pro não possui driver PowerVR 32-bit nativo (exigiria runtime `armhf` + ponte gráfica 64-bit compatível com `GLESv1_CM` e `GLESv2`).
2. **Scripts dependentes de `bash`:**
   - `run.r36s.sh` e `tools/muos-audio.sh` usam `#!/usr/bin/env bash` e sintaxe não-POSIX (`[[ ... ]]`, `shopt`, arrays, `compgen`, `declare -F`, `> >(tee ...)`), incompatíveis com BusyBox `sh` do Stock OS.
3. **Origem Android (`s3e`/Bionic):**
   - Carregamento de `.so` Android NDK (`soft-float`/Bionic) via ponte customizada + ausência de tuning de CPU/RAM (`zram0`) e resolução `1280x720` para o TSP.

---

## O que foi criado/removido durante `/portar` → `/desfazer`
- **Criado no `/portar` e removido no `/desfazer` (em `E:\`):**
  - `E:\Roms\PORTS\Sonic 4 Episode I.sh` (wrapper POSIX `sh` criado no `/portar`) — **removido**
  - `E:\Data\ports\sonic4ep1\` (cópia de `sonic4ep1/` + `PORT_STATE.json`, `CHANGELOG.md`, `ERROR_DATABASE.md`) — **removido**
  - `E:\Imgs\PORTS\Sonic 4 Episode I.png` (capa `848x1229` gerada a partir da arte Steam App `202530`) — **removido**
- **Preservado intacto no `C:\`:**
  - Todos os arquivos originais em `C:\Rhuan\ports\port\SONIC 4 EP 1\` permaneceram intactos.

## O que pesquisar caso o port seja tentado novamente
1. Verificar se o `glbridge` (presenter 64-bit usado em ports 32-bit como `Shadowgun`) suporta `GLESv1_CM` + `GLESv2` além de `GLES2`.
2. Empacotar runtime `armhf` completo (`ld-linux-armhf.so.3` + `lib/arm-linux-gnueabihf` + `libSDL2` + `libmpg123` + `libz`) e reescrever `run.r36s.sh` em POSIX `sh`.
