# Histórico de Falha — Greak: Memories of Azur (`greak_memories_of_azur_v1.2.10_full_apkvision`)

- **Data:** 2026-12-18
- **Projeto:** `Greak Memories Of Azur` (`port_id`: `greak_memories_of_azur_v1.2.10_full_apkvision`)
- **Origem:** `C:\Rhuan\ports\port\Greak Memories Of Azur`
- **Etapa interrompida:** `/analisar` → `/desfazer`
- **Engine / Runtime:** Port R36S/BENDER **Adaptado de Android** (`Unity 2022.3.62f2` IL2CPP + `base.apk` 652 MB, `unity_probe.aarch64` `GLIBC_2.17` + `audio_bridge/libOpenSLES.so` + `unity_payload/lib/arm64-v8a/libunity.so`, `libil2cpp.so`, `libstub.so`, `libmain.so`).
- **Status final:** `DESFEITO` (`/trimui-desfazer`)

---

## Questionário de Diagnóstico
- **Não testado no aparelho:** `/desfazer` executado diretamente após `/analisar` (sem `/implementar`, sem `/corrigir` e sem teste físico no Trimui Smart Pro).

---

## Motivos Técnicos Identificados no `/analisar` (55% — `APROVADO COM RESSALVAS`)
1. **Risco severo de memória (OOM / `Killed 137`):**
   - `REQUIRED_RUNTIME.txt` (FIX175) indica uso de `zram0` de **1536 MiB** no R36S para ports Unity pesados (`libil2cpp.so` 46.3 MB + `libunity.so` 18.1 MB + `base.apk` 652 MB).
   - O Trimui Smart Pro possui apenas **~997 MiB de RAM física** e o kernel Stock OS **não possui `zram0`** (`ZRAM_CREATED=0`, conforme `historico_falhas/30xx.md`).
2. **Script em `#!/bin/bash` e ambiente R36S:**
   - `Greak Memories Of Azur.sh` usa `#!/bin/bash` (Stock OS do TSP usa BusyBox `sh`), não limpa variáveis do `Emus/PORTS/launch.sh` (`System/lib` com GL4ES) e usa configuração `640x480` do BENDER em vez de `1280x720`.
3. **Risco gráfico PowerVR GE8300:**
   - Carregamento dinâmico de `libEGL.so` / `libmediandk.so` / bibliotecas Android Bionic em GPU PowerVR GE8300 (histórico de incompatibilidades semelhantes em `wonderboy.md`).

---

## O que foi criado/removido durante `/portar` → `/desfazer`
- **Criado no `/portar` e removido no `/desfazer` (em `E:\`):**
  - `E:\Roms\PORTS\Greak Memories Of Azur.sh` — **removido**
  - `E:\Data\ports\greak_memories_of_azur_v1.2.10_full_apkvision\` — **removido**
  - `E:\Imgs\PORTS\Greak Memories Of Azur.png` (capa `848x1229` Steam App `1311070`) — **removido**
- **Preservado intacto no `C:\`:**
  - Todos os arquivos originais em `C:\Rhuan\ports\port\Greak Memories Of Azur\` permaneceram intactos.

## O que pesquisar caso o port seja tentado novamente
1. Verificar se firmware atualizado do TSP (CrossMix/Knulli/NextUI) habilita `zram0` (`lz4`) para suportar Unity `2022.3.62f2` IL2CPP de 652 MB.
2. Caso tente no Stock OS, converter `Greak Memories Of Azur.sh` para POSIX `sh` com limpeza de `LD_LIBRARY_PATH`/`LIBGL_*`, modo `Performance` (render scale 75% / ~30 FPS) e resolução `1280x720`.
