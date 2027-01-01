# Passo 3 — `/trimui-implementar` (Aplicação de Melhorias no Port)

> **Importante:** Este passo ocorre **após `/trimui-analisar`** e **antes de `/trimui-testar`**, lendo e aplicando diretamente nos arquivos do port em `D:\` (`D:\Roms\PORTS\`, `D:\Data\ports\`, `D:\Imgs\PORTS\`).

## O que Implementar

Aplicar **todas as melhorias técnicas cabíveis** para o jogo rodar no Trimui Smart Pro (com base em `TrimuiSmartPro.md` e no diagnóstico do `/trimui-analisar`):

0. **Dependências Faltantes, Downloads e Adaptação via Docker (conforme `/trimui-analisar`):**
   - Baixar e instalar todos os arquivos, runtimes e bibliotecas faltantes identificados no `/trimui-analisar` (**prioridade 1:** fontes oficiais; **prioridade 2:** alternativa confiável ou versão mais próxima possível do oficial).
   - Se for necessário compilar/adaptar alguma biblioteca ou runtime via **Docker** (ex.: `box64` / `.so` travado em `GLIBC <= 2.28`), **confirmar/avisar o usuário antes** para que ele suba o Docker, realizar a compilação, validar com `tsp_elfinfo.py` e instalar no port.

1. **Desempenho, Clock e Memória (obrigatório para todos os ports):**
   - Configurar `scaling_governor=performance`, desbloquear `scaling_max_freq` (até `2000 MHz` / fallback `1800 MHz` via `scaling_available_frequencies`) e definir `governor=performance` em todos os `/sys/class/devfreq/*/governor` graváveis, restaurando os valores originais ao sair (`tsp_cleanup`).
   - Habilitar `zram` (`512M`, `lz4`) quando `MemTotal < 1572864` kB e sem swap ativo, com `swapoff`/reset ao sair.
   - Em ports `box64`, aplicar flags seguras de Dynarec (`BIGBLOCK=1`, `CALLRET=0`, `FASTNAN=1`, `FASTROUND=1`, `SAFEFLAGS=0`, `X87DOUBLE=0`).

2. **Vídeo, Imagem e Nitidez:**
   - Garantir saída `1280x720` (`16:9`, HD/720p — `W=1280`, `H=720`), `video.aspect=auto` e `LIBGL_FB_TEX_SCALE` em `1.0` (sem borrão desnecessário). Todos os jogos devem seguir essa configuração de tela; se o jogo não puder preencher `1280x720` (`16:9`), adicionar um **background estilizado gamer** (bezel/moldura) para nunca deixar o fundo preto.
   - Em ports OpenGL ES nativo: limpar variáveis conflitantes de `Emus/PORTS/launch.sh` (`LIBGL_*`, `MESA_*`, `SDL_VIDEODRIVER`, `LD_PRELOAD`) e configurar `LD_LIBRARY_PATH="/usr/trimui/lib:/usr/lib"`, `SDL_VIDEO_GL_DRIVER="libGLESv2.so"` e `SDL_OPENGL_ES_DRIVER=1`.
   - Em ports `gl4es`: garantir `LIBGL_FB=2` e, quando aplicável, otimizar alocações `GL_RGB` → `GL_RGBA` e reduzir taps redundantes em shaders pesados.
   - **Tela de carregamento obrigatória em todos os ports (`sdl2imgshow`):** incluir sempre no wrapper `Roms/PORTS/<Nome>.sh`, antes do `unset` de ambiente, o bloco padrão com `$SDROOT/System/bin/sdl2imgshow -i "$SPLASH_BG" -f "$SPLASH_FONT" -s 36 -c "0,0,0" -t "Carregando <Nome>..."` (`SPLASH_BG="$SDROOT/System/resources/background.png"`, `SPLASH_FONT="$SDROOT/System/resources/DejaVuSans.ttf"`), `sleep 2` e `kill`/`wait`.

3. **Controles, Áudio e Acabamento:**
   - **Detectar origem (Android vs PC) e adaptar controles para o Trimui Smart Pro:** verificar sempre se o port é **adaptado de Android** (ex.: `.so` NDK / `.obb` / shim touch-screen) ou **PC/console**:
     - Se for **Android:** adaptar os controles touch/gestos para os botões físicos do Trimui Smart Pro (mapear D-Pad / Analógico Esquerdo para gestos de deslize `Swipe` quando o jogo exigir toque/arrasto, manter Analógico Direito + `R2`/`R3` para cursor e toque/arrasto em menus, e `A/B/X/Y/L1/R1/START/SELECT`, com `SELECT + START` para sair).
     - Se for **PC/console:** garantir `SDL_GAMECONTROLLERCONFIG_FILE` apontando para `Apps/PortMaster/PortMaster/gamecontrollerdb.txt` (ou local) e mapeamento padrão no `NEXTOSCONTROLLERS.gptk` (sem botões duplicados).
   - Conferir scripts em `LF` sem BOM, compatíveis com POSIX `sh` (BusyBox), e capa `848x1229` em `Imgs/PORTS/` com a legenda padrão.
   - **Cache/Lista de Ports (`<SD>:\Roms\PORTS\PORTS_cache7.db`):** sempre que `<SD>:\` (`D:\` ou `E:\`) estiver montado e `PORTS_cache7.db` existir, consultar **quantos jogos existem** na tabela `PORTS_roms`, inserir/atualizar a entrada do port implementado (`/mnt/SDCARD/Emus/PORTS/../../Roms/PORTS/<Nome>.sh` e `/mnt/SDCARD/Emus/PORTS/../../Imgs/PORTS/<Nome>.png`) caso ainda não conste, validar `PRAGMA integrity_check = ok` e informar a nova contagem total de jogos no cache.

4. **Ports futuros exclusivamente ARM32 (`armhf`) — Runtime `muGL`:**
   - Aplicar **somente** quando o executável Linux real for confirmado como **ELF 32-bit ARM (`armhf`)** (`file` / `readelf -h`) e compatível com `System/mugl/run.sh`.
   - Inspecionar backend gráfico real (`readelf -d`), consultar e reutilizar os arquivos/libs/referências em `C:\Rhuan\ports\aprendizado\aprender-mugl`, isolar bibliotecas privadas ARM32 em pasta do port (`MUGL_PORT_LIBS`, ex.: `host-libs/`), gerar `mugl-launch.sh` via `mugl-port.sh setup` e preservar preparação, controles (`unset SDL_GAMECONTROLLERCONFIG` se `> 65536` bytes) e saves no lançador original (detalhes na seção `6.3` de `TrimuiSmartPro.md`).

## Registro Obrigatório

- Registrar todas as melhorias aplicadas em `CHANGELOG.md` e atualizar `PORT_STATE.json`.
- **Recalcular Percentual de Acerto e Resumo Final obrigatório:** após concluir todas as adaptações no port, refazer o cálculo do **Percentual de Acerto (`0%` a `100%`)** nos 4 blocos (estrutura `20%`, binários/libs `30%`, scripts/vídeo `25%`, configs/riscos `25%`, comparando com o resultado anterior do `/trimui-analisar`), apresentar um resumo objetivo do que foi implementado e encerrar a resposta com um bloco final curto destacando o **Percentual de Acerto total atualizado (`XX%`)**, o status (`APROVADO`, `APROVADO COM RESSALVAS` ou `REPROVADO`) e a orientação para seguir para `/trimui-testar`.

## GameMaker (`data.win`)

Se houver `data.win`/`gmloadernext`, siga `16-gamemaker.md` e monte aqui o port testável: baixar `gmloadernext.aarch64` e o wrapper da mesma versão do GameMaker confirmada no `/trimui-analisar`, instalar as libs aarch64, converter os dados do usuário para `assets/game.droid` (+ audiogroups), gerar `gmloader.json` (`disable_depth`/`disable_rumble`), launcher com malloc thresholds e log em `logs/tsp-launch.log`. Nada de swapfile em exFAT. Ao terminar, a estrutura tem de estar pronta para o `/trimui-testar` no aparelho. Sem `data.win`, ignore.
