# Histórico de Falhas / Pausa — Gravity Circuit (`gravitycircuit`)

- **Data da pausa:** `2026-12-18T09:50:00-03:00`
- **Projeto:** `Gravity Circuit` (`port_id`: `gravitycircuit`)
- **Engine / Runtime:** `LÖVE 11.5` (`bin/love` AArch64 + `libs/liblove-11.5.so` + `libs/libluajit-5.1.so.2` + GLES2 PowerVR, meta 60 FPS)
- **Caminho salvo no PC:** `C:\Rhuan\ports\port\Gravity Circuit`
- **Status:** `PAUSADO` (`/pausar-port`)

---

## Respostas do Questionário de Diagnóstico
1. **Não abriu / Tela preta ao iniciar?** Não
2. **Fechou sozinho (crash) durante a execução?** Não
3. **Travou / Congelou?** Não
4. **Engasgou (stuttering)?** Não
5. **Queda de FPS / Lentidão constante?** Não
6. **Problema de áudio?** Não
7. **Problema nos controles?** Não
8. **Problema visual / gráfico?** Não
9. **Observação geral / Outro motivo?** Não

---

## Tudo o que foi modificado / preservado no port
- **Wrapper (`Gravity Circuit.sh`):** adaptado para Trimui Smart Pro (POSIX `sh`, caminho `/mnt/SDCARD/Data/ports/gravitycircuit`, `GravityCircuit-TSP.log`, tuning de CPU/GPU/devfreq e `zram`, `BACKUP/Gravity Circuit.sh.orig` preservado).
- **Bibliotecas em `libs/`:** inclui `liblove-11.5.so`, `libluajit-5.1.so.2`, `libmodplug.so.1`, `libogg.so.0`, `libmpg123.so.0` (adicionada após erro inicial no `GravityCircuit-TSP.log.anterior`).
- **Dados do jogo (`gamedata/`):** `main.lua`, `conf.lua`, `content/`, `lua/`, `portverse_r36s/` (patch de atualização/idioma + `portverse-r36s-backup/`).

---

## Trechos Relevantes de Logs (`GravityCircuit-TSP.log`)
```text
Gravity Circuit | Trimui Smart Pro | Mon Dec 14 02:13:03 -03 2026
Sistema Linux 4.9.191 aarch64
bash: --conferir: unknown operand
./portverse-boot.sh: line 34: syntax error: unexpected "(" (expecting "then")
Portverse Boot interrompido ou indisponivel.
Firmware TrimUI | Modo GLES | Limite 60 FPS
current_mode 1280x720
MALI_CreateWindow:0x559b283140 done.
setterm: error while loading shared libraries: libncursesw.so.6: cannot open shared object file: No such file or directory
Killed
O LOVE terminou com codigo 137.
```

---

## Diagnóstico, O que Falta e Próximos Passos na Retomada (`/retornar-port`)
1. **Corrigir `portverse-boot.sh` e `localizer.sh`:** converter sintaxe `bash` para POSIX `sh` (ou corrigir chamada `bash "$localizer" --conferir` que falhou com `unknown operand`).
2. **Investigar `Killed (137)` após `MALI_CreateWindow`:** verificar consumo de RAM do `love` / LuaJIT no carregamento de `gamedata/content` (se exceder os ~997 MiB de RAM física sem `zram0`) e remover chamada a `setterm` (que falha por `libncursesw.so.6`).
3. **Executar `/retornar-port`** quando desejar retomar os testes no cartão SD.
