---
name: trimui-analisar
description: >-
  Use this skill when the user invokes /trimui-analisar or asks to audit or analyze a Trimui port
  ("analisar", "auditar port"). Performs a read-only audit of files, ELF dependencies, GLIBC
  versions, scripts, configs, and compatibility; reports whether missing items can be downloaded
  (official or closest alternative) or adapted via Docker, returns the real approval percentage
  (APROVADO, APROVADO COM RESSALVAS, or REPROVADO), and directs the user to /trimui-implementar
  or /trimui-desfazer / /trimui-pausar-port.
---

# Trimui — Analisar (`/trimui-analisar`)

> Os caminhos que começam com `../` partem da pasta desta skill. Antes de agir, leia a seção "Caminhos e configuração local" de `../regras/00-sistema-e-regras.md`.

Siga integralmente as regras de:
- `../regras/00-sistema-e-regras.md`
- `../regras/02-analisar.md`
- `../regras/TrimuiSmartPro.md`
- `../regras/16-gamemaker.md` — **só se houver `data.win`/`gmloadernext`** (YYC = REPROVADO; conferir versão, wrapper e extensões)

## Procedimento (Somente Leitura + Viabilidade de Download/Docker)

1. Auditar estrutura (`Roms/PORTS`, `Data/ports/<id>`, `Imgs/PORTS`), arquivos ausentes, duplicados ou desnecessários.
2. **Consultar `../historico_falhas/*.md` e `../PAUSED_PORTS.json`:** comparar engine/runtime, consumo de RAM/VRAM, shaders e falhas já registradas em ports anteriores (ex.: `30xx`) para ajustar o **Percentual de Acerto** e antecipar ajustes ou bloqueios conhecidos antes mesmo de testar.
3. Verificar executáveis, `DT_NEEDED`, `GLIBC_*` (máx. `2.28`) e arquitetura (`aarch64`/`armhf`) com `tsp_elfinfo.py` ou `readelf`.
4. **Verificar viabilidade de download e Docker (sem baixar nem subir Docker ainda):** para cada dependência/lib/runtime ausente ou incompatível, pesquisar e informar no resumo:
   - Se dá para **baixar** (fonte oficial primeiro; ou alternativa mais próxima).
   - Se dá para **adaptar/compilar via Docker** (avisando o usuário para ele decidir se deseja subir o Docker).
5. Conferir scripts (`LF`, sem BOM, POSIX `sh`), permissões, caminhos, `LD_LIBRARY_PATH` (conflito `Emus/PORTS/launch.sh`) e compatibilidade de vídeo/controles/desempenho.
6. Verificar explicitamente dois pontos de origem: se o port é **Pocket Native** e se é **adaptado de Android**. Caso seja um dos dois (ou ambos), alertar sobre a alta dificuldade de portar para o Trimui Smart Pro e **aplicar desconto severo no Percentual de Acerto** (reduzindo tipicamente para `40%–60%` ou menos já na análise inicial).
7. Entregar o relatório obrigatório nas 8 seções, mantendo todas as inconsistências detalhadas, incluindo o **Percentual de Acerto (`0%` a `100%`)** detalhado por bloco (estrutura `20%`, binários/libs `30%`, scripts/vídeo `25%`, configs/riscos `25%`), o que falta fazer/baixar/adaptar para chegar a `100%` e o status (`APROVADO`, `APROVADO COM RESSALVAS` ou `REPROVADO`).
8. **Fechamento obrigatório e visível:** terminar **sempre** a resposta com um bloco final curto destacando o **TOTAL (`XX%`) e o status (`APROVADO`, `APROVADO COM RESSALVAS` ou `REPROVADO`)** e a decisão clara de fluxo:
   - **Se houver solução (download e/ou Docker):** orientar a seguir para **`/trimui-implementar`**.
   - **Se não houver solução viável:** orientar a escolher **`/trimui-desfazer`** ou **`/trimui-pausar-port`**.

**Regra crítica:** Não modificar, criar, baixar ou excluir nenhum arquivo nem iniciar Docker durante `/trimui-analisar`. Toda instalação, download e compilação/adaptação via Docker acontece em `/trimui-implementar`.
