# Regras de Adaptação de Ports — Trimui Smart Pro (CrossMix / Stock OS)

> **Escopo:** Estas regras aplicam-se sempre que for solicitado adaptar, organizar, corrigir ou empacotar um port para rodar no **Trimui Smart Pro** (`Roms/PORTS`, `Data/ports`, `Imgs/PORTS`).

---

## 1. Ambiente Alvo (Hardware e Sistema)

- **Arquitetura / Kernel:** `aarch64` (ARM64), Kernel `4.9.191`, glibc base `2.28`/`2.31`.
  - Qualquer `.so` compilada no PC (WSL/cross-compile) **deve** travar símbolos em `GLIBC_2.17` (`__asm__(".symver ...")`) e ser validada com `aarch64-linux-gnu-readelf -V` para não exigir `GLIBC_2.34+`.
- **GPU:** PowerVR GE8300 (Imagination Technologies), tela `1280x720` (16:9). Suporta OpenGL ES 2.0 / 3.2 nativos via `/usr/lib/libEGL.so` e `/usr/lib/libGLESv2.so` (não usa Mesa/GBM nem Mali real, embora o driver SDL2 do sistema se chame `mali` / `MALI_CreateWindow`).
- **Shell:** O sistema usa **BusyBox `sh`** (sem `bash` completo e sem `getconf`).
  - Todos os scripts `.sh` devem ser compatíveis com POSIX `sh`, salvos com quebra de linha **Unix (`LF`)** e **sem BOM**.

## 1.1. Perfil Técnico de Referência para Game Porting

Esta seção consolida o perfil do aparelho que deve orientar decisões de arquitetura, compilação, renderização e otimização. **Estas regras específicas do ambiente Trimui prevalecem sobre recomendações genéricas para Linux ARM.** Quando houver divergência entre esta ficha e o diagnóstico coletado no aparelho, usar o diagnóstico real e registrar a diferença neste arquivo.

### Hardware de destino

| Componente                       | Configuração de referência              |
| -------------------------------- | --------------------------------------- |
| Modelo                           | Trimui Smart Pro original (TG5040)      |
| SoC                              | Allwinner A133P                         |
| CPU                              | ARM Cortex-A53, Quad-Core               |
| Arquitetura do hardware          | ARMv8-A / AArch64                       |
| Frequência nominal máxima da CPU | Até 1,8 GHz                             |
| GPU                              | Imagination Technologies PowerVR GE8300 |
| Frequência nominal da GPU        | Até 660 MHz                             |
| RAM física                       | 1 GB                                    |
| Tela                             | IPS, 4,96 polegadas                     |
| Resolução nativa                 | 1280 × 720 pixels                       |
| Proporção                        | 16:9                                    |
| Atualização da tela              | Até 60 Hz                               |
| Armazenamento interno            | 8 GB eMMC                               |
| Armazenamento removível          | MicroSD                                 |
| Kernel de referência             | Linux 4.9.191                           |
| Shell                            | BusyBox `sh`                            |

### Sistema gráfico e bibliotecas

- O caminho gráfico nativo identificado para este ambiente é PowerVR via `libEGL.so` e `libGLESv2.so`.
- Considerar OpenGL ES 2.0 / 3.2 conforme a implementação e o driver efetivamente disponíveis.
- Não presumir Mesa, GBM, DRM/KMS, `/dev/dri` ou GPU Mali física.
- O nome `mali` / `MALI_CreateWindow` em drivers SDL do sistema não significa que o hardware tenha GPU Mali: neste aparelho, o alvo gráfico é PowerVR GE8300.
- Não presumir suporte a Vulkan.
- Distinguir explicitamente:
  1. GLES nativo PowerVR;
  2. GL4ES (`libGL.so.1`) para compatibilidade OpenGL desktop;
  3. SDL2/SDL3 dinâmico ou estático.
- Antes de escolher ou alterar o backend gráfico, consultar as regras detalhadas da seção 3 e os casos catalogados na seção 7.

### Restrições de memória e desempenho

- Tratar 1 GB como RAM física total, não como memória livre disponível ao jogo. O Linux, serviços, frontend e bibliotecas também consomem memória.
- Medir `MemAvailable`/`MemFree`, swap e consumo do processo no aparelho antes de definir limites de memória.
- Preferir assets compactados, carregamento sob demanda, liberação de recursos não utilizados e reutilização de buffers.
- Evitar alocações frequentes, cópias desnecessárias de texturas, shaders multi-tap caros e processamento excessivo na thread principal.
- Não assumir que quatro núcleos significam que o jogo pode executar quatro threads pesadas sem contenção; medir o custo real no Cortex-A53.
- A meta de 60 FPS depende do jogo, do backend gráfico e da carga de CPU/GPU. Priorizar frame pacing estável; quando necessário, considerar 30 FPS estáveis.

### Entradas, áudio e apresentação

- Considerar os controles físicos descritos na seção 5 e confirmar o mapeamento real pelo `gamecontrollerdb.txt` e pelos dispositivos em `/dev/input`.
- A dimensão em pixels da tela do Trimui Smart Pro é **1280 × 720 (HD / 720p)** — largura (`W`) de **1280 pixels** e altura (`H`) de **720 pixels**, no formato **16:9**. Todos os jogos/ports devem seguir essa configuração de tela (`1280x720`, `16:9`); validar proporção, escala, viewport e área segura no aparelho.
- **Regra de preenchimento (sem fundo preto):** se o jogo não puder atender nativamente a `1280x720` (`16:9`) — por exemplo, proporção fixa `4:3` ou viewport menor —, configurar/renderizar um **background estilizado gamer** (bezel/moldura temática) preenchendo as bordas para nunca deixar o fundo preto.
- Não presumir backend de áudio. Identificar as bibliotecas e dispositivos disponíveis no firmware antes de selecionar SDL audio, ALSA, PulseAudio ou outra implementação.
- O Wi-Fi de referência é 2,4 GHz; não depender de conexão de 5 GHz para instalação, execução ou recursos essenciais do port.

### Regra de verificação

A ficha acima descreve o perfil de referência do TG5040 e não substitui a inspeção do firmware instalado. Para cada port, registrar separadamente:

- **Confirmado pela ficha/regras:** característica documentada neste arquivo.
- **Confirmado no aparelho:** característica verificada por comando, log ou teste físico.
- **Não verificado:** característica que não pode ser presumida.

Nunca afirmar que o port funciona no Trimui apenas porque compilou ou passou em simulação no PC. A validação final de vídeo, áudio, controles, desempenho e estabilidade deve ocorrer no aparelho real, conforme a seção 6.1.

---

## 2. Separação de Módulos e Estrutura de Pastas (Autocontida)

**Regra de isolamento:** Nunca modificar pastas do sistema (`System/`, `Emus/`, `Apps/`, `RetroArch/`, `BIOS/`) nem outros ports. Todo port adaptado deve ficar 100% autocontido em:

1. `Roms/PORTS/<Nome do Jogo>.sh` — Wrapper/launcher público exibido no menu Ports.
2. `Data/ports/<id_port>/` — Pasta do port contendo binários, `runtime/` ou `libs/`, `gamedata/`, `saves/`, configurações e logs.
3. `Imgs/PORTS/<Nome do Jogo>.png` — **Capa obrigatória** para o menu em toda nova adaptação de port (usar **arte conceitual / arte oficial** do jogo, ex.: capa vertical oficial da Steam/loja oficial, ou do pacote original quando houver).
   - **Padrão visual da capa (`Imgs/PORTS/` — Cabeçalho de Sistema + Arte Conceitual):** sempre que criar, adaptar, substituir ou gerar qualquer capa de port em `Imgs/PORTS/`, seguir obrigatoriamente este layout:
     - **Cabeçalho superior (faixa preta no topo, ~12% da altura):**
       - **Esquerda (linha 1):** logo de 3 pontos da Trimui (branco) + texto em itálico **`TRIMUI`** (negrito branco) **`SMART PRO`** (branco).
       - **Direita:** silhueta branca do portátil Trimui Smart Pro (com D-pad, tela e botões), emoldurada por uma linha divisória que sobe em diagonal para a direita.
       - **Esquerda (linha 2, abaixo da linha divisória):** ícone em cruz pixelada do CrossMix + texto em itálico **`CROSS`** (negrito branco) **`MIX`** (na cor de destaque).
     - **Cor de destaque (Roxo Suave):** usar **roxo suave** (ex.: `#A78BFA` / `#B388FF`, lavanda/roxo pastel com brilho sutil — cor favorita do usuário) na linha divisória/moldura do portátil, no ícone do CrossMix e na palavra `MIX`.
     - **Área principal (abaixo do cabeçalho):** manter a **arte conceitual / oficial** do jogo com recorte centralizado (sem distorcer) e o logo/título oficial do jogo visível.
   - **Rodapé padrão (`Imgs/PORTS/`):** aplicar na parte inferior o rodapé centralizado `adaptação feita por ig: @rhuanfelipee` (aplicável somente a `Imgs/PORTS/`, sem alterar capas de outros consoles).
   - **Tamanho da capa:** gerar sempre em **`848x1229` px** (PNG, preservando transparência). Redimensionar mantendo a proporção até cobrir `848x1229` (Lanczos) e recortar o excesso centralizado — nunca esticar/distorcer a arte. Partir sempre da arte original (sem rodapé anterior) para não acumular legendas.
   - **Legenda discreta:** fonte pequena (≈ `2,2%` da largura, ~19 px em 848 px), texto branco com ~`80%` de opacidade e sombra suave para leitura, sem faixa sólida — no máximo um degradê escuro sutil (até ~`45%` de opacidade) só na área do texto — e margem inferior de ~`1,5%` da altura. Se a base da capa for transparente ou tiver borda clara (ex.: mockup de caixa 3D), subir a legenda até ficar sobre a arte escura logo acima da borda. A legenda não deve competir com a arte nem cobrir logos/títulos; conferir a legibilidade sobre fundo escuro (menu do TSP).

### Destino padrão de instalação direta (`D:\` ou `E:\`)

- **Observação obrigatória — Verificação nos dois discos (`D:\` e `E:\`):** o cartão SD do Trimui Smart Pro pode ser montado tanto em `D:\` quanto em `E:\` dependendo da máquina/porta. Antes de qualquer operação (instalar, ler, analisar, testar, corrigir, desfazer ou finalizar), **procure sempre nos dois discos (`D:\` e `E:\`)** verificando onde está a estrutura oficial (`<SD>:\Roms\PORTS`, `<SD>:\Data\ports` e `<SD>:\Imgs\PORTS`) e onde o port alvo está localizado. Utilize a unidade encontrada como `<SD>:\` em todas as etapas.
- Sempre que for solicitado fazer, adaptar ou instalar um port para o Trimui Smart Pro, entregar/gravar os arquivos **diretamente no cartão SD encontrado (`<SD>:\`, padrão `D:\` ou `E:\`)**, posicionando cada módulo exatamente nas pastas da estrutura oficial:
  - `<SD>:\Roms\PORTS\<Nome do Jogo>.sh`
  - `<SD>:\Data\ports\<id_port>\`
  - `<SD>:\Imgs\PORTS\<Nome do Jogo>.png`
- **Verificação prévia obrigatória no cartão SD (`D:\` / `E:\`):** antes de copiar ou gravar qualquer arquivo, confirmar em `D:\` e `E:\` qual unidade está montada e possui a estrutura do Trimui Smart Pro (`Roms\PORTS`, `Data\ports` e `Imgs\PORTS`). Se nenhuma das duas unidades estiver disponível ou corresponder ao cartão do TSP, avisar o usuário e não gravar até o cartão estar conectado.
- **Observação — Leitura a partir do `/trimui-analisar`:** a partir da etapa `/trimui-analisar` (incluindo `/trimui-analisar`, `/trimui-testar`, `/trimui-corrigir`, `/trimui-desfazer` e `/trimui-finalizar`), o port deve ser **sempre lido diretamente do cartão SD encontrado (`D:\` ou `E:\`)** (`<SD>:\Roms\PORTS\`, `<SD>:\Data\ports\` e `<SD>:\Imgs\PORTS\`).
- **Segurança e limpeza no cartão:** respeitar a regra de isolamento (não alterar `<SD>:\System\`, `<SD>:\Emus\`, `<SD>:\Apps\`, `<SD>:\RetroArch\`, `<SD>:\BIOS\` nem outros ports) e não criar cópias duplicadas `_backup_original/` (os arquivos originais já permanecem preservados na pasta de origem no PC, e eventuais alterações pontuais em arquivos são salvas em `BACKUP/`). Ao concluir, validar os arquivos gravados no cartão e lembrar de executar **Menu → Refresh Roms** na aba `PORTS` após ejetar o cartão com segurança.

Ao preparar ou empacotar um port (`.zip`):

- Remover arquivos de divulgação/atalhos de outros aparelhos (ex.: `R36SPORTSBR.txt`, `.url`) e limpar pastas temporárias/logs antigos (`runs/`, `log.txt`, `*-last-run.log`).
- Para ports **NextOS V7** (`nxrun`, `nxv7-portmaster.sh`):
  - Manter o `.sh` original do NextOS V7 dentro de `Data/ports/<id_port>/` e usar um wrapper dedicado em `Roms/PORTS/<Nome do Jogo>.sh` (padrão `Shadow of the Colossus.sh` / `celosia`).
  - Se o gerador NextOS V7 for antigo (`<= 0.7.28`) e não buscar `GAMEDIR` na pasta pai, adicionar `"$NXV7_DIR/.."` e `"${PWD:-$NXV7_DIR}"` no loop `for nxv7_root in ...` do launcher interno.
  - Geradores **`>= 0.7.32`** (ver `NXV7_VERSION` no cabeçalho do launcher ou `GENERATION-V7.json`) já buscam `"$NXV7_DIR/../../ports"`: com o launcher interno em `Data/ports/<id>/`, o `GAMEDIR` resolve como `Data/ports/<id>/../../ports/<id>` (mesmo caminho visto no log real do `celosia`). **Não patchear** o launcher nesse caso.
  - **Arquivos fixados por SHA-256 — nunca editar:** launcher interno `<Nome do Jogo>.sh`, `runtime/*` (binários e `lib/libnx*.so`), `nxrun.plan`, `defaults/*`, `.nxrelease/*`, `COMPOSITION-V7.lock.json`, `GENERATION-V7.json`. Toda personalização vai para arquivos do usuário (`NEXTOSCONTROLLERS.gptk`, `NEXTOSSETTINGS.txt` na raiz, `UserData/Config.toml`) ou para o wrapper em `Roms/PORTS`.
  - Ao mover o launcher para dentro de `Data/ports/<id>/`, validar a integridade mapeando a entrada `<Nome do Jogo>.sh` do `MANIFEST.sha256`/lock para `<id>/<Nome do Jogo>.sh` (ferramenta: `../ferramentas/nxv7_verify.py <pasta Data/ports>`). Esperado: 0 problemas no manifesto, no lock e nos hashes do `nxrun.plan`.
  - **Estado de preparo** (`.nxrelease/prepared/*.json`, `prepare-status.json`): os recibos usam caminhos **relativos** e fixam a imagem de entrada (`gamedata/*.rvz|iso|...`) por tamanho/SHA-256. Mover a pasta inteira é seguro; **não apagar** a imagem de disco após a extração (invalida o preparo).
- **Entregáveis de ports com dados extraídos (NextOS V7 com `prepare`):**
  1. Pasta completa já preparada (`Roms/`, `Data/`, `Imgs/`) para copiar direto para a raiz do SD.
  2. `.zip` limpo sem dados do jogo: excluir `gamedata/*.rvz|iso|wbfs`, o conteúdo extraído (`data/DATA`), `.nxrelease/prepared/`, `.nxrelease/prepare-status.json`, `.nxruntime/`, `UserData/`, `logs/`, `runs/` — manter a pasta vazia `data/` (`prepare-root`) e `gamedata/README.txt`. Testar com `7z t`.
- **Sem cópia `_backup_original/` no `/trimui-portar`:** não duplicar toda a pasta do jogo em `_backup_original/` antes de copiar para o cartão SD — os arquivos originais na pasta de origem no PC já servem de referência intacta, e apenas arquivos modificados posteriormente em `/trimui-implementar` ou `/trimui-corrigir` recebem backup pontual em `BACKUP/`.

---

## 3. Módulo Gráfico (EGL / GLES2-3 vs GL4ES)

O lançador global `Emus/PORTS/launch.sh` injeta `/mnt/SDCARD/System/lib` no início de `LD_LIBRARY_PATH`. Essa pasta contém `libGL.so.1` (GL4ES) e `libEGL.so.1`, o que quebra ports que usam EGL/GLES nativo (`EMIXED` ou `Targeting OpenGL 2.1` / `desktop-gl-rejected`).

Para qualquer port que use **OpenGL ES nativo** (NextOS V7, SDL2+GLES, etc.):

- Limpar variáveis conflitantes no wrapper antes de iniciar o jogo:
  ```sh
  unset LD_PRELOAD
  unset SDL_VIDEODRIVER
  unset LIBGL_ALWAYS_SOFTWARE
  unset GALLIUM_DRIVER
  unset MESA_LOADER_DRIVER_OVERRIDE
  unset LIBGL_DRIVERS_PATH
  unset __EGL_VENDOR_LIBRARY_FILENAMES
  unset SDL_VIDEO_EGL_DRIVER
  export LD_LIBRARY_PATH="/usr/trimui/lib:/usr/lib"
  export SDL_VIDEO_GL_DRIVER="libGLESv2.so"
  export SDL_OPENGL_ES_DRIVER=1
  export XDG_RUNTIME_DIR="/tmp"
  export TMPDIR="/tmp"
  ```
- Em ports **NextOS V7**, adicionar também:
  ```sh
  export NXVIDEO_SDL_PAIR_CANDIDATES="libEGL.so+libGLESv2.so"
  ```
- **Armadilhas conhecidas do `libSDL2-2.0.so.0` (`mali`) + PowerVR no TSP:**
  - `SDL_GL_GetProcAddress("egl*")` retorna `NULL` para funções core EGL 1.0/1.4 (ex.: `eglGetCurrentDisplay`), pois o `eglGetProcAddress` da PowerVR só retorna extensões.
  - Quando o binário for protegido por SHA-256 (ex.: `nxrun.plan`), **não** patchear o executável do jogo; usar um shim `LD_PRELOAD` (`dlsym` na `libEGL.so` como fallback + correção de `SDL_GL_GetAttribute`).
  - Como o supervisor `nxrun` executa `unsetenv("LD_PRELOAD")`, injetar o carregador de `LD_PRELOAD` via `patchelf --add-needed` em `runtime/lib/libnxvideo_sdl.so.1` (executado no processo `rr-v7-launch`, após o `nxrun`).
- Também remover no wrapper `LIBGL_FB`, `LIBGL_ES` e `LIBGL_GL` (herdados do ambiente GL4ES) em ports GLES nativos.
- **Classificar o SDL do jogo antes de aplicar qualquer shim:**
  - **SDL dinâmico** (`libSDL2-2.0.so.0`/`libSDL3.so.0` no `DT_NEEDED`): as armadilhas acima e o shim `libtsp_gl_fix.so` se aplicam.
  - **SDL estático** (sem `libSDL*` no `DT_NEEDED`, mas com strings `MALI_CreateWindow`, `SDL_EGL_LoadLibrary` no binário, ex.: NextOS V7 WiiCompiled/Aurora `wario-shakeit`): `LD_PRELOAD` **não intercepta** `SDL_GL_*` — não usar `libtsp_gl_fix.so` nem patchear `libnxvideo_sdl.so.1`. Mesmo abrindo `libEGL.so.1` via `dlopen`/`dlsym`, o driver `mali-fbdev` da SDL3 passa `mali_native_window*` não-nulo e atributos estritos que podem falhar na PowerVR (`mali-fbdev: can't create EGL window surface`). Nesse caso, usar shim `aarch64` (`GLIBC_2.17`) injetado via `patchelf --add-needed` no executável (quando não protegido por SHA-256 no `nxrun.plan`), redirecionando apenas `dlsym@GOT` do binário (sem exportar `dlsym` globalmente nem usar `dlvsym`) e espelhando `0x1000000` se o `patchelf` deslocar `LOAD 0` em binários `EXEC` não-PIE.
  - SDL3 estático traz os drivers `wayland,x11,kmsdrm,mali,offscreen`; no TSP (sem `/dev/dri`) cai no **`mali` (fbdev `/dev/fb0`)**, o mesmo caminho do SDL2 do sistema. **Não forçar** `SDL_VIDEODRIVER`.
- **`nxvideo-sdl-probe`** (NextOS V7) carrega o SDL **do sistema** via `dlopen` (`libSDL3.so.0` ou `libSDL2-2.0.so.0`) para medir o par EGL/GLES mesmo quando o jogo tem SDL estático; por isso a limpeza de ambiente + `NXVIDEO_SDL_PAIR_CANDIDATES` continua obrigatória. `wario-v7-launch`/`*-v7-launch` expõe o par como aliases (`/tmp/nx*-video-*/pair`: `libEGL.so.1`, `libGLESv2.so.2`) antes do `exec` do jogo.

---

## 4. Módulo de Bibliotecas e Dependências

- Antes de finalizar a adaptação, verificar as dependências dinâmicas (`DT_NEEDED`) de todos os executáveis em `runtime/` ou na raiz do port.
- Garantir que todas as bibliotecas listadas em `COMPOSITION-V7.lock.json` (como `libnxpm.so.0.3.2`, `libnxconfig.so.1`, `libnxfs.so.1`, `libnxinput.so.1`, `libnxlock.so.1`, `libnxrun.so.2`, `libnxruntime.so.1`, `libnxvideo_sdl.so.1`) existam fisicamente em `runtime/` / `runtime/lib/`, pois extrações no Windows podem descartar symlinks.
- **Checklist por ELF** (todos os executáveis e `.so` do port): `e_machine = aarch64`, interpretador `/lib/ld-linux-aarch64.so.1`, versão `GLIBC_*` máxima exigida `<= 2.28`, e cada `DT_NEEDED` resolvido por `runtime/lib`/`libs/` do port ou pela base do sistema (`libc`, `libm`, `libpthread`, `libdl`, `/usr/lib`). Bibliotecas abertas por `dlopen` (EGL/GLES, `libasound.so.2`, `libpulse`) não aparecem no `DT_NEEDED` — confirmar por strings.
- **Ferramenta sem WSL:** se o WSL/toolchain `aarch64` não estiver disponível ou travar, usar `../ferramentas/tsp_elfinfo.py <pasta>` (Python puro: tipo, arquitetura, `PT_INTERP`, `DT_NEEDED`, `SONAME`, `VERNEED`/GLIBC máxima). Sempre rodar com `python -I`.
- **Referência validada (estrutura/ELF):** `wario-shakeit` (NextOS V7 0.7.32, nxvideo-sdl 0.1.13) — todos os ELF `aarch64`, GLIBC máx. `2.28` (`wario-shakeit`, `nodtool`), demais `2.17`; jogo depende só de `libc/libm/libpthread/libdl` (SDL3 estático; EGL/GLES/ALSA/Pulse via `dlopen`).

---

## 5. Módulo de Controles, PortMaster e Configurações

- **PortMaster no TSP:** `controlfolder` fica em `/mnt/SDCARD/Apps/PortMaster/PortMaster` e `directory` aponta para `mnt/SDCARD/Data`.
- **Stock mode (sem `bash`):** em wrappers NextOS V7 com `export NXV7_REEXEC=1`, exportar manualmente:
  ```sh
  if [ -f "$root/Apps/PortMaster/PortMaster/gamecontrollerdb.txt" ]; then
    export SDL_GAMECONTROLLERCONFIG_FILE="$root/Apps/PortMaster/PortMaster/gamecontrollerdb.txt"
  fi
  ```
- **Mapeamento e vídeo:**
  - Copiar `defaults/NEXTOSCONTROLLERS.gptk` para `NEXTOSCONTROLLERS.gptk` na raiz do port quando ausente.
  - Manter `NEXTOSSETTINGS.txt` com `video.aspect=auto` e `quality=auto` (adequado para 1280×720).
  - Ajustes de mapeamento só na cópia do usuário `NEXTOSCONTROLLERS.gptk` (raiz do port), com um comentário explicando a mudança; `defaults/NEXTOSCONTROLLERS.gptk` é fixado por SHA-256. Manter o mesmo `format =` e as duas seções (`[menu]` e `[gameplay]`), usando apenas ações listadas no cabeçalho do arquivo.
  - Mapeamento-base desejado no TSP: D-pad/analógico = mover; **A** = ação principal; **B** = secundária; **X** = especial; **Y** = adicional; **L/R** = auxiliares; **START** = pausa; **SELECT** = menu; **SELECT+START** = sair. Eliminar duplicações de face buttons (ex.: Wario: `X = wii.one` duplicava `B` → `X = wii.shake`).
  - Os nomes `A/B/X/Y` do GPTK seguem o `gamecontrollerdb.txt` do PortMaster; se no aparelho A/B ficarem invertidos em relação ao rótulo físico, trocar `A`↔`B` (e `X`↔`Y`) nas duas seções.
- **Ports com `gptokeyb`:** preservar a linha `sleep 0.6 # For TSP only, do not move/modify this line.` após `$GPTOKEYB ... &`.
- **Memória (1 GB RAM), CPU Clock e `devfreq` (obrigatório em todos os ports):** em **qualquer** port (sem limitações artificiais), definir `scaling_governor=performance`, elevar `scaling_max_freq` até `2000 MHz` (fallback `1800 MHz` via `scaling_available_frequencies`, pois no TSP vem limitado a `1200 MHz` por padrão) e ativar `governor=performance` em todos os `/sys/class/devfreq/*/governor` graváveis durante a execução (restaurando os valores originais ao sair). Habilitar também `512M` de swap em `zram` (`lz4`) quando `MemTotal < 1572864` kB, sem swap ativo e com `/sys/block/zram0/disksize = 0`, executando `swapoff` e reset de `zram0` no encerramento.
  - Vale também para recompilações pesadas NextOS V7 (Wii/WiiCompiled, Vita etc.).
  - Implementar sem depender de `awk`: ler `/proc/meminfo` e `/proc/swaps` com `while read`; tentar `modprobe zram num_devices=1` se `/sys/block/zram0` não existir; se `disksize`/`mkswap`/`swapon` falhar, fazer `reset` imediatamente. Governor em `/sys/devices/system/cpu/cpu0/cpufreq/scaling_governor` (só se gravável).

---

## 5.1. Otimizações Box64, GL4ES e Shaders (Engines 2D/3D como Chowdren)

- **Box64 Dynarec seguro no ARM64:** evitar `BOX64_DYNAREC_BIGBLOCK=2` (ou superior) e `BOX64_DYNAREC_CALLRET=1` em executáveis C++ grandes (estouram o alcance ±1 MB do `LDR` PC-relative e causam `SIGSEGV` antes do `main()`). Usar por padrão `BOX64_DYNAREC=1`, `BOX64_DYNAREC_BIGBLOCK=1`, `BOX64_DYNAREC_CALLRET=0`, `STRONGMEM=0`, `FASTNAN=1`, `FASTROUND=1`, `SAFEFLAGS=0`, `X87DOUBLE=0` (e manter modo seguro em `settings.txt` reduzindo para `BIGBLOCK=0`).
- **Contexto GL4ES + PowerVR:** após carregar `libgl_${CFW_NAME}.txt` / `libgl_default.txt`, forçar `export LIBGL_FB=2` (fbdev/FBO, sem GBM). Quando um binário solicitar contexto OpenGL desktop (`SDL_GL_CONTEXT_PROFILE_MASK = 0`), usar o `libEGL.so` nativo (sem `gl4es/libEGL.so.1` nem `SDL_VIDEO_EGL_DRIVER`) e ajustar via código/patch (`SDL_GL_SetAttribute`) para `SDL_GL_CONTEXT_PROFILE_MASK = 4` (`ES`), `MAJOR = 2`, `MINOR = 0`, mantendo `SDL_VIDEO_GL_DRIVER` e `BOX64_LIBGL` apontando para `gl4es.aarch64/libGL.so.1`.
- **Backgrounds e cópia rápida em GPU (`glCopyTexSubImage2D`):**
  - **Não usar `LIBGL_SKIPTEXCOPIES=1`** em builds `gl4es` sem shader hacks (`discard;`), pois deixa texturas de fundo (`background_texture`) com memória de vídeo não inicializada (ruído colorido pixelado).
  - No `gl4es`, `glCopyTexSubImage2D` só usa a cópia rápida em GPU (`gles_glCopyTexSubImage2D`) quando a textura de destino foi alocada como `GL_RGBA` (`0x1908`) + `GL_UNSIGNED_BYTE`. Se o jogo alocar como `GL_RGB` (`0x1907`), ocorre fallback em CPU (`malloc` + `glReadPixels()` + conversão RGBA→RGB + `glTexSubImage2D`). Alterar a alocação para `GL_RGBA` (`0x1908`) e garantir `alpha = 1.0` na função de amostragem do shader (`vec4(texture2D(t, coord).rgb, 1.0)`).
- **Redução de shaders multi-tap pesados:** em `1280x720` na PowerVR GE8300, aliviar shaders de distorção, bloom e blur (ex.: 5→1 tap em subamostragem de distorção, 13→5 taps em bloom, 24/31→9 taps em blur radial, 28→6 iterações em loops), mantendo intactas declarações `uniform`/`varying`, preservando o tamanho exato em bytes em pacotes de assets (`Assets.dat`) com padding de espaços e validando todos os shaders com `glslangValidator`.
- **Escala de FBO (`LIBGL_FB_TEX_SCALE`):** manter `1.0` (variável não exportada) por padrão para preservar nitidez e alinhamento com `glCopyTexSubImage2D`; deixar `0.5`/`0.75` apenas opcional em `settings.txt`.
- **Patches em `LD_PRELOAD`:** sempre confirmar no `log.txt` se o patch carregou (ex.: ausência de `libstdc++.so.6` impede o carregamento); quando falhar, aplicar patch binário direto validado por MD5, `objdump` e `cmp -l` com backup em `legacy/`.

---

## 6. Módulo de Logs e Diagnóstico

- Salvar logs de execução preferencialmente dentro da pasta do jogo (`Data/ports/<id_port>/logs/`) ou capturar `/tmp/<port>-*.log` para `<root>/<port>-last-run.log` durante testes.
- Evitar criar arquivos temporários ou logs soltos dentro de `Roms/PORTS/` ou `Emus/PORTS/`.
- Padrão do wrapper: `Data/ports/<id>/logs/tsp-launch.log` com rotação para `.prev`, registrando `LD_LIBRARY_PATH`/`SDL_VIDEODRIVER` **herdados**, o `gamecontrollerdb` usado, o governor antes/depois, `MemTotal`/zram e o `status` final; na saída copiar `/tmp/<id>-*.log` (startup/launcher-error do NextOS em cartões FAT/exFAT) para `logs/`. Os logs do supervisor ficam em `log.txt` e `runs/latest` (procurar `[native-video-pair]`, `[aurora] [gl]`, `nxvideo`, `SDL_EGL`, `MALI_`).

### 6.1. Testes obrigatórios no PC (antes de entregar)

1. `bash --posix -n` no wrapper, no launcher interno e no adaptador; conferir ausência de `\r` e de BOM.
2. Simular o cartão em uma pasta temporária (`<tmp>/SDCARD/{Emus/PORTS,Roms/PORTS,Data/ports/<id>,Apps/PortMaster/PortMaster}`), com o launcher NextOS **real** e um `runtime/nxv7-portmaster.sh` **stub** que imprime `GAMEDIR` e o ambiente, chamando `sh "<tmp>/SDCARD/Emus/PORTS/../../Roms/PORTS/<Jogo>.sh"` a partir de `Roms/PORTS`. Validar `GAMEDIR`, ambiente limpo, propagação de status (`0` e `79`), rotação de log e erro claro quando `Data/ports/<id>` não existe.
3. No Git Bash **não** exportar um `LD_PRELOAD` falso no teste (quebra o próprio Cygwin com `fatal error in forked process`); simular só `LD_LIBRARY_PATH`, `SDL_VIDEODRIVER`, `LIBGL_FB`.
4. Integridade NextOS (`nxv7_verify.py`) e checklist ELF (`tsp_elfinfo.py`).
5. Declarar no relatório o que foi validado no PC e o que ainda depende do aparelho; nunca afirmar funcionamento sem teste no TSP.

---

## 6.2. Modelo de Wrapper NextOS V7 (`Roms/PORTS/<Nome do Jogo>.sh`)

Base validada no PC no port `wario-shakeit` (substituir `PORT_ID`/`PORT_LAUNCHER`; o launcher interno fica inalterado em `Data/ports/<id>/`):

```sh
#!/bin/sh
PORT_ID="<id_port>"
PORT_LAUNCHER="<Nome do Jogo>.sh"
SELF_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" 2>/dev/null && pwd -P) || SELF_DIR=""
SDROOT=""
for c in "${SELF_DIR%/[Rr]oms/*}" "${SELF_DIR%/[Rr]oms}" /mnt/SDCARD; do
  if [ -n "$c" ] && [ -f "$c/Data/ports/$PORT_ID/nxrun.plan" ] && [ -f "$c/Data/ports/$PORT_ID/$PORT_LAUNCHER" ]; then SDROOT=$c; break; fi
done
[ -n "$SDROOT" ] || { echo "$PORT_ID: Data/ports/$PORT_ID nao encontrado ($SELF_DIR)" > "/tmp/$PORT_ID-tsp-error.log"; exit 1; }
GAMEDIR="$SDROOT/Data/ports/$PORT_ID"; LOGDIR="$GAMEDIR/logs"; mkdir -p "$LOGDIR"
LOG="$LOGDIR/tsp-launch.log"; [ -f "$LOG" ] && mv -f "$LOG" "$LOG.prev"; exec >"$LOG" 2>&1
echo "inherited LD_LIBRARY_PATH=${LD_LIBRARY_PATH:-} SDL_VIDEODRIVER=${SDL_VIDEODRIVER:-}"
cd "$GAMEDIR" || exit 1
SPLASH_BIN="$SDROOT/System/bin/sdl2imgshow"
SPLASH_BG="$SDROOT/System/resources/background.png"
SPLASH_FONT="$SDROOT/System/resources/DejaVuSans.ttf"
if [ -x "$SPLASH_BIN" ] && [ -f "$SPLASH_BG" ] && [ -f "$SPLASH_FONT" ]; then
  LD_LIBRARY_PATH="$SDROOT/System/lib:/usr/trimui/lib:${LD_LIBRARY_PATH:-}" \
    "$SPLASH_BIN" -i "$SPLASH_BG" -f "$SPLASH_FONT" -s 36 -c "0,0,0" \
    -t "Carregando <Nome do Jogo>..." >/dev/null 2>&1 &
  SPLASH_PID=$!
  sleep 2
  kill "$SPLASH_PID" 2>/dev/null || true
  wait "$SPLASH_PID" 2>/dev/null || true
fi
unset LD_PRELOAD SDL_VIDEODRIVER LIBGL_ALWAYS_SOFTWARE GALLIUM_DRIVER MESA_LOADER_DRIVER_OVERRIDE \
      LIBGL_DRIVERS_PATH __EGL_VENDOR_LIBRARY_FILENAMES SDL_VIDEO_EGL_DRIVER LIBGL_FB LIBGL_ES LIBGL_GL
export LD_LIBRARY_PATH="/usr/trimui/lib:/usr/lib" SDL_VIDEO_GL_DRIVER="libGLESv2.so" SDL_OPENGL_ES_DRIVER=1
export XDG_RUNTIME_DIR="/tmp" TMPDIR="/tmp" NXVIDEO_SDL_PAIR_CANDIDATES="libEGL.so+libGLESv2.so" NXV7_REEXEC=1
PM_DIR="$SDROOT/Apps/PortMaster/PortMaster"
[ -f "$PM_DIR/gamecontrollerdb.txt" ] && export SDL_GAMECONTROLLERCONFIG_FILE="$PM_DIR/gamecontrollerdb.txt"
[ -f NEXTOSCONTROLLERS.gptk ] || cp -f defaults/NEXTOSCONTROLLERS.gptk NEXTOSCONTROLLERS.gptk 2>/dev/null
[ -f NEXTOSSETTINGS.txt ] || cp -f defaults/NEXTOSSETTINGS.txt NEXTOSSETTINGS.txt 2>/dev/null
# (governor performance + zram 512M condicionais — ver módulo 5; definir tsp_cleanup que restaura tudo,
#  copia /tmp/$PORT_ID-*.log para $LOGDIR e faz sync)
CHILD=""; trap '[ -n "$CHILD" ] && kill -TERM "$CHILD" 2>/dev/null' INT TERM HUP
sh "$GAMEDIR/$PORT_LAUNCHER" "$@" & CHILD=$!
wait "$CHILD"; STATUS=$?
while kill -0 "$CHILD" 2>/dev/null; do wait "$CHILD"; STATUS=$?; done
trap - INT TERM HUP; tsp_cleanup; exit "$STATUS"
```

- Chamar o launcher interno com `sh` explícito (o shebang dele é `#!/bin/bash`, que no TSP é BusyBox) e em segundo plano + `wait`, para repassar sinais e restaurar governor/zram ao sair.
- Versão completa de referência: `Roms/PORTS/Wario Land - Shake It!.sh` do port `wario-shakeit`.
- **Tela de carregamento obrigatória em todos os ports (`sdl2imgshow`):** incluir **sempre** no wrapper (`Roms/PORTS/<Nome do Jogo>.sh`), **antes** do `unset` de ambiente, o bloco padrão usando `$SDROOT/System/bin/sdl2imgshow` com `LD_LIBRARY_PATH="$SDROOT/System/lib:/usr/trimui/lib:${LD_LIBRARY_PATH:-}"`, `-i "$SDROOT/System/resources/background.png"`, **obrigatório** `-f "$SDROOT/System/resources/DejaVuSans.ttf" -s 36 -c "0,0,0"` junto de `-t "Carregando <Nome do Jogo>..."` (sem `-f`, o texto/splash falha), aguardar `sleep 2` (inteiro para compatibilidade total com BusyBox e tempo suficiente para desenhar no `/dev/fb0`) e encerrar (`kill "$SPLASH_PID"` + `wait "$SPLASH_PID"`) antes de iniciar o jogo — a imagem permanece no `/dev/fb0` sem conflito de SDL2/EGL/controles.

### 6.3. Ports ARM32 (`armhf`) com runtime `muGL` (somente jogos futuros ARM32)

> **Escopo estrito:** aplicar **exclusivamente** em novos ports cujo executável Linux real seja **ELF 32-bit ARM (`armhf` / ARM EABI)**. Não usar em binários `aarch64`, `x86_64`, APKs Android Java ou ports já funcionais sem necessidade.

- **Arquitetura do runtime (`System/mugl/` no SD — origem local mantida em `C:\Rhuan\ports\aprendizado\aprender-mugl`):**
  - `armhf/`: loader e bibliotecas base 32-bit (`ld-linux-armhf.so.3`, `libc.so.6`, `libdl.so.2`, `libgcc_s.so.1`, `libm.so.6`, `libpthread.so.0`, `librt.so.1`, `libstdc++.so.6`, `libutil.so.1`).
  - `lib32/`: ponte gráfica ARM32 (`libEGL.so.1`, `libGLESv1_CM.so.1`, `libGLESv2.so.2`, `libbsgl.so`) que encaminha chamadas EGL/GLES para o servidor 64-bit.
  - `daemon/mugl-server` + `server.sh`: daemon host 64-bit executado com `LD_LIBRARY_PATH="${MUGL_HOST_LIBRARY_PATH:-}"` (`/usr/trimui/lib:/usr/lib:/usr/lib64`).
  - `run.sh`: executa `armhf/ld-linux-armhf.so.3 --library-path "$runtime/lib32:$runtime/armhf${MUGL_PORT_LIBS:+:$MUGL_PORT_LIBS}" "$@"`, aceitando `MUGL_PROFILE` (`gles2` ou `samurai2`).
- **Fluxo de análise e integração com `mugl-port.sh`:**
  1. Confirmar com `file` / `readelf -h` (ou `sh /mnt/SDCARD/System/mugl/mugl-port.sh inspect <dir> <exe>`) que o binário real é `ELF 32-bit ARM (ARM32)`.
  2. Verificar o backend gráfico real em `readelf -d`, logs e código (`libGLESv1_CM` sugere GLES 1.1; `libGLESv2` sugere GLES 2.0; GLES 3.x/Vulkan exigem investigação/shim próprio — não assumir `gles2` apenas por ser ARM32).
  3. Isolar bibliotecas ARM32 exclusivas do jogo em pasta própria (ex.: `host-libs/`) e passar via `MUGL_PORT_LIBS` (sem copiar libs do sistema CrossMix sem necessidade).
  4. Gerar o auxiliar com `sh /mnt/SDCARD/System/mugl/mugl-port.sh setup <dir> <exe> <perfil> [host-libs]` (cria `mugl-launch.sh` na raiz do port) e, no lançador original, trocar apenas a chamada do executável por `sh "$GAMEDIR/mugl-launch.sh" ...`, preservando controles, variáveis, diretório de trabalho e saves.
- **Padrões extras para ARM32 (`muGL` + NextOS V7 / ALSA):**
  - Em integração `nxrun`/SDL2 ARM32 (`nxv7-mugl.sh`), definir `MUGL_EGL_DEVICE=1`, `MUGL_PRESENT_PBUFFER=1`, `SDL_VIDEODRIVER=offscreen`, `SDL_EGL_LIBRARY="$MUGL_DIR/lib32/libEGL.so.1"`, `SDL_OPENGL_LIBRARY="$MUGL_DIR/lib32/libGLESv2.so.2"`, e encapsular `nxrun`/`nxpm-nextos` via `armhf-session` + `ld-linux-armhf.so.3`.
  - Se `SDL_GAMECONTROLLERCONFIG` exceder `65536` bytes (database completa do PortMaster), executar `unset SDL_GAMECONTROLLERCONFIG` e manter `SDL_GAMECONTROLLERCONFIG_FILE` para evitar falha `"Argument list too long"` em `exec` subsequentes.
  - Em falhas de áudio `time32` no ALSA ARM32 sobre kernel 64-bit, usar referência de `alsa-time32/libasound.so.2` em `MUGL_PORT_LIBS`.
  - Catálogo de referência `muGL` (`C:\Rhuan\ports\aprendizado\aprender-mugl\mugl\mugl\ports\`): `asphalt8`, `codboz`, `darkknight`, `deadspace`, `devil-may-cry-3`, `devilmaycry4-ios`, `fs14`, `gangstarrio`, `gow`, `sims3`, `swordigo`, `titansouls`. Sempre consultar `C:\Rhuan\ports\aprendizado\aprender-mugl` ao adaptar futuros jogos ARM32 (`armhf`).

---

## 7. Aprendizado Contínuo com Novos Erros

Sempre que este arquivo de regras/skill for carregado durante o trabalho em um port no Trimui Smart Pro:

1. **Critério aberto de conclusão (salvar automaticamente):** sempre que, pelo sentido da conversa (sem depender de palavras-chave fixas), você confirmar algum acerto do port ou indicar que ele está encerrado com sucesso e não vamos mais trabalhar nele, **armazene automaticamente neste mesmo arquivo** (`TrimuiSmartPro.md`) os erros/incompatibilidades encontrados e as soluções aplicadas naquele port (se houver), atualizando a tabela correspondente.
2. **Critério aberto de falha/abandono (não salvar):** sempre que, pelo sentido da conversa (sem depender de palavras-chave fixas), você indicar que o port não deu certo ou não foi adiante com sucesso, **NÃO armazene** os erros, tentativas ou soluções desse port neste documento.
3. **Unificação obrigatória:** apenas adicione e unifique neste mesmo arquivo — **nunca** crie um arquivo de regras paralelo nem sobrescreva ou apague regras anteriores.
4. **Consulta prévia:** consulte este catálogo antes de iniciar novos ports ou correções para reaproveitar soluções validadas e evitar erros já conhecidos.
5. **Critério de registro:** registre apenas **sintoma/erro exato observado**, **causa raiz verificada** e **solução reutilizável** (sem duplicar regras já existentes), marcando como definitiva na tabela principal somente após confirmação no dispositivo.

### Catálogo de Erros Conhecidos e Soluções

| Erro / Sintoma observado                                                                                                  | Causa raiz                                                                                                                                               | Solução padrão                                                                                                                                                                                                                                                                                |
| ------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `status=84`, `game=/roms2/ports/<id>` no NextOS V7                                                                        | Launcher interno (`nxgenerator <= 0.7.28`) não inclui a pasta pai na busca de `GAMEDIR`                                                                  | Adicionar `"$NXV7_DIR/.."` e `"${PWD:-$NXV7_DIR}"` ao `for nxv7_root in ...` no `.sh` interno                                                                                                                                                                                                 |
| `EMIXED` no `nxvideo-sdl-probe` ou `LIBGL: Targeting OpenGL 2.1`                                                          | `Emus/PORTS/launch.sh` injeta `/mnt/SDCARD/System/lib` (GL4ES + `libEGL.so.1`) no `LD_LIBRARY_PATH`                                                      | Limpar variáveis `LIBGL_*`/`MESA_*` e definir `LD_LIBRARY_PATH="/usr/trimui/lib:/usr/lib"` + `SDL_OPENGL_ES_DRIVER=1` + `SDL_VIDEO_GL_DRIVER="libGLESv2.so"`                                                                                                                                  |
| `RR_NXGL_OPEN_RESULT result=-4 backend=mali stage=11 reason=14` / `GetProc('eglGetCurrentDisplay') = (nil)`               | `eglGetProcAddress` da PowerVR no TSP retorna `NULL` para funções core EGL 1.0/1.4                                                                       | Usar shim `LD_PRELOAD` (`libtsp_gl_fix.so`) com fallback `dlsym` em `libEGL.so` e correção de `SDL_GL_GetAttribute`                                                                                                                                                                           |
| `LD_PRELOAD` ignorado pelo jogo em ports NextOS V7                                                                        | O supervisor `nxrun` executa `unsetenv("LD_PRELOAD")` antes de iniciar o jogo                                                                            | Injetar um carregador (`libtsp_preload_setter.so`) via `patchelf --add-needed` em `runtime/lib/libnxvideo_sdl.so.1`                                                                                                                                                                           |
| Falha ao carregar `.so` compilada no PC (`GLIBC_2.34 not found`)                                                          | Compilador moderno vincula `dlsym`/`dlopen` a versões recentes da glibc                                                                                  | Travar símbolos com `__asm__(".symver ..., ...@GLIBC_2.17")` e validar com `aarch64-linux-gnu-readelf -V`                                                                                                                                                                                     |
| `Warning: cannot create memory map (@0x400000 ...)` / `exit_code=139` no `box64`                                          | `box64` compilado como `EXEC` fixo em `0x400000` colide com binários x86_64 non-PIE                                                                      | Compilar `box64` como `PIE` (`-fPIE -pie`, `Type: DYN`) para `aarch64` (`GLIBC <= 2.28`)                                                                                                                                                                                                      |
| `Warning, cannot pre-load ...` no `box64` para `.so` `aarch64`                                                            | `box64` intercepta `LD_PRELOAD` como biblioteca x86_64                                                                                                   | Injetar o shim `aarch64` no `box64` via `patchelf --add-needed` e exportar `dlsym@@GLIBC_2.17` via version script                                                                                                                                                                             |
| `Couldn't find matching EGL config` / `Not all OpenGL extensions supported` (`box64` + `GL4ES` + `SDL_DYNAPI_entry`)      | `libSDL2` (`mali`) consulta `libGLESv2.so` em vez do `GL4ES` e `eglChooseConfig` falha na PowerVR                                                        | Isolar `libGL.so.1` em `$GAMEDIR/libs`, definir `BOX64_LIBGL="libGL.so.1"` e interceptar `SDL_DYNAPI_entry`, `eglChooseConfig` e `SDL_GL_ExtensionSupported` (via `libGL.so.1`) no shim                                                                                                       |
| `ERROR: line continuation is not supported for this shader` na PowerVR                                                    | Compilador GLSL ES 1.00 da PowerVR rejeita `\` (line continuation) em shaders                                                                            | Interceptar `glShaderSource` (via `dlsym`) no shim nativo e remover `\\\r?\n` antes de enviar o shader para `libGLESv2.so`                                                                                                                                                                    |
| `SIGSEGV` antes do `main()` no `box64` (`0x44791f` / construtores C++)                                                    | `BOX64_DYNAREC_BIGBLOCK=2` e `CALLRET=1` geram blocos ARM64 > 1 MB, estourando o alcance de `LDR` PC-relative                                            | Usar `BOX64_DYNAREC_BIGBLOCK=1` e `BOX64_DYNAREC_CALLRET=0` (com fallback `BIGBLOCK=0` em modo seguro)                                                                                                                                                                                        |
| `OpenGBMDisplay: egl_eglGetPlatformDisplay is NULL` no `gl4es`                                                            | `LIBGL_FB=4` (GBM) usado no TSP sem `/dev/dri/card0`                                                                                                     | Forçar `export LIBGL_FB=2` (fbdev/FBO) após carregar `libgl_*.txt` no TrimUI                                                                                                                                                                                                                  |
| `SDL_EGL_CreateSurface fail: Couldn't find matching EGL config` com `gl4es`                                               | Jogo pede perfil OpenGL desktop (`0`) via `SDL_GL_SetAttribute` e `gl4es/libEGL.so.1` só repassa para `libEGL.so` da PowerVR                             | Remover `gl4es/libEGL.so.1` e `SDL_VIDEO_EGL_DRIVER`, manter `gl4es/libGL.so.1` e patchear `SDL_GL_SetAttribute` para ES 2.0 (`profile=4`, `major=2`, `minor=0`)                                                                                                                              |
| Fundo com ruído colorido pixelado ao usar `LIBGL_SKIPTEXCOPIES=1`                                                         | `gl4es` pula `glCopyTexSubImage2D` sem shader hacks (`discard;`), deixando `background_texture` sem inicializar                                          | Desativar `LIBGL_SKIPTEXCOPIES` (`0`) e manter `LIBGL_FB_TEX_SCALE` em `1.0` para copiar e exibir o background real                                                                                                                                                                           |
| `Lentidão extrema em cenas com background_texture` (ex.: Fase 2 / Desert do _Iconoclasts_)                                | Textura alocada como `GL_RGB` (`0x1907`) força `glReadPixels()` em CPU no `gl4es` + shaders multi-tap pesados (5–31 leituras/px)                         | Converter alocações de cópia para `GL_RGBA` (`0x1908`) com `alpha = 1.0` no shader e reduzir taps redundantes nos shaders (validando com `glslangValidator`)                                                                                                                                  |
| `mali-fbdev: can't create EGL window surface` / `SDL_GL_CreateContext (render) failed` em SDL3 estático (`wario-shakeit`) | Driver `mali-fbdev` da SDL3 passa `mali_native_window*` não-nulo e atributos estritos de config/colorspace rejeitados pela PowerVR fbdev                 | Injetar shim (`libwario_egl_fix.so`, `GLIBC_2.17`) via `patchelf --add-needed` com hook em `dlsym@GOT` para fallback em `eglChooseConfig` (relaxar `alpha`/`samples`/`depth`/`ES3`→`ES2`) e `eglCreateWindowSurface` (`win = NULL` e remoção de `EGL_GL_COLORSPACE`/`EGL_PRESENT_OPAQUE_EXT`) |
| `status=139` (`SIGSEGV` imediato) ao exportar `dlsym` global no shim                                                      | `dlvsym(RTLD_NEXT, "dlsym", "GLIBC_2.17")` compilado em glibc recente vincula em `libc.so.6` e falha/recursa na glibc `2.28` (onde fica em `libdl.so.2`) | Nunca exportar `dlsym` globalmente nem chamar `dlvsym`; usar `dlsym@GLIBC_2.17` normal e redirecionar somente a entrada `dlsym@GOT` do executável via `mprotect`                                                                                                                              |
| `Signal 11 (fault address 0x1000000)` após `patchelf --add-needed` em binário `EXEC` não-PIE                              | `patchelf` desloca `LOAD 0` (`__ehdr_start`) de `0x1000000` para `0xfe0000`, deixando `0x1000000` sem mapeamento quando o runtime lê o endereço base     | No construtor do shim, checar `msync((void *)0x1000000, 0x4000, MS_ASYNC)` (`ENOMEM`) e mapear com `mmap(..., MAP_FIXED)` (kernel `4.9.191` não tem `MAP_FIXED_NOREPLACE`) uma cópia somente leitura de `0xfe0000` em `0x1000000`                                                             |
| Capa nova em `Imgs/PORTS/*.png` não aparece no menu após atualização                                                      | Interface do TSP mantém cache em `Roms/PORTS/PORTS_cache7.db` e memória                                                                                  | Executar **Menu → Refresh Roms** na aba `PORTS` do aparelho após ejetar o SD com segurança                                                                                                                                                                                                    |
| Rastro/espelhamento na faixa inferior do fundo em áreas altas de salas 4:3 no `gmloadernext` (`neoH` do *Advent Neon*)    | Câmera 4:3 (`640×480` com `zoom=0.5`) usando fundos `640×360` (`16:9`), `VTiled=0`, sem `sScreenGrid` e `sFactor=2` (`360 px` < `480 px`), deixando `120 px` inferiores sem cobertura nem limpeza de cor; `libyoyo.so` também lê `assets/game.droid` de dentro de `game.apk` | Elevar `sFactor` nas chamadas `setLayerAsBackground` do `oBGController` da sala (`gml_RoomCC_neoH_17_Create`: `0x840f0002` → `0x840f0003`, escala `1.5×` = `960×540` sem alterar offsets) e atualizar `assets/game.droid` em disco e dentro de `game.apk` |
| Ausência de drivers `EGL`/`GLESv2` 32-bit (`armhf`) no TSP para jogos Unity `armv7` (`neoninferno`) | O sistema e os drivers PowerVR GE8300 do Trimui Smart Pro são exclusivamente `aarch64`, impedindo o carregamento direto de `libGLESv2.so.2`/`libEGL.so.1` em processos `armhf` | Usar ponte IPC 32→64 (`tspgl3`): servidor `aarch64` (`neoninferno_present`, `GLIBC_2.17`, `sigaction` sem `SA_RESTART`, `poll(..., 250)` antes de `accept()`, FBO `1280×720` em PowerVR GLES 3.2) + cliente `armhf` (`glbridge/libGLESv2.so.2` e `libEGL.so.1`, `GLIBC_2.4`, exportando funções GLES 3.2 e `eglQueryDevicesEXT`/`eglQueryDeviceStringEXT`/`eglGetPlatformDisplayEXT`) |
| `bionic_mutex_unlock` rejeitando ponteiros altos e `SIGILL` (`mcr p15`) em `libmonobdwgc-2.0.so` no `neoninferno` (`PER_LINUX32`) | Em kernel `aarch64` (`PER_LINUX32`), `malloc`/`mmap` retornam endereços até `0xffffffff` rejeitados por `bionic_mutex_unlock`, e o JIT do Mono emite `mcr p15` (`CP15BEN=0` no kernel `4.9.191`) | Patchear `bionic_mutex_unlock` no `ua_host` (`0xb48ae`: `movt r2, #0xffd2`; `0xb48c2`: `b.n c4944`) para aceitar ponteiros `>= 0x2d0000` até `0xffffffff`, e substituir `mcr p15` em `lib/libmonobdwgc-2.0.so` (`0x1f8920`) por `nop; dmb ish` (`0000a0e15bf07ff5`) |
| Tela de abertura do port (`sdl2imgshow`) não aparece antes de iniciar o jogo | Reduzir a espera do `sdl2imgshow` abaixo de `sleep 2` (ex.: `usleep 250000`) ou omitir `-f "$SDROOT/System/resources/DejaVuSans.ttf" -s 36 -c "0,0,0"` ao usar `-t` | Manter sempre no wrapper (`Roms/PORTS/<Jogo>.sh`) o bloco completo com `-i "$SPLASH_BG" -f "$SPLASH_FONT" -s 36 -c "0,0,0" -t "Carregando <Jogo>..."` e `sleep 2` antes de `kill` + `wait` |
| `Killed` (`exit_status=137` — OOM Killer) em transições/cutscenes no `gmloadernext` (`adventneon`) com `MemTotal=997816kB` | Kernel do TSP não possui `zram0` funcional (`swap_active=0`), e o consumo de `game.droid`/`audiogroup*`/texturas/superfícies excede 1 GB de RAM | Adicionar fallback de swap (`256M`) via `losetup` (`$GAMEDIR/userdata/.swap` + `mkswap` + `swapon`, liberando com `swapoff` + `losetup -d` em `tsp_cleanup()`), exportar `MALLOC_TRIM_THRESHOLD_=65536` e `MALLOC_MMAP_THRESHOLD_=65536`, e desativar `disableDistortion` (`true`) em `aNConfig.cfg` |
| `ALSA underrun` / engasgo com `port_clocks.py` ativo no `adventneon` | `port_clocks.py` só eleva `scaling_max_freq` no `rk3326`, mantendo o TSP limitado (`1200–1608 MHz`) e sem `devfreq` em `performance` | No wrapper (`Roms/PORTS/<Jogo>.sh`), elevar `scaling_max_freq` até `2000 MHz` (fallback `1800 MHz`) via `scaling_available_frequencies` e aplicar `performance` em `/sys/class/devfreq/*/governor` com restauração no `tsp_cleanup()` |
| `"Argument list too long"` em `exec` após `get_controls` do PortMaster (`nxv7-mugl.sh`) | `get_controls` exporta `SDL_GAMECONTROLLERCONFIG` com toda a base (~470 KiB), ultrapassando o limite de string de ambiente (`> 128 KiB`) | Checar tamanho (`> 65536` bytes), executar `unset SDL_GAMECONTROLLERCONFIG` e manter `SDL_GAMECONTROLLERCONFIG_FILE` para a SDL ler do arquivo |
| `Free memory = 3.85 MB` / `Killed` (OOM), `ALSA underrun` e `lag dips` no `gmloadernext` (`katanazero` — **veio de otimização `/trimui-otimizar-port`**) | CPU limitada (`1200 MHz`), `devfreq` fora de `performance`, pressão de heap/VRAM na PowerVR em 60 FPS e demora de abertura com swapfile `dd` em exFAT + `sleep 2` | Elevar CPU até `2000 MHz` + `devfreq` em `performance` (`tsp_cleanup()`), `MALLOC_TRIM_THRESHOLD_=65536`/`MALLOC_MMAP_THRESHOLD_=65536`, `libtsp_fps30.so` (`30 FPS` via `LD_PRELOAD`), `"disable_depth": true` + `"disable_rumble": true` em `gmloader.json` e `tools/splash` em `&` (sem swapfile `dd` em exFAT) |
| Scripts `bash`/ArkOS, `720x540` com letterbox, `dlopen("libGLESv2.so.2")` e `memory-guard` (`exit 10` em `swapfree=0`) no `unity6-gles3` + `libdandara.so` (`dandara`, Unity `2022.3.62f2` IL2CPP Android) | Origem ArkOSClone/RK3326 (`#!/bin/bash`, `sudo -n`, `ff400000.gpu`, `DANDARA_LETTERBOX=1`, `DANDARA_SERIAL_UPLOADS=1`) e `runtime_tuning.h` travado em `720x540`; `SetResolution_Injected` não resolve nesta build IL2CPP e `memory-guard` mata com `<128 MiB` sem `zram0` | Wrapper POSIX `sh` com `sdl2imgshow`, limpeza GL4ES, `LD_LIBRARY_PATH="/usr/trimui/lib:/usr/lib"`, `SDL_VIDEO_GL_DRIVER="libGLESv2.so"`, `SDL_OPENGL_ES_DRIVER=1`, CPU `2000 MHz` + `devfreq` `performance`, `tsp-launch.sh` (`ST_SCREEN_W=1280`, `ST_SCREEN_H=720`, `unset DANDARA_LETTERBOX DANDARA_SERIAL_UPLOADS`, `ST_NO_FORCE_STENCIL=1`, `MALLOC_*`, sem `memory-guard`) e patch em `libdandara.so` (`720x540`→`1280x720` em `0x64c0`/`0x64d4`/`0x66bc`/`0x66c0`, `"libGLESv2.so.2"`→`"libGLESv2.so"` em `0x30fc`, mantendo `GLIBC_2.17`/`libdl.so.2`). *Nota:* `ST_BUFFER_SPLIT_UPLOAD=1`/`job-worker-count=3`/`ST_TEXTURE_16BIT=1`/`mip=2`/`30 FPS` não eliminaram o pause síncrono do primeiro portal (I/O Unity IL2CPP + PowerVR sem `zram0`). |
| Scripts `bash`/RK3326 e `runtime/lib/` (`GLIBC_2.29+`) em adaptador Switch NX (`bladechimera-nx`, `bladechimera-switch-base-v0-astc1`) | `Blade Chimera.sh`/`launch.sh` usam `#!/bin/bash` e `port_clocks.py` (RK3326), `Emus/PORTS/launch.sh` injeta GL4ES e `runtime/lib/` traz `libasound.so.2`/`libdrm.so.2`/`libudev.so.1` com `GLIBC_2.29+` (acima da glibc `2.28` do TSP) | Wrapper POSIX `sh` com `sdl2imgshow` + limpeza GL4ES + CPU `2000 MHz`/`devfreq` `performance` + `tsp-launch.sh` mantendo `/usr/trimui/lib:/usr/lib` **antes** de `$GAMEDIR/lib` (`LD_LIBRARY_PATH="/usr/trimui/lib:/usr/lib:$GAMEDIR/lib"`), `SDL_VIDEO_GL_DRIVER="libGLESv2.so"`, `SDL_OPENGL_ES_DRIVER=1` e `video.aspect=auto` (confirmado no TSP: `57,7 FPS` mediana, `VmRSS` máx. `227 MiB`, `available-MiB` mín. `572 MiB`, `ZRAM_CREATED=0`, `exit_status=0`). |
| Congelamento e vazamento de memória ao matar inimigos em `bladechimera-nx` (pré-Wave 4C) | Hook `NSdestroy_total_Draw_0` omitia registros vivos do loop de cinzas, causando loop infinito de memória | Aplicar patch **Wave 4C** (`bin/bladechimera-nx` `1.943.584` bytes com `nsdestroy=0` e reciclagem de FBOs via `bc_surface_pool.h` + `compat/memory-session.sh` `5.452` bytes com fix `fs.protected_regular`), preservando `Blade Chimera.sh`/`tsp-launch.sh`/`NEXTOSSETTINGS.txt` (confirmado no TSP: `BC_WAVE4 installed nsdestroy=0`, `1.246` amostras, `exit_status=0`). |
| FPS baixo (`18–28 FPS`, 40.100+ `LOW_FPS`) e spam de log (`28.044` linhas `opensl`/`ainput`) no `limboloader` (`limbo` — **veio de otimização `/trimui-otimizar-port`**) | CPU limitada (`1200 MHz`), `devfreq` fora de `performance`, I/O contínuo de log no MicroSD e ausência de trava `use30hz = true` | Wrapper POSIX `sh` com `sdl2imgshow`, `tsp_cleanup()`, CPU `performance` até `2000 MHz`, `devfreq=performance`, `zram0 512M` condicional, limpeza GL4ES/Mesa, `/usr/trimui/lib:/usr/lib` antes de `$GAMEDIR/libs.${ARCH_DIR}`, output de `limboloader` em `/dev/null` (`logs/tsp-launch.log` leve; `LIMBO_DEBUG=1` opcional), `vsync_hz=60` (`limbo.toml` real no SD: `800x600`) e `use30hz = true` (`assets/settings.txt`). Confirmado no TSP (`rc=0`, `cpu_gov=conservative->performance`, `1200000->2000000`, `cleanup done rc=0`). |
| Personagem invisível (só pedaços da textura) no `limboloader` (`limbo` — **veio de otimização `/trimui-otimizar-port`**) | Troca de `precision highp float;` para `precision mediump float;` em `assets/data/shaders/gles/renderobject.fx` causou perda de precisão FP16 na PowerVR GE8300 | Manter/restaurar `precision highp float;` original em `assets/data/shaders/gles/renderobject.fx` (não reduzir precisão do shader de personagem para `mediump` na PowerVR GE8300). |
| Quadrado branco sólido no centro de explosões/bosses/desafios em `20xx-nx` (`20XX` — PowerVR Rogue GE8300) | `XX_FRAG_MEDIUMP=1` + `XX_FAST_PP_PREC=1` forçam `precision mediump float` (FP16 real na PowerVR GE8300), saturando o shader de explosão/flash para branco sólido (`1.0`); além disso, `XX_DISABLE_BLOOM=1` remove o bloom aditivo (`PostProcess::postProcessImage` / `additiveBloom`) e `XX_NO_DISCARD=1` desativa `ALPHA_DISCARD` | Manter `XX_RENDER_W=640` / `XX_RENDER_H=360` (escala 2× para `1280x720`) e definir `XX_FRAG_MEDIUMP=0`, `XX_FAST_PP_PREC=0`, `XX_DISABLE_BLOOM=0` e `XX_NO_DISCARD=0` em `tsp-launch.sh` (mantendo `XX_FAST_BLOOM=4` padrão, `XX_OPT_SKIP_DISTORT=1`, `XX_OPT_SHADERS=1`, `XX_TEX_16BIT=2`, `XX_FBO_RGB565=1`). |
| `Segmentation fault (139)` em `Process Chunk: ROOM` e travamento em `0%` (`Unable to find file in zip - assets/audiogroup*.dat`) no `gmloadernext.aarch64` (`omegastrike`, GMS 2.0) | `libyoyo.so` de GMS 1.4 (`r32908`) ou versões incompatíveis falha no chunk `ROOM` (`GMS_ver=2.0.0.0`), `libopenal.so` faltava em `lib/arm64-v8a/`, `gptokeyb2` exigia a raiz `PortMaster/` no `LD_LIBRARY_PATH` (`libinterpose.aarch64.so`) e `gmloadernext` exigia os `audiogroup*.dat` dentro do `.port` | Usar `libyoyo.so` + `libc++_shared.so` do wrapper GMS 2 **`2.2.1 - 17.apk`** (`Doronimmo/GameMakerPorts`), incluir `lib/arm64-v8a/libopenal.so`, empacotar `assets/audiogroup1.dat`, `assets/audiogroup2.dat` e `assets/config` (`ZIP_STORED`) no `.port`, e adicionar `$SDROOT/Apps/PortMaster/PortMaster` ao `LD_LIBRARY_PATH` do `gptokeyb2`. |
| Scripts `bash` PortMaster e herança GL4ES em port FNA/Mono `aarch64` (`bleed2`) | Wrapper original usava `#!/bin/bash`, `source`, `>(tee ...)` incompatíveis com BusyBox `sh`, e `Emus/PORTS/launch.sh` injetava GL4ES sobre o backend PowerVR/FNA3D | Reescrever `Roms/PORTS/Bleed 2.sh` em POSIX `sh` (`LF`, sem BOM) com `sdl2imgshow`, limpeza de `LD_PRELOAD`/`LIBGL_*`/`MESA_*`, `SDL_VIDEO_GL_DRIVER="libGLESv2.so"`, `SDL_OPENGL_ES_DRIVER=1`, `FNA3D_FORCE_MODES=1280x720`, `FNA3D_FORCE_DRIVER=OpenGL`, `FNA3D_OPENGL_FORCE_ES3=1`, `FNA3D_OPENGL_FORCE_VBO_DISCARD=1`, `mono-6.12.0.122-aarch64.squashfs` (`mono --ffast-math -O=all`), `gptokeyb -1 "mono"` (`sleep 0.6`) e CPU/devfreq `performance` (`2000 MHz`) com `tsp_cleanup()` (confirmado no TSP: `PowerVR Rogue GE8300`, `OpenGL ES 3.2`, `MojoShader Profile: glsles`, `1280x720`). |
| Jogo FNA/C# (`MONOMODDED_Bleed.exe`) em PortMaster com script Bash, GL4ES herdado e configuração genérica (`bleed`) | BusyBox `sh` falha com bashisms, `Emus/PORTS/launch.sh` injeta GL4ES/Mesa e o jogo requer Mono `aarch64` (`mono-6.12.0.122-aarch64.squashfs`) + flags FNA3D ES 3.2 para a PowerVR Rogue GE8300 | Reescrever wrapper em POSIX `sh` (`LF`) limpando GL4ES/Mesa, montar `mono-6.12.0.122-aarch64.squashfs`, definir `LD_LIBRARY_PATH="$GAMEDIR/libs:$MONODIR/lib:/usr/trimui/lib:/usr/lib"`, `SDL_VIDEO_GL_DRIVER="libGLESv2.so"`, `SDL_OPENGL_ES_DRIVER=1`, `FNA3D_FORCE_MODES=1280x720`, `FNA3D_FORCE_DRIVER=OpenGL`, `FNA3D_OPENGL_FORCE_ES3=1`, `FNA3D_OPENGL_FORCE_VBO_DISCARD=1`, `MONO_IOMAP=all`, `mono --ffast-math -O=all`, CPU/devfreq `performance` (`2000 MHz`) e `gptokeyb` (`sleep 0.6`). |

### Soluções aplicadas — pendentes de confirmação no aparelho

Soluções verificadas apenas no PC (análise binária, simulação, integridade). Ao confirmar no TSP, mover a linha para o catálogo acima com o sintoma real observado; se falhar, registrar o log e corrigir aqui.

| Situação                                                 | Análise                                                   | Solução aplicada                                                        | Port / data                  |
| -------------------------------------------------------- | --------------------------------------------------------- | ----------------------------------------------------------------------- | ---------------------------- |
| Port NextOS V7 com gerador `0.7.32` em `Data/ports/<id>` | Loop do launcher já inclui `"$NXV7_DIR/../../ports"`      | Sem patch no launcher; wrapper do módulo 6.2                            | `wario-shakeit` · 07/12/2026 |
| Imagem de disco removida após extração                   | Recibos `.nxrelease/prepared` fixam a entrada por SHA-256 | Manter `.rvz`/`.iso` em `gamedata/`; `.zip` limpo sem estado de preparo | `wario-shakeit` · 07/12/2026 |
| Face button duplicado no GPTK padrão                     | `X = wii.one` repetia `B`                                 | `NEXTOSCONTROLLERS.gptk` do usuário com `X = wii.shake`                 | `wario-shakeit` · 07/12/2026 |
| Port abre sem tela de carregamento e demora na tela preta (`gmloadernext`) | `gmloadernext.aarch64` lê `game.droid`/`audiogroup*.dat` (~394 MB) e `ROOM` (~194 MB) de forma síncrona antes de criar a janela, e `userdata/shader_cache` fica vazio na PowerVR (`misses=53`) | Exibir tela de carregamento em `Roms/PORTS/Advent Neon.sh` com `$SDROOT/System/bin/sdl2imgshow` (`0.5s` + `kill`/`wait`) antes do `unset` de ambiente e do `gmloadernext` | `adventneon` · 09/12/2026 |
| Demora de ~20s antes do splash e travamento na tela inicial (`wario-shakeit`) | `nxrun` leva ~20,4s entre `created`→`admitted` sem feedback visual; na tela inicial (`scene 0xFFDC`), `binary-cache` zerado + `skip_unready_pipelines = false` + `disable_copy_filter = false` travam a thread de renderização (frames de 150–533 ms) | Adicionar tela de carregamento com `sdl2imgshow` no wrapper `Roms/PORTS/Wario Land - Shake It!.sh` e ativar `skip_unready_pipelines = true` + `disable_copy_filter = true` em `UserData/Config.toml` | `wario-shakeit` · 09/12/2026 |
| Travamentos e queda de FPS em gameplay, inclusive em áreas abertas como `1-S1` (`wario-shakeit`) | Saída por `SELECT+START` chama `_Exit(0)` sem `binary_cache_shutdown()`, deixando `program_binary_cache.loading` e desabilitando `program_binary_cache.db` (`crash_count=2`, `disabled=1`) com compilação síncrona de shaders (`gx` 31–110 ms); `quality=auto` força `WARIO_LOGIC_STEPS=3` (máx. 20 FPS com CPU 47–102 ms/frame); além disso no TSP `scaling_max_freq` vem travado em `1200 MHz` mesmo após trocar o governor para `performance` e sem `devfreq` em `performance`, mantendo CPU a 50–57 ms em `1-S1` (`15–18 FPS`, `native_cycles=34–37/s`) | Zerado `crash_count`/`disabled` em `program_binary_cache.db`, removendo `program_binary_cache.loading` no `tsp_cleanup` apenas quando `STATUS=0`; alterado `quality=high` (`WARIO_LOGIC_STEPS=2`) em `NEXTOSSETTINGS.txt`, `vsync = false` em `UserData/Config.toml`, exportados `WARIO_RENDER_PERCENT=80`, `SPM_STATE_FILTER=1`, `SPM_TEX_NOBIAS=1`, `SPM_DECODE_MAX_PENDING=3` e elevado `scaling_max_freq` (até `2000 MHz` via `scaling_available_frequencies`) + `devfreq/*/governor=performance` com restauração no wrapper `Roms/PORTS/Wario Land - Shake It!.sh` | `wario-shakeit` · 10/12/2026 |
| `[sync] INVALID mutex unlock prevented` + `__cxa_guard_acquire failed to release mutex` (`exit_status=134`) em host ARMv7 (`maidencops-pc`) | No kernel `aarch64` (`PER_LINUX32`), o espaço de endereçamento 32 bits vai até `4 GB` e `malloc`/`mmap` alocam acima de `0xf8000000` (`slot=0xf8eedc88`); `bionic_mutex_unlock` rejeitava ponteiros `>= 0xf8000000` e `0x18000000..0x97ffffff` | Aplicado NOP (`0000a0e1`) nos desvios de faixa alta em `bionic_mutex_unlock` (`0x1621ec` e `0x1621f8`) em `D:\Data\ports\maidencops-pc\maidencops-host`, mantendo a verificação `>= 0x2d0000` e alinhamento de 4 bytes | `maidencops-pc` · 10/12/2026 |
| `SIGILL` (`ILL_ILLOPC`, `*pc=0xee070fba`) no Mono JIT (`libmonobdwgc-2.0.so`) em `aarch64` (`PER_LINUX32`) | O JIT do Mono emite `mcr p15, 0, r0, c7, c10, 5` (`0xee070fba`), instrução de barreira CP15 desabilitada no ARMv8 AArch32 do kernel `4.9.191` (`CP15BEN=0`) | Substituído `ba 0f 07 ee` (`mcr p15`) por `5b f0 7f f5` (`dmb ish`, ARMv7 nativo) em `0x24096c` de `game/lib/libmonobdwgc-2.0.so` e `game/lib/libmono.so` | `maidencops-pc` · 10/12/2026 |
| Threads de carregamento (`Loading.Preload`, `Background Job.`, `Thread Pool Wor`) presas nos núcleos `0-1` + polling lento no launcher (`neoninferno`) | `UA_AFFINITY` com `*:0-1` confina ~25 threads auxiliares em 2 núcleos durante o preload (enquanto núcleos `2-3` ficam ociosos) e `sleep 1` + múltiplas releituras de `live.cfg` atrasam a espera do `$TSPGL_READY` | Adicionadas regras de prefixo (`Loading.*:0-3 Background*:0-2 Thread*:0-2`) + `UA_NICE="Loading.Preload:-2 Loading.AsyncRe:-2"` e leitura em passagem única de `live.cfg` com polling `usleep 50000` em `tsp-launch.sh` | `neoninferno` · 11/12/2026 |
| Bordas pretas laterais (`640x480` 4:3) e scripts `bash`/`kmsdrm`/`libMali.so` incompatíveis no TSP (`vohenn`, Unity 6 `aarch64`) | `Vohenn.sh` / `probe-console.sh` usavam `#!/bin/bash`, `systemctl`, `kmsdrm` + `libMali.so`, e `VOHENN_LETTERBOX=1` forçava `640x480` (4:3) com `clear_colour(0,0,0,1)` em `host_adapter.c`/`fullscreen.c`; `runtime/lib/` continha `libasound`/`libdrm`/`libudev` (`GLIBC_2.29`/`2.30`) | Criados wrapper `Roms/PORTS/Vohenn.sh` e `Data/ports/vohenn/tsp-launch.sh` em POSIX `sh` (`LF`, sem BOM) com PowerVR GLES nativo (`LD_LIBRARY_PATH="/usr/trimui/lib:/usr/lib"`, `SDL_VIDEO_GL_DRIVER="libGLESv2.so"`), `ST_SCREEN_W=1280`/`ST_SCREEN_H=720`, `unset VOHENN_LETTERBOX VOHENN_PANEL_STRETCH`, `LD_PRELOAD` inline em `unity6-gles3`, CPU/devfreq `performance`, `zram` 512M condicional e splash `sdl2imgshow` | `vohenn` · 12/12/2026 |
| Aquecimento progressivo e queda de FPS/câmera lenta ao pausar (`limbo`, 30 FPS travado) | Wrapper `Limbo.sh` forçava `scaling_governor=performance`, `scaling_max_freq=2000000` (2,0 GHz) e `devfreq/*/governor=performance` mesmo durante a pausa (`STATE_MAIN`), disparando *thermal throttling* no Allwinner A133P; `settings.txt` mantinha backbuffer default `720p` e `use8bitrender = false` em jogo P&B | Alterado `Limbo.sh` para `ondemand` (fallback `schedutil`), mantendo `scaling_max_freq` stock (`1200 MHz`) e `devfreq` dinâmico; em `assets/settings.txt`, definido `backbufferheight = 480` e `use8bitrender = true` (validado no aparelho) | `limbo` · 21/12/2026 |
| Otimização de fluidez e abort fatal em `WARIO_RENDER_PERCENT=70` (`wario-shakeit`, origem `/trimui-otimizar-port`) | `WARIO_RENDER_PERCENT=70` causa abort fatal `[wario-resolution] WARIO_RENDER_PERCENT must be 80 or 100`; `quality=high` (`logic_steps=2`) sobrecarrega CPU (`63.7–91.3 ms/frame`) e `rumble=true` gera overhead de HLE | **Port otimizado via `/trimui-otimizar-port` e finalizado (`/trimui-finalizar`):** mantido `WARIO_RENDER_PERCENT=80`, `NEXTOSSETTINGS.txt` com `quality=auto` (`logic_steps=3`, ~19 draw FPS / ~58 native cycles/s), `UserData/Config.toml` com `rumble = false`, e `zram0` com reset condicional + fallback `zstd/lz4/lzo` no wrapper `Wario Land - Shake It!.sh` (`status=0` validado no TSP) | `wario-shakeit` · 25/12/2026 |
