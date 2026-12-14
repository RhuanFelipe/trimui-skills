# Passo 2 — `/analisar` (Auditoria Completa do Port)

> **Importante:** A análise **não deve modificar nenhum arquivo**. O objetivo é somente inspecionar e apresentar um diagnóstico.

## O que Verificar

### Estrutura de arquivos
- Se todos os arquivos necessários estão presentes e se existem arquivos ausentes.
- Se a estrutura de pastas (`Roms/PORTS`, `Data/ports/<id>`, `Imgs/PORTS`) e os caminhos estão corretos.
- Se existem arquivos duplicados ou desnecessários.

### Executáveis e dependências
- Se o executável principal e as bibliotecas necessárias estão disponíveis.
- Se existem dependências externas e se as versões (`GLIBC_*`, arquitetura `aarch64`/`armhf`) são compatíveis (usar `tsp_elfinfo.py` ou `readelf`).

### Configurações
- Se os scripts de inicialização (`LF`, sem BOM, POSIX `sh`) e arquivos de configuração estão presentes e corretos.
- Se os caminhos dos scripts correspondem à estrutura real e às permissões necessárias.
- Se as configurações estão adequadas ao Trimui (`Emus/PORTS/launch.sh`, `LD_LIBRARY_PATH`, resolução `1280x720`, controles).

### Compatibilidade e Classificação de Origem (Obrigatório)
- Possíveis incompatibilidades com o sistema, arquitetura, resolução/proporção de tela, controles e desempenho.
- **Identificar explicitamente dois pontos críticos de origem:**
  1. **É Pocket Native?** (ex.: wrapper/recompilação fechada vinda de ecossistema Pocket ou handhelds 4:3, com hooks proprietários de display/blit ou pacotes travados por SHA-256).
  2. **É adaptável/adaptado de Android?** (ex.: biblioteca nativa `.so` de APK em `native/`/`gamedata/`, símbolos `JNI_OnLoad` / `Java_*` / `GooglePlay` / `Touch Mobile`, texturas ETC2/ASTC em `.ktx`, host/linker customizado como `runtime/ld-linux-aarch64.so.1`).
- **Alerta de alta dificuldade:** Sempre que o port for **Pocket Native**, **adaptado de Android** ou combinar os dois, avisar já na análise que esses dois tipos têm **alta dificuldade e baixo índice de funcionamento direto no Trimui Smart Pro** (conflitos com GPU PowerVR GE8300, ETC2 não múltiplo de 4, resolução 4:3 forçada, loader customizado e alto consumo de RAM/VRAM com assets mobile).

## Relatório Obrigatório

Apresentar separado em:
1. Arquivos encontrados.
2. Arquivos ausentes.
3. Dependências identificadas.
4. Problemas encontrados.
5. Possíveis incompatibilidades (incluindo explicitamente se é **Pocket Native** e/ou **Adaptado de Android**, e a explicação da dificuldade).
6. Riscos identificados.
7. Recomendações.
8. **Status de aprovação e Percentual de Acerto (`0%` a `100%`):**
   - Calcular o **Percentual de Acerto / Compatibilidade Estimada** somando os 4 blocos verificados (comparando com `TrimuiSmartPro.md`, ports já validados e `historico_falhas/`):
     - Estrutura de pastas e arquivos (`Roms/PORTS`, `Data/ports/<id>`, `Imgs/PORTS`): **até 20%**
     - Executáveis, arquitetura, `GLIBC <= 2.28` e bibliotecas (`DT_NEEDED`): **até 30%**
     - Scripts (`LF`, sem BOM, POSIX `sh`), `LD_LIBRARY_PATH` e backend gráfico (`EGL/GLES` vs `GL4ES`): **até 25%**
     - Configurações, controles, resolução `1280x720` e ausência de padrões de erro/bugs conhecidos: **até 25%**
   - **Desconto obrigatório para Pocket Native / Adaptado de Android:** se o port for **Pocket Native** ou **Adaptado de Android**, reduzir bastante a pontuação já na análise inicial — descontar **-20% a -25%** no bloco de riscos/compatibilidade (e **-10% a -15%** adicionais no bloco gráfico/binários caso combine loader Android + wrapper 4:3 ou ETC2/GLES PowerVR arriscado), de modo que mesmo com pastas completas o percentual inicial já reflita a baixa chance de funcionar de primeira (tipicamente **40% a 60%** ou menos), evitando que o usuário perca tempo.
   - Exibir o percentual obtido (ex.: `100%`, `75%`, `40%`), o detalhamento do que descontou pontos (ex.: biblioteca faltando, ajuste de wrapper, risco conhecido) e **exatamente o que falta fazer/baixar para atingir 100%** (lembrando que 100% na auditoria ainda requer teste físico no Trimui).
   - `APROVADO`: estrutura aparentemente completa.
   - `APROVADO COM RESSALVAS`: existem pontos que precisam de atenção.
   - `REPROVADO`: existem problemas que impedem o prosseguimento.
