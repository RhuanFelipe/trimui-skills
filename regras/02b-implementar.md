# Passo 3 — `/implementar` (Aplicação de Melhorias no Port)

> **Importante:** Este passo ocorre **após `/analisar`** e **antes de `/testar`**, lendo e aplicando diretamente nos arquivos do port em `D:\` (`D:\Roms\PORTS\`, `D:\Data\ports\`, `D:\Imgs\PORTS\`).

## O que Implementar

Aplicar **todas as melhorias técnicas cabíveis** para o jogo rodar no Trimui Smart Pro (com base em `TrimuiSmartPro.md` e no diagnóstico do `/analisar`):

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
   - Garantir `SDL_GAMECONTROLLERCONFIG_FILE` apontando para `Apps/PortMaster/PortMaster/gamecontrollerdb.txt` (ou local) e mapeamento padrão no `NEXTOSCONTROLLERS.gptk` (sem botões duplicados).
   - Conferir scripts em `LF` sem BOM, compatíveis com POSIX `sh` (BusyBox), e capa `848x1229` em `Imgs/PORTS/` com a legenda padrão.

## Registro Obrigatório

- Registrar todas as melhorias aplicadas em `CHANGELOG.md` e atualizar `PORT_STATE.json`.
- Apresentar um resumo objetivo do que foi implementado e orientar seguir para `/testar`.
