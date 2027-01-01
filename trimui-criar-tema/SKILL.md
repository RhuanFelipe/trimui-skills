---
name: trimui-criar-tema
description: >-
  Cria um pacote completo de tema personalizado para Trimui Smart Pro / CrossMix: interface,
  fundos por console, ícones circulares limpos sem texto, BootLogo opcional, tipografia open-source
  e trilha bgm.mp3 livre de direitos, empacotando no app Temas Trimui e no modelo de repositório.
  Use com /trimui-criar-tema ou ao pedir "criar tema" / "novo tema trimui".
---

# Trimui — Criar Tema (`/trimui-criar-tema`)

> Os caminhos que começam com `../` partem da pasta desta skill. Antes de agir, leia a seção "Caminhos e configuração local" de `../regras/00-sistema-e-regras.md`.

Siga integralmente as regras de:
- `../regras/00-sistema-e-regras.md`
- `../regras/TrimuiSmartPro.md`

## Objetivo

Criar um **pacote completo de tema** — para **qualquer franquia, jogo, anime, filme, estilo retrô, cyberpunk, minimalista ou estética original** — no **Trimui Smart Pro (CrossMix / Stock OS)**, integrado ao app **`Temas Trimui`**, contendo:
1. **`Themes/<Tema>/`** — skin da UI, tipografia personalizada, cores de navegação, ícones limpos, `preview.png`, `README.md` e música de fundo (`sound/bgm.mp3`).
2. **`Backgrounds/<Tema>/`** — fundos `1280×720` PNG individuais para todos os sistemas em `Emus/` (um personagem/cenário diferente por console).
3. **`Icons/<Tema>/Emus/`** — ícones `300×300` RGBA em medalhão circular (**sem texto** — ver regra crítica abaixo).
4. **BootLogo opcional** — `Apps/BootLogo/Images/<Tema>.bmp` (`1280×720` BMP 24-bit sem compressão, `2.764.854` bytes) + thumbnail correspondente.
5. **Empacotamento sincronizado** — `.zip` completo em `Apps/TemasTrimui/bundled_themes/`, `catalog_local.json` e `github_repo_template/`.

---

## Regras Críticas Aprendidas em Hardware Real (NÃO PULAR)

### 1. Cartão SD (`D:\` ou `E:\`) e isolamento
- Sempre verificar **nos dois discos (`D:\` e `E:\`)** onde estão `Themes\`, `Backgrounds\`, `Icons\`, `Emus\` e `Apps\TemasTrimui\`.
- Nunca usar apóstrofos (`'`) nem caracteres problemáticos no nome da pasta do tema (ex.: usar `Nome do Tema - Edicao`, sem apóstrofos).
- Preservar backups (`bg.png.bak` em `Best/`) e nunca alterar outros temas ou apps existentes.

### 2. Navegação no topo (`config.json` + `main-nav-sel-*.png`)
**Confirmado em fotos reais no Trimui Smart Pro:**
- O `MainUI` desenha **`main-nav-sel-left.png` / `mid.png` / `right.png` por cima do texto**. Preenchimento opaco tampa a palavra; preenchimento translúcido gera *fade*.
  - **Padrão obrigatório:** manter **`main-nav-sel-mid.png`** sempre **100% transparente** (`alpha = 0`), para nunca cobrir o texto da aba. Usar **tamanho nativo `30×70` RGBA** (fundo transparente) com ícone da franquia em **`18px`** e `nav_font1`/`nav_font2` em **`19`** no `config.json`:
    - **Padrão inicial (lado esquerdo):** ícone em **`main-nav-sel-left.png`** ancorado em `x = 2` (ex.: Assassin's Creed = adaga), com `mid` e `right` 100% transparentes.
    - **Troca automática para o lado direito:** sempre que o usuário relatar que o ícone superior não ficou bom, ficou estranho, colado ou muito à esquerda, **mudar imediatamente** para **`main-nav-sel-right.png`** ancorado à direita (`x = 12..29`, deixando `12px` transparentes à esquerda), com `left` e `mid` 100% transparentes (ou remover o ícone deixando os 3 arquivos 100% transparentes se o usuário preferir sem ícone).
- **Ordem real das cores em `config.json` (escolher SEMPRE a cor de assinatura do tema pedido — NUNCA copiar o amarelo de outro tema!):**
  - `nav_color1` = abas **NÃO selecionadas** (cor neutra de leitura, ex.: branco `#FFFFFFFF` ou creme `#FFFFF8E7`).
  - `nav_color2` / `nav_color3` / `highlight_color1` = aba **selecionada** — **deve obrigatoriamente usar a cor principal/identidade da franquia ou personagem** (ex.: **Mario = vermelho `#FFFF3B30`**, **Sonic = azul `#FF1E90FF`**, **Zelda = verde `#FF2ECC71`**, **Assassin's Creed = dourado `#FFFFD54A`**).
  - `content_color2` = **`#00FFFFFF`** (transparente com base branca — evita caixa escura **e** evita texto preto em rótulos como `PORTS` caso algum widget ignore o canal alpha).
- **Ícone `skin/ic-game.png` (`80×80`):** a base do `Epic Noir` traz um quadrado preto sólido (`RGB(9,9,9)` 100% opaco) que gera um "quadradinho preto ao lado do nome do jogo". **Sempre substituir** por um emblema transparente do tema.

### 3. Limitação do `MainUI` vs telas com fundo individual
- **`Favoritos`, `Recentes`, `Apps`, `Configurações` (e parte externa de `Selecionados`):** o binário fechado **`MainUI`** da Trimui lê **um único `skin/bg.png`** para todas essas abas juntas. Não existe `bg-apps.png` / `bg-recents.png` no firmware.
  - **Solução padrão:** criar em `skin/bg.png` um **mosaico panorâmico** reunindo vários personagens/eras do jogo (escurecido para leitura nítida dos textos).
- **`Jogos` (`Emus/<SYS>/config.json`):** cada sistema lê `"background"` e `"icon"` individuais. Sempre cobrir todos os sistemas presentes em `Emus/` (incluindo `DAPHNE`, `LOWRESNX`, `MUSIC`, `_BootLogo`, `_Scraper`, `_SystemTools`).
- **`Selecionados` (`Best/<Colecao>/bg.png`):** incluir um **`Themes/<Tema>/best-bg.png`** (`1280×720`) dedicado (personagem/cena diferente de `skin/bg.png`). O app `Temas Trimui` aplica esse arquivo automaticamente em `Best/<Colecao>/bg.png` mantendo backup em `bg.png.bak`.
- **Popup de desligar/confirmar (`skin/pop-bg.png`, `904×544` RGBA):** o Trimui não possui PNG de shutdown separado em `System/` — ele usa `pop-bg.png`. **Sempre customizar** com borda dupla na cor da franquia, marca d'água sutil e emblema no topo.
- **Aba `Configurações` e barras de jogo selecionado:** **sempre recolorir** `ic-wifi`, `ic-bluetooth`, `ic-hotspot`, `ic-display`, `ic-volume`, `ic-theme`, `ic-system`, `ic-keymap`, `sw-on`, `bg-button-01/02-selected` e `btn-bg-f` para a cor de assinatura do tema (para não ficarem iguais entre temas). Nas barras `list-item-*-bg-f.png` e `bg-list-long-a.png`, aplicar borda na cor da franquia + ícone pequeno e sutil na borda direita.
- **`BootLogo`:** gerar o `.bmp` `1280×720` 24-bit (`2.764.854` bytes) em `Apps/BootLogo/Images/<Tema>.bmp` + thumbnail `300×50` em `Thumbnails/`, sem sobrescrever o boot ativo automaticamente.

### 4. Ícones de console (`Icons/<Tema>/Emus/*.png`)
- Tamanho padrão: **`300×300` RGBA** com fundo transparente fora do formato do ícone.
- **Borda branca padrão ao redor da forma geométrica:** adotar **sempre uma borda branca limpa (~4–5px)** contornando a forma geométrica do ícone (circular, cogumelo, rupia/hexágono, etc.) — **sem** bordas coloridas extras (amarela, vermelha, verde, etc.), salvo quando o usuário pedir explicitamente um elemento específico (como o anel dourado do Sonic).
- **OBRIGATÓRIO desenhar o nome do emulador/console no topo interno do ícone apenas com texto branco e contorno preto (SEM retângulo preto por padrão):**
  - **Padrão principal (1ª opção — obrigatório sempre):** **NÃO** desenhar retângulo/faixa preta atrás do texto. Estampar diretamente o nome do emulador/console na **parte superior interna do ícone** (`y ≈ 57`) com **texto branco (`#FFFFFFFF`) e borda/contorno preto espesso (`stroke_width=3, stroke_fill=(0,0,0,255)`)** — e reforçar `"shadow_color1": "#FF000000"` no `config.json` para destacar também os rótulos nativos que o `MainUI` desenha abaixo do ícone (ex.: `PSP`, `17 jogos`). *(Observação: no binário fechado `MainUI`, o texto inferior é renderizado pelo firmware usando apenas `shadow_color1`, não pela imagem do ícone.)*
  - **Opção secundária (2ª opção — usar SOMENTE quando o usuário pedir explicitamente):** faixa/retângulo escuro translúcido na parte superior interna (`y = 38..76`) atrás do texto branco com contorno preto.
- **Cobrir todos os sistemas incluindo `XBOX`:** garantir que `XBOX.png` e todos os sistemas em `Emus/` tenham tanto fundo (`backgrounds`) quanto ícone (`icons`) mapeados no `asset_map.json`.
- **PROIBIDO artes base repetidas lado a lado ou entre sistemas visíveis:**
  - Sempre identificar os sistemas **visíveis com ROMs** (`Roms/<SYS>` não vazio) e garantir que **nenhum sistema visível** (ex.: `FC`, `SFC`, `NDS`, `GBA`, `N64`, `PS`, `PSP`, `DC`, `SCUMMVM`, etc.) compartilhe o mesmo desenho/item/personagem de ícone ou fundo (`100%` únicos entre todos os sistemas visíveis).
  - Nos sistemas ocultos restantes, distribuir em rotação estrita (`idx % N`) sobre as chaves ordenadas antes de estampar o nome, garantindo **`0` duplicatas adjacentes** (nunca fixar a mesma arte em famílias vizinhas como `ATARI2600/5200/7800`, `GB/GBC/GBA`, `PCE/PCECD/PCFX`) e validando por *hash* perceptual (`dHash` do miolo do medalhão) que não existam desenhos iguais ou quase iguais em sequência.
- **REGRA DE VARIEDADE E ORIGEM DAS IMAGENS (OBRIGATÓRIA — PROIBIDO RECORTAR OU GERAR EM IA):**
  - **Prioridade absoluta a artes oficiais originais:** buscar **artes/renders oficiais da franquia** (wikis oficiais, acervos verificados, capas/renders promocionais). **Fazer de tudo para NÃO gerar personagens ou artes em IA**, mantendo o tema o mais original e fiel possível à obra.
  - **Backgrounds com arte conceitual/cenário oficial atrás:** todo fundo `1280×720` em `Backgrounds/<Tema>/` deve ter **uma arte conceitual, paisagem ou cenário oficial do jogo ao fundo** (nunca fundo liso/vazio atrás do personagem), com os personagens principais, secundários ou vilões em destaque à direita e vinheta/escurecimento suave à esquerda para leitura nítida da lista.
  - **NUNCA recortar pedaços de outras imagens:** é **proibido** recortar fragmentos de fundos, banners ou cenas já usadas para simular um ícone novo. Se não encontrar um render específico do personagem, buscar **outra arte oficial distinta daquele personagem**.
  - **Protagonistas → Secundários, Antagonistas e Vilões:** além dos protagonistas/personagens principais, buscar obrigatoriamente **personagens secundários, antagonistas, vilões, chefes e itens/armas icônicos da mesma franquia** para garantir quantidade suficiente de artes únicas (mínimo igual ou superior ao total de sistemas visíveis com ROMs, ex.: `28+`–`36+` artes distintas) sem jamais repetir desenho nos ícones dos portáteis, mantendo sincronia 1-para-1 entre cada ícone e seu fundo em `Backgrounds/`.

### 5. Tipografia personalizada (`font` / `fontascii`)
- Sempre buscar e aplicar a **fonte `.ttf` livre / open-source mais próxima possível da tipografia original da franquia** (ex.: serifada medieval/fantasia estilo Zelda = `Cormorant Garamond Bold` / `Almendra Bold`; serifada monumental = `Cinzel`; display condensada = `Oswald Bold`; pixel/arcade retrô = `Concert One` / `Press Start 2P`) — nunca distribuir fontes proprietárias sem licença do usuário.
- Testar acentuação em português (`ç`, `ã`, `é`, `ó`, `ú`, `õ`) com `PIL.ImageFont.truetype`.
- Ajustar `fontsize` levemente se a fonte escolhida for mais larga que `Acre.ttf` para não cortar rótulos na barra superior.
- Declarar `"font"` e `"fontascii"` com o mesmo arquivo `.ttf` na raiz do tema.

### 6. Trilha sonora de fundo (`sound/bgm.mp3`)
- O Trimui toca automaticamente **`sound/bgm.mp3`** quando o tema está ativo.
- **Seleção obrigatória com 5 opções para o usuário:**
  - Sempre priorizar **músicas oficiais do tema**; caso haja bloqueio de direitos autorais ou indisponibilidade, usar **músicas adaptadas / arranjos feitos por fãs** (ou faixas livres fiéis ao clima da franquia).
  - **Antes de aplicar a música no tema, apresentar 5 opções ao usuário** (via `ask_question` ou lista numerada com título/estilo/referência) para que **ele escolha qual música será aplicada**.
- Confirmar que o arquivo é um **MP3 válido** (cabeçalho `ID3` ou sync frame MPEG, nunca WAV renomeado).
- **Encoding obrigatório para o Trimui Smart Pro (confirmado em hardware):** sempre reencodar via FFmpeg para **`44100 Hz` (`sr_idx=0`), `128 kbps CBR`, estéreo, `ID3v2.3` (`-id3v2_version 3 -write_xing 0`)** e loudness normalizado (`-af loudnorm=I=-16:TP=-1.5:LRA=11`). Arquivos em **`48 kHz`** ou **`ID3v2.4`** ficam **distorcidos/bugados** no `MainUI`.
- Preferir faixas com **volume médio consistente** (evitar intros longas muito baixas que parecem mudas no alto-falante do TSP) e sempre registrar o crédito/licença no `README.md` do tema.

### 7. Integração com o app `Temas Trimui` (sincronização e integridade)
- **Sempre reempacotar o `.zip` completo** (`Themes/` + `Backgrounds/` + `Icons/`) e atualizar `catalog_local.json` + `github_repo_template/catalog.json` sempre que editar qualquer arquivo do tema — nunca alterar só a pasta viva `Themes/<Tema>/`, senão ao clicar em **Atualizar / Baixar novamente** o app sobrescreve tudo com a versão antiga.
- **`local_zip`, `local_preview` e cache em `catalog_local.json`:** todo tema empacotado em `bundled_themes/` **deve obrigatoriamente** ter `"local_zip": "bundled_themes/<id>.zip"` e `"local_preview": "bundled_previews/<id>.png"` no `catalog_local.json` (senão o app falha offline com `Name or service not known` ao tentar baixar do GitHub), além de remover qualquer `catalog_cache.json` antigo do cartão SD após atualizar o catálogo.
- **Ordem do catálogo (mais recente primeiro):** ao criar ou atualizar um tema, **sempre colocá-lo em 1º lugar (índice `0`)** em `catalog_local.json` e `catalog.json` para que apareça imediatamente destacado como **`★ RECENTE`** na tela inicial do app **Zordon Temas**.
- **GitHub Releases para contagem de downloads:** publicar os `.zip` em **GitHub Releases** (quando o usuário solicitar o envio ao Git) para que a API do GitHub (`download_count`) contabilize automaticamente quantos downloads cada tema teve na comunidade.
- **Lojinha (`Zordon Temas`):** os cards do catálogo exibem apenas o botão único **`Detalhes`** (com o total de downloads no card e na tela de Detalhes), concentrando todas as informações e ações (`[A] Ativar/Desativar`, `[X] Reinstalar`, `[Y] Remover`) na tela de Detalhes.
- Ao baixar/instalar/ativar, o app deve:
  - Aplicar automaticamente **`MainUI`** (`/usr/trimui/bin/systemval "theme" "/mnt/SDCARD/Themes/<Tema>/"`), **`best-bg.png`** em `Best/`, **`Backgrounds/`** e **`Icons/`** em `Emus/*/config.json` + `System/etc/crossmix.json` + registrar script em `Apps/SystemTools/Menu/ADVANCED SETTINGS##BACKGROUNDS (value)/`.
  - Oferecer **`[A] Ativar tema`** (troca instantânea em 1 clique entre temas já baixados), **`[A] Desativar tema`** (restaura `CrossMix - OS` / `Default` e `bg.png.bak` sem desinstalar) e **`[Y] Remover`** (salva e restaura `previous_backgrounds` e `previous_icons` do `.temas_trimui_meta.json`).
  - Só exibir o selo **`ATIVO`** quando **tanto o `MainUI` (`/mnt/UDISK/system.json`) quanto o `crossmix.json`** apontarem para o mesmo tema.
- **Verificação obrigatória de cópia:** após copiar o `.zip` para o cartão SD, calcular e comparar o **`SHA-256`** do arquivo no cartão com o campo `sha256` em `catalog_local.json` (`MATCH: True`). Se o cartão desconectar durante a cópia, o app acusará arquivo corrompido.
- **Empacotamento compacto SEM perda de qualidade (`asset_map.json` + compressão lossless máxima):** todo tema deve usar o menor tamanho possível **preservando 100% da qualidade visual original**:
  - Guardar apenas as artes base únicas em `base_backgrounds/` e `base_icons/`, nunca duplicando 110+ cópias dentro do `.zip`, e mapear tudo via `asset_map.json` (o app `Temas Trimui` expande automaticamente via `shutil.copy2`).
  - **PROIBIDO quantizar para 256 cores / aplicar dithering** nos fundos ou ícones — manter sempre **PNG 24-bit/32-bit lossless** (`optimize=True`). Se não der para reduzir mais sem perder qualidade, manter o tamanho original.
  - Compactar o `.zip` final com **`ZIP_DEFLATED, compresslevel=9`**, validando sempre `testzip() is None` e o **`SHA-256`** final.
- **GitHub:** com `asset_map.json` e `compresslevel=9` lossless, publicar os `.zip` em **GitHub Releases** (um arquivo por vez com retry).
- **Regra de publicação no Git (obrigatória):** **NUNCA** executar `git commit` / `git push` ou subir atualizações para o GitHub automaticamente ao criar ou atualizar um tema. Atualizar apenas os arquivos locais / cartão SD (`bundled_themes/`, `catalog_local.json`, `github_repo_template/`) e **só subir para o Git quando o usuário pedir explicitamente**.
- **Segurança no `PySDL2`:** limpar `text_cache` e `preview_cache` antes de encerrar e usar `os._exit(0)` após `evdev.close()` para evitar `Segmentation fault` no GC ao fechar o app no Trimui.

---

## Procedimento

1. **Identificar o tema pedido** (qualquer jogo, anime, filme, série ou estilo visual — ex.: `/trimui-criar-tema God of War`, `/trimui-criar-tema Cyberpunk Neon`, `/trimui-criar-tema Studio Ghibli`) e confirmar a unidade do cartão SD (`D:\` ou `E:\`).
2. **Definir a identidade visual própria, perguntar o formato dos ícones e apresentar 5 opções de música:** paleta de cores, fonte `.ttf` livre compatível, pool amplo de **artes oficiais** (protagonistas + personagens secundários + antagonistas/vilões + itens/armas icônicos da franquia, sem recortar pedaços de outras imagens e evitando IA), **perguntar via `ask_question` em qual formato o usuário deseja gerar os ícones** (ex.: `Medalhão circular (Recommended)`, `Triangular`, `Hexagonal`, `Quadrado arredondado` — permitindo também resposta livre no campo *Outro*) e **apresentar 5 opções de trilha sonora** (oficiais do tema ou adaptadas por fãs) para o usuário escolher antes de aplicar `sound/bgm.mp3`. Não reutilizar assets, cores, fontes ou músicas de temas anteriores.
3. **Obter os assets oficiais** (sempre priorizando renders/artes oficiais verificados com resolução mínima adequada e **sem geração por IA**):
   - Artes `16:9` com composição à direita e espaço escuro à esquerda para legibilidade da lista.
   - `skin/bg.png` panorâmico em mosaico para as abas compartilhadas do `MainUI`.
   - Todos os `Backgrounds/<Tema>/<SYS>.png` (`1280×720` RGB PNG).
   - Todos os `Icons/<Tema>/Emus/<SYS>.png` (`300×300` RGBA no formato escolhido pelo usuário).
   - `preview.png` (`512×288`) e `previews/<id>.jpg`.
   - `skin/ic-game.png` transparente e `skin/main-nav-sel-*.png` transparentes.
   - `Best/<Colecao>/bg.png` (com backup `bg.png.bak`) e `BootLogo` `.bmp` opcional.
4. **Montar `config.json` e `README.md`** com fonte `.ttf`, cores validadas (`nav_color1` inativo, `nav_color2` selecionado, `content_color2` transparente) e créditos (`Desenvolvido por Rhuan Felipe | ig: @rhuanfelipee` + atribuição CC-BY da música se aplicável).
5. **Empacotar o `.zip` versionado** (`Themes/` + `Backgrounds/` + `Icons/`), atualizar `catalog_local.json` e `github_repo_template/` com `size_mb`, `sha256` e `notes`.
6. **Copiar para o cartão SD** (pasta viva + `bundled_themes/<id>.zip` + `catalog_local.json`), conferir o **`SHA-256`** diretamente no cartão (`MATCH: True`) e lembrar o usuário de ejetar com segurança e testar no Trimui.
