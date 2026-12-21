# Histórico de Falha — Wild Guns Reloaded (`wildgunsreload`)

- **Projeto:** `Wild Guns Reloaded` (`port_id`: `wildgunsreload`)
- **Data da reversão (`/desfazer`):** `2026-12-18T10:30:00-03:00`
- **Pasta no PC:** `C:\Rhuan\ports\portar\Wild Guns Reloaded`
- **Engine / Runtime:** Port Portlandia/PortMaster **Adaptado de Android** (Unity `5.5.0f3` Mono + `ua_host` `ELF32 armhf` + `wildguns.apk`)
- **Testado no aparelho?** **Não** (reversão solicitada logo após `/portar` e `/analisar`, pulando o questionário completo conforme regra do `/desfazer`).

## Arquivos Modificados / Baixados
- **Arquivos originais modificados:** Nenhum.
- **Arquivos gerados:** Apenas capa `Wild Guns Reloaded.png` (`848x1229`) e arquivos de controle (`PORT_STATE.json`, `CHANGELOG.md`, `ERROR_DATABASE.md`).
- **Bibliotecas/shims baixados:** Nenhum.

## Motivo / Achados do `/analisar` (`47%`, `REPROVADO`)
1. `ua_host` é `ELF32` `ARM (armhf)` exigindo `GLIBC_2.35` (com `compat/armhf/libc.so.6` `2.36`), com alto risco de incompatibilidade com o Kernel `4.9.191` e falta de drivers PowerVR GE8300 `armhf` (32-bit) no Trimui Smart Pro.
2. Origem Android (`wildguns.apk` ~276 MB, `libmain.so`/`libmono.so`/`libunity.so`).
3. Scripts `.sh` em `#!/bin/bash` (não POSIX `sh`).

## O que tentar se retomar no futuro (`/sugestao`)
- Verificar se existe build Linux `aarch64` nativo (sem `ua_host` `armhf` e sem APK Android) ou versão PC/Switch compatível com `GLIBC <= 2.28`.
