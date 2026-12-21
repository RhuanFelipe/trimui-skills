# Histórico de Falha — Iron Meat (`ironmeat-pc`)

- **Data:** 2026-12-18
- **Projeto:** `Iron Meat` (`port_id`: `ironmeat-pc`)
- **Origem:** `C:\Rhuan\ports\port\IRONMEAT`
- **Etapa interrompida:** `/analisar` → `/desfazer`
- **Engine / Runtime:** Port Portlandia/R36S **Adaptado de Android** (`Unity 6000.0.49f1`, `game/ironmeat.apk` 874 MB, `ua_host` ELF32 `armhf` `GLIBC_2.30` + `compat/portlibs/ld-linux-armhf.so.3` / `libc.so.6` `GLIBC_2.41` + `console-preparer` `aarch64`).
- **Status final:** `DESFEITO` (`/trimui-desfazer`)

---

## Questionário de Diagnóstico
- **Não testado no aparelho:** `/desfazer` executado diretamente após `/analisar` (sem `/implementar`, sem `/corrigir` e sem teste físico no Trimui Smart Pro).

---

## Motivos Técnicos Identificados no `/analisar` (40% — `REPROVADO`)
1. **Executável principal `ua_host` é ELF32 (`armhf`) sem driver EGL/GLES 32-bit no TSP:**
   - `ua_host` (`GLIBC_2.30`) usa `compat/portlibs/ld-linux-armhf.so.3` e `libSDL2-2.0.so.0` 32-bit, mas o Trimui Smart Pro (`aarch64`) só possui drivers PowerVR GE8300 **64-bit** (`/usr/trimui/lib/libEGL.so`, `libGLESv2.so`) e o port não inclui ponte gráfica 32→64 bits (`glbridge`).
2. **Scripts em `#!/bin/bash`:**
   - `Iron Meat.sh`, `launch.sh`, `preflight.sh` e `compat/*.sh` usam sintaxe `bash` (`[[ ... ]]`, arrays, `local`, `declare -F`, `source`), incompatível com BusyBox `sh` do Stock OS.
3. **Origem Android Unity `6000.0.49f1` (`874 MB`):**
   - Alto consumo de RAM/VRAM em dispositivo de 997 MiB sem `zram0` no kernel, além de `IRONMEAT_ASPECT=4:3` por padrão.

---

## O que foi criado/removido durante `/portar` → `/desfazer`
- **Criado no `/portar` e removido no `/desfazer` (em `E:\`):**
  - `E:\Roms\PORTS\Iron Meat.sh` — **removido**
  - `E:\Data\ports\ironmeat-pc\` — **removido**
  - `E:\Imgs\PORTS\Iron Meat.png` (capa `848x1229` Steam App `1157740`) — **removido**
- **Preservado intacto no `C:\`:**
  - Todos os arquivos originais em `C:\Rhuan\ports\port\IRONMEAT\` permaneceram intactos.

## O que pesquisar caso o port seja tentado novamente
1. Verificar se existe versão `aarch64` do `ua_host` com payload Unity `arm64-v8a` (ou ponte `glbridge` 32→64 bits compatível com `ua_host`).
2. Converter os scripts para POSIX `sh` com limpeza de `Emus/PORTS/launch.sh` e `IRONMEAT_ASPECT=16:9`.
