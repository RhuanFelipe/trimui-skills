# Passo 13 — `/trimui-otimizar-port` (Otimização Fina de Desempenho, FPS, Memória e Gráficos)

> Use `/trimui-otimizar-port` quando um port **já está rodando** no Trimui Smart Pro (em fase de teste ou em `/trimui-laboratorio`), mas precisa de **mais FPS**, **menos engasgos (stuttering)**, **menor uso de RAM**, **carregamento mais rápido** ou **ajuste fino de vídeo/áudio/engine**, sem refazer o `/trimui-implementar` do zero.

## Diferença entre `/trimui-implementar` e `/trimui-otimizar-port`

- **`/trimui-implementar`:** aplica a base padrão do Trimui logo após `/trimui-analisar` (wrapper POSIX, splash `sdl2imgshow`, PowerVR/GL4ES, clocks iniciais, ZRAM, controles e 720p).
- **`/trimui-otimizar-port`:** faz **ajuste fino orientado a gargalo** em um port já funcional, preservando wrapper, controles e splash intactos.

---

## Dois Modos de Operação

### Modo A — Port Já em Andamento (com histórico nosso em `D:\` / `E:\` / `C:\`)

Quando o port já foi criado pelo nosso fluxo (`/trimui-portar`, `/trimui-implementar`, `/trimui-laboratorio`, etc.):

- Ler `PORT_STATE.json`, `CHANGELOG.md`, `ERROR_DATABASE.md`, `LABORATORIO_PERCURSO.md` e logs (`tsp-launch.log`, `log.txt`) para aproveitar todo o histórico existente e aplicar a otimização fina sem refazer o `/trimui-implementar` do zero.

### Modo B — Port Externo / Pego do Zero (sem histórico nosso, via Pasta Única de Entrada)

Quando o usuário pegar um port pronto de fora (que já roda ou veio de outra fonte, sem histórico nosso) e colocar na **pasta única oficial** `C:\Rhuan\ports\otimizar-port`:

1. **Ler de `C:\Rhuan\ports\otimizar-port`:** listar o port disponível lá e fazer **toda a triagem de aprendizado** aplicando `TrimuiSmartPro.md`, `historico_falhas/` e os padrões de `02b-implementar.md` (ELF/GLIBC, PowerVR vs GL4ES, `LD_LIBRARY_PATH`, `sdl2imgshow`, POSIX `sh` em `LF` sem BOM, `tsp_cleanup()`, CPU/devfreq, ZRAM, `1280x720`, controles `gamecontrollerdb.txt`/`.gptk` e capa `848x1229`).
2. **Otimizar para as métricas do Trimui Smart Pro** (60 FPS preferencial / 30 FPS fallback).
3. **Organizar na pasta oficial do port no disco `D:\` ou `E:\` e manter em `C:\Rhuan\ports\otimizar-port\`:**
   - Criar `C:\Rhuan\ports\otimizar-port\` automaticamente caso não exista (fora de `portar/`). Tanto no **Modo A** (movendo de `portar/` ou da pasta anterior) quanto no **Modo B**, a pasta de trabalho do port otimizado no `C:\` fica em `C:\Rhuan\ports\otimizar-port\<id_port>\`.
   - Detectar automaticamente o cartão SD conectado (`D:\` ou `E:\`);
   - Preservar backup dos arquivos originais em `BACKUP/` dentro de `C:\Rhuan\ports\otimizar-port\<id_port>\`;
   - Instalar/organizar em `<SD>:\Roms\PORTS\<Nome>.sh`, `<SD>:\Data\ports\<id>\` e `<SD>:\Imgs\PORTS\<Nome>.png`, inicializando `PORT_STATE.json`, `CHANGELOG.md` e `ERROR_DATABASE.md`.

---

## Fluxo Obrigatório ao Acionar `/trimui-otimizar-port`

### 1. Identificar o Modo (A ou B), o Port e o Gargalo

1. **Varredura e listagem obrigatórias antes de qualquer ação:** sempre que `/trimui-otimizar-port` for acionado, inspecionar **as duas origens** e listar todos os jogos encontrados para o usuário escolher:
   - **Pasta única no PC:** `C:\Rhuan\ports\otimizar-port\` (arquivos compactados ou pastas de ports externos — Modo B).
   - **Cartão SD do Trimui (`D:\` ou `E:\`):** listar as pastas/scripts de jogos encontrados dentro do Trimui (`<SD>:\Roms\PORTS\` e `<SD>:\Data\ports\`, além de `../LAB_PORTS.json` quando aplicável — Modo A). Se nenhum cartão SD estiver conectado no momento, informar explicitamente na listagem.
2. **Escolha obrigatória do usuário:** apresentar a lista completa separando a origem (**`otimizar-port` no PC** vs. **cartão SD do Trimui**) e usar **`ask_question`** para o usuário escolher qual jogo deseja otimizar. Nunca escolher ou iniciar a otimização automaticamente sem a escolha do usuário.
3. No **Modo A**, ler `PORT_STATE.json`, `CHANGELOG.md`, `ERROR_DATABASE.md`, logs recentes e configs do jogo. No **Modo B**, fazer a triagem completa dos arquivos em `C:\Rhuan\ports\otimizar-port` contra `TrimuiSmartPro.md` e `historico_falhas/`.
4. Usar **`ask_question`** para confirmar qual é o foco principal da otimização (se o usuário ainda não informou):
   - **FPS baixo / quedas de frame (CPU/GPU)**
   - **Engasgos / Stuttering (I/O, shader, ZRAM/memória)**
   - **Consumo alto de RAM / risco de OOM**
   - **Otimização geral (varredura completa de performance + métricas Trimui)**

### 2. Diagnosticar Oportunidades de Otimização e Viabilidade de 60 FPS vs. 30 FPS (Sem Inventar)

Inspecionar os arquivos reais do port e cruzar com `TrimuiSmartPro.md` (Allwinner A133P, PowerVR GE8300, 1 GiB RAM + ZRAM):

- **Regra de FPS alvo (preferência 60 FPS, fallback 30 FPS):**
  - Analisar se o port suporta rodar em **60 FPS** estáveis no Trimui Smart Pro (avaliando engine, carga de CPU/GPU, fillrate `1280x720`, shaders, `box64` se houver, e uso de RAM).
  - Calcular e informar a **porcentagem estimada (%)** de chance de o jogo sustentar:
    - **60 FPS:** `XX%` (com os motivos/gargalos que ajudam ou limitam)
    - **30 FPS:** `YY%` (estabilidade esperada travado em 30 FPS)
  - Se o port **não tiver condição** de sustentar 60 FPS estáveis, recomendar baixar a configuração para **30 FPS** (ex.: trava de FPS / `swap_interval` / VSync em 30 FPS ou redução de carga) para evitar quedas bruscas e engasgos.
- **CPU / GPU / Devfreq:** verificar se `scaling_governor=performance`, `scaling_max_freq` (`2000 MHz` / `1800 MHz`), `/sys/class/devfreq/*/governor=performance` e `tsp_cleanup()` estão aplicados corretamente.
- **Memória / ZRAM:** avaliar tamanho de `zram0` (`512M` vs `768M` em `lz4`/`zstd`), flags de floor de memória da engine (ex.: `T2_MEMORY_FLOOR_MIB`) e cache de texturas/assets.
- **Gráficos / Shaders / GL4ES / PowerVR:**
  - Verificar configurações gráficas do jogo (sombras, bloom, partículas, VSync, pós-processamento, escala de renderização).
  - Em `gl4es`: avaliar `LIBGL_FB`, `LIBGL_FB_TEX_SCALE`, `LIBGL_MIPMAP`, `LIBGL_FASTEX` e conversões `GL_RGB` → `GL_RGBA`.
  - Em shaders customizados: identificar passes redundantes ou precisão excessiva (`highp` → `mediump` em fragment shaders quando seguro).
- **Engine / Runtime (`box64`, SDL2, Godot, Unity, GameMaker, etc.):**
  - `box64`: ajuste fino de Dynarec (`BIGBLOCK`, `STRONGMEM=0`, `FASTNAN`, `FASTROUND`, `SAFEFLAGS=0`, `WAIT=0` quando compatível).
  - Áudio/Threads: tamanho de buffer SDL/OpenAL para evitar estalos sob carga de CPU e afinidade de threads quando aplicável.

**Resumo e Checklist de Decisão de FPS (obrigatório antes de aplicar):**
Entregar ao usuário um **resumo técnico** + **checklist** com a porcentagem estimada para cada opção e perguntar (via `ask_question`) em qual FPS o jogo deve ficar configurado:

- `[ ]` **60 FPS** (`XX%` de chance de rodar estável)
- `[ ]` **30 FPS** (`YY%` de chance de rodar estável — recomendado quando 60 FPS não for sustentável)

Aguardar a escolha do usuário antes de gravar as configurações de FPS/trade-offs visuais.

### 3. Backup Pontual e Aplicação Cirúrgica

1. Salvar backup dos arquivos que serão modificados em `BACKUP/pre_otimizacao_<YYYYMMDD_HHMMSS>/` (nunca apagar `BACKUP/` ou `_backup_original/`).
2. Aplicar as otimizações no port (`D:\` ou `E:\`) e sincronizar com a pasta de trabalho no `C:\` (se existir / se estiver em laboratório).
3. **Preservar sempre:**
   - Tela de carregamento `sdl2imgshow` com `-f "$SDROOT/System/resources/DejaVuSans.ttf" -s 36 -c "0,0,0"`.
   - Scripts em `LF` sem BOM (compatível com POSIX `sh`).
   - Isolamento de `LD_LIBRARY_PATH` (`/usr/trimui/lib:/usr/lib` na frente quando PowerVR nativo).
   - Mapeamentos de controle funcionais.

### 4. Registrar Logs de Estudo e Orientar Envio para `/trimui-laboratorio`

1. Atualizar `CHANGELOG.md` detalhando cada parâmetro/arquivo otimizado (valor anterior → valor novo e motivo).
2. Atualizar `PORT_STATE.json` (`ultimo_comando: "/trimui-otimizar-port"`, `data_ultima_operacao`, `"origem_otimizacao": true`, FPS alvo escolhido `60` ou `30`, e resumo das otimizações; manter o vínculo de laboratório se estiver em `EM_LABORATORIO`).
3. Gravar/atualizar o registro de estudo em `../historico_otimizacoes/<port_id>.md` (criando a pasta `../historico_otimizacoes/` se não existir) com: jogo, modo (`A` ou `B`), FPS alvo (`60` ou `30`) e estimativas em `%`, métricas/flags aplicadas e status inicial `EM_TESTE_AGUARDANDO_LABORATORIO`.
4. Se já estiver em `../LAB_PORTS.json`, atualizar `last_updated` e acrescentar a entrada em `LABORATORIO_PERCURSO.md`.
5. Entregar relatório **Antes vs. Depois** e orientar o usuário a enviar o jogo para **`/trimui-laboratorio`** para testar no Trimui Smart Pro e aprovar ou reprovar (o desfecho final — acerto no `/trimui-finalizar` ou erro no `/trimui-desfazer` — será gravado como estudo em `../historico_otimizacoes/<port_id>.md`).

## Regras Críticas

- Nunca aplicar otimizações destrutivas ou que removam assets sem backup prévio.
- Nunca quebrar a tela de carregamento `sdl2imgshow`, o `tsp_cleanup()` ou o isolamento de bibliotecas.
- Nunca simular resultados de FPS no PC como se fossem do aparelho.
