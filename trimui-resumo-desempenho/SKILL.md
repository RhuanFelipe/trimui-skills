---
name: trimui-resumo-desempenho
description: >-
  Use this skill when the user invokes /trimui-resumo-desempenho or asks for a read-only
  technical performance analysis and detailed report of a game/port on the Trimui Smart Pro
  (FPS, stuttering, RAM, temperature/thermal throttling, CPU/GPU, and stability) using real logs
  and device files without modifying or creating any code, apps, or tools.
---

# Trimui — Resumo de Desempenho (`/trimui-resumo-desempenho`)

> **Modo estritamente somente leitura:** NÃO desenvolva, crie, edite ou modifique nenhum aplicativo, script, ferramenta ou arquivo do port. Entregue apenas a análise técnica e o relatório detalhado.

> **Foco exclusivo em desempenho real:** O relatório deve abordar **apenas como o jogo rodou** (FPS, engasgos/frame pacing, RAM/ZRAM, temperatura/thermal throttling e uso de CPU/GPU). **NÃO incluir** análise de compatibilidade, estrutura de port, cutscenes, controles, scripts, dependências ELF/GLIBC ou bugs tratados em outras frentes (`/trimui-analisar`, `/trimui-corrigir`, `/trimui-testar`). Se alguma métrica de desempenho não estiver registrada nos logs, informar objetivamente a ausência do dado sem preencher com análise de compatibilidade.

> Os caminhos que começam com `../` partem da pasta desta skill. Antes de agir, consulte `../regras/TrimuiSmartPro.md` como referência técnica do hardware (Allwinner A133P, Cortex-A53, PowerVR GE8300, 1 GB RAM).

## Procedimento

1. **Localizar o jogo e os dados reais (sem modificar nada):**
   - Verificar se o cartão SD do Trimui (`D:\` ou `E:\`) está conectado (`<SD>:\Data\ports\`, `<SD>:\Roms\PORTS\`) e consultar também `../LAB_PORTS.json`, `../TESTING_PORTS.json` e `C:\Rhuan\ports\` (`otimizar-port`, `laboratorio`, `portar`) quando aplicável.
   - Se o usuário não tiver especificado qual jogo analisar, listar os jogos encontrados (priorizando os que possuem logs) e perguntar via `ask_question` qual jogo deseja analisar.
   - Coletar apenas os dados reais da **última execução** do jogo (evitando carregar históricos longos), registrando e destacando sempre a **data/hora da última execução** (`started_at` / `finished_at` ou timestamp do arquivo):
     - `logs/fps.log` (somente a última sessão: amostras por segundo, `avg`, `min`, `max`, quedas)
     - `logs/tsp-launch.log` (apenas o log atual da última execução, sem ler `.prev` extensos a menos que necessário: `started_at`, `finished_at`, `gov_changed`, `freq_changed`, `zram`, `MemTotal`, `exit_status`, clocks, drivers GL)
     - `log.txt` (apenas últimas linhas/sessão mais recente se for grande), `dmesg_exit.log`, `runs/latest/*`
     - `PORT_STATE.json`, `CHANGELOG.md` (última entrada), `ERROR_DATABASE.md`, configs do port (`hk.toml`, `GraphicsSettings.txt`, `playerprefs.json`, `settings.txt`, `gmloader.json`, etc.)

2. **Analisar os 6 pilares (sempre que houver dados disponíveis):**
   1. **FPS:** média, mínimo, máximo e quedas durante o jogo (separando menus, áreas leves e gameplay pesado quando identificável nas amostras).
   2. **Engasgos:** stuttering, microtravamentos e picos de frame time / quedas bruscas entre amostras consecutivas.
   3. **RAM:** consumo atual, picos de utilização (`VmRSS`, `MemAvailable`, `MemFree`) e estado de swap/`zram0`.
   4. **Temperatura:** aquecimento durante a execução e possíveis sinais de *thermal throttling* (ex.: queda progressiva de FPS ao longo do tempo ou registros térmicos em log).
   5. **CPU e GPU:** utilização, frequência (`scaling_governor`, `scaling_max_freq`, `devfreq`), backend gráfico (PowerVR GLES nativo vs GL4ES) e possíveis gargalos.
   6. **Estabilidade:** comportamentos anormais durante a execução (`exit_status`, OOM Killer `137`, `SIGSEGV`, `ALSA underrun`, falhas de shader/textura).

3. **Regra de integridade dos dados (obrigatória):**
   - Utilizar exclusivamente informações reais coletadas do aparelho, logs e arquivos disponíveis no ambiente.
   - **Nunca** inventar valores nem apresentar estimativas como medições reais.
   - Quando alguma métrica não estiver disponível nos logs (ex.: temperatura, `VmRSS` ou pico exato de RAM), **informar explicitamente essa limitação** no relatório.

## Formato Obrigatório do Relatório

Entregar um diagnóstico técnico, objetivo e profissional seguindo exatamente esta estrutura:

1. **Resumo geral do desempenho** (como o jogo rodou na última sessão)
2. **Desempenho e estabilidade dos FPS** (média, mínimo, máximo, quedas e engasgos)
3. **Picos de consumo de RAM e ZRAM**
4. **Comportamento térmico** (sinais de aquecimento / *thermal throttling*)
5. **Uso e gargalos de CPU e GPU** (clocks, governadores e carga observada)
6. **Recomendações para melhorar o desempenho** (sem aplicar ou modificar arquivos nesta etapa e sem tratar compatibilidade)
