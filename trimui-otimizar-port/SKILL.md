---
name: trimui-otimizar-port
description: >-
  Use this skill when the user invokes /trimui-otimizar-port or asks to optimize FPS, frame pacing,
  RAM/ZRAM usage, loading times, shaders, or engine/runtime flags on an existing Trimui port
  ("otimizar port", "otimizar-port", "melhorar fps", "tirar engasgo", "reduzir lag"). Performs
  targeted performance tuning on D:\ or E:\ without redoing /trimui-implementar, backs up modified files,
  logs Before/After changes in CHANGELOG.md and PORT_STATE.json, and asks for handheld re-testing.
---

# Trimui — Otimizar Port (`/trimui-otimizar-port`)

> Os caminhos que começam com `../` partem da pasta desta skill. Antes de agir, leia a seção "Caminhos e configuração local" de `../regras/00-sistema-e-regras.md`.

Siga integralmente as regras de:
- `../regras/00-sistema-e-regras.md`
- `../regras/13-otimizar-port.md`
- `../regras/TrimuiSmartPro.md`

## Procedimento

1. **Listar jogos das duas origens, identificar o modo (A ou B) e o gargalo:**
   - **Obrigatório ao acionar o comando:** verificar **tanto** `C:\Rhuan\ports\otimizar-port\` (Modo B — ports externos/compactados) **quanto** as pastas e scripts de jogos dentro do cartão SD do Trimui (`D:\` ou `E:\`: `<SD>:\Roms\PORTS\` e `<SD>:\Data\ports\`), além de `../LAB_PORTS.json` quando aplicável (Modo A).
   - Se nenhum cartão SD estiver conectado no momento, informar isso claramente.
   - **Sempre listar** todos os jogos encontrados (indicando a origem: `otimizar-port` no PC ou cartão SD do Trimui) e usar `ask_question` para o usuário **escolher** qual jogo quer otimizar (e o foco, se ainda não especificado). Nunca iniciar sem a escolha.
   - **Modo A (com histórico):** ler `PORT_STATE.json`, `CHANGELOG.md`, logs e configs do port escolhido.
   - **Modo B (port externo / do zero):** ler o port da pasta única oficial `C:\Rhuan\ports\otimizar-port`, fazer toda a triagem de aprendizado (`TrimuiSmartPro.md`, `historico_falhas/`, padrões de `02b-implementar.md`) e preparar a organização na estrutura oficial do port no disco `D:\` ou `E:\`.
2. **Diagnosticar viabilidade de 60 FPS vs. 30 FPS e propor otimizações:**
   - Auditar CPU/GPU/devfreq, ZRAM/memória, configurações gráficas/shaders, flags de GL4ES/PowerVR, `box64` Dynarec e buffers de áudio com base em `TrimuiSmartPro.md`.
   - Avaliar primeiro se o port suporta **60 FPS** estáveis; se não tiver condição, preparar fallback para **30 FPS**.
   - Entregar um **resumo técnico + checklist com a porcentagem estimada (%)** de chance de rodar em **60 FPS** e em **30 FPS**, e perguntar via `ask_question` em qual FPS o usuário deseja configurar o port antes de aplicar.
3. **Backup e aplicação cirúrgica:**
   - Criar backup em `BACKUP/pre_otimizacao_<timestamp>/` antes de editar.
   - Aplicar as otimizações preservando `sdl2imgshow`, `LF` sem BOM, `tsp_cleanup()`, controles e isolamento de libs; criar `C:\Rhuan\ports\otimizar-port\` se não existir e mover/sincronizar a pasta do port para `C:\Rhuan\ports\otimizar-port\<id_port>\`.
4. **Registrar logs de estudo e orientar envio para `/trimui-laboratorio`:**
   - Atualizar `CHANGELOG.md`, `PORT_STATE.json` (marcando `"origem_otimizacao": true`) e gravar o registro inicial em `../historico_otimizacoes/<port_id>.md` (além de `LABORATORIO_PERCURSO.md` / `../LAB_PORTS.json` se aplicável).
   - Apresentar tabela **Antes vs. Depois** e orientar enviar o jogo para **`/trimui-laboratorio`** (onde o resultado final — acerto no `/trimui-finalizar` ou falha no `/trimui-desfazer` — será salvo como estudo).
