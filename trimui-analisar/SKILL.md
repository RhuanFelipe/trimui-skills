---
name: trimui-analisar
description: >-
  Use this skill when the user invokes /analisar or asks to audit or analyze a Trimui port
  ("analisar", "auditar port"). Performs a read-only audit of files, ELF dependencies, GLIBC
  versions, scripts, configs, and compatibility, returning APROVADO, APROVADO COM RESSALVAS,
  or REPROVADO without modifying any file.
---

# Trimui — Analisar (`/analisar`)

> Os caminhos que começam com `../` partem da pasta desta skill. Antes de agir, leia a seção "Caminhos e configuração local" de `../regras/00-sistema-e-regras.md`.

Siga integralmente as regras de:
- `../regras/00-sistema-e-regras.md`
- `../regras/02-analisar.md`
- `../regras/TrimuiSmartPro.md`

## Procedimento (Somente Leitura)

1. Auditar estrutura (`Roms/PORTS`, `Data/ports/<id>`, `Imgs/PORTS`), arquivos ausentes, duplicados ou desnecessários.
2. Verificar executáveis, `DT_NEEDED`, `GLIBC_*` (máx. `2.28`) e arquitetura (`aarch64`/`armhf`) com `tsp_elfinfo.py` ou `readelf`.
3. Conferir scripts (`LF`, sem BOM, POSIX `sh`), permissões, caminhos, `LD_LIBRARY_PATH` (conflito `Emus/PORTS/launch.sh`) e compatibilidade de vídeo/controles/desempenho.
4. Verificar explicitamente dois pontos de origem: se o port é **Pocket Native** e se é **adaptado de Android**. Caso seja um dos dois (ou ambos), alertar sobre a alta dificuldade de portar para o Trimui Smart Pro e **aplicar desconto severo no Percentual de Acerto** (reduzindo tipicamente para `40%–60%` ou menos já na análise inicial).
5. Entregar o relatório obrigatório nas 8 seções, incluindo o **Percentual de Acerto (`0%` a `100%`)** detalhado por bloco (estrutura `20%`, binários/libs `30%`, scripts/vídeo `25%`, configs/riscos `25%`), o que falta fazer/baixar para chegar a `100%` e o status (`APROVADO`, `APROVADO COM RESSALVAS` ou `REPROVADO`).

**Regra crítica:** Não modificar, criar ou excluir nenhum arquivo durante `/analisar`.
