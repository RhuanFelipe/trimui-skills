# Passo 2 — `/trimui-analisar` (Auditoria Completa do Port)

> **Importante:** A análise é **somente leitura** (não altera arquivos do port, não baixa e não sobe Docker). Ela avalia o port, tira o **Percentual de Acerto (`0%` a `100%`)**, identifica exatamente o que está faltando e **verifica/avisa no resumo** se é possível resolver baixando arquivos/libs (oficiais ou alternativa mais próxima) e/ou adaptando via **Docker** (para o usuário decidir se sobe o Docker).  
> - **Se tiver como baixar/adaptar:** orientar o usuário a executar **`/trimui-implementar`**, onde será feita toda a instalação e adaptação.  
> - **Se não tiver como baixar/adaptar:** orientar o usuário a escolher entre **`/trimui-desfazer`** ou **`/trimui-pausar-port`**.

## O que Verificar

### Estrutura de arquivos
- Se todos os arquivos necessários estão presentes e se existem arquivos ausentes.
- Se a estrutura de pastas (`Roms/PORTS`, `Data/ports/<id>`, `Imgs/PORTS`) e os caminhos estão corretos.
- Se existem arquivos duplicados ou desnecessários.

### Executáveis, dependências e viabilidade de solução
- Se o executável principal e as bibliotecas necessárias estão disponíveis.
- Se existem dependências externas e se as versões (`GLIBC_*`, arquitetura `aarch64`/`armhf`) são compatíveis (usar `tsp_elfinfo.py` ou `readelf`).
- **Verificação de viabilidade (sem baixar/compilar ainda):** para cada arquivo/lib/runtime ausente ou incompatível (ex.: `box64`, `gl4es.aarch64`, `.so` com `GLIBC > 2.28`), verificar e informar claramente no relatório:
  1. Se **há como baixar** (indicando fonte oficial primeiro, ou alternativa mais próxima caso o oficial não exista);
  2. Se **há como adaptar/compilar via Docker** (ex.: cross-compile em `debian:buster` para `GLIBC <= 2.28`), avisando o usuário para ele decidir se quer subir o Docker na hora de implementar;
  3. Se **não há solução viável** → oferecer claramente `/trimui-desfazer` ou `/trimui-pausar-port`.
  4. Se **há solução viável** → orientar claramente a seguir para **`/trimui-implementar`**.

### Configurações
- Se os scripts de inicialização (`LF`, sem BOM, POSIX `sh`) e arquivos de configuração estão presentes e corretos.
- Se os caminhos dos scripts correspondem à estrutura real e às permissões necessárias.
- Se as configurações estão adequadas ao Trimui (`Emus/PORTS/launch.sh`, `LD_LIBRARY_PATH`, resolução `1280x720`, controles).

### Compatibilidade e Classificação de Origem (Obrigatório)
- **Consulta obrigatória ao histórico de falhas (`../historico_falhas/*.md`):** antes de fechar o diagnóstico e o Percentual de Acerto, consultar sempre os relatórios em `../historico_falhas/` para verificar se a mesma engine/adaptador, padrão de memória (> 1 GB RAM sem `zram0`), driver PowerVR ou flag já falhou em ports anteriores, ajustando a probabilidade estimada e antecipando os ajustes necessários.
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
   - **Bloco final obrigatório (leitura rápida):** manter todas as inconsistências detalhadas nas seções acima, mas **encerrar sempre a resposta** (tanto em `/trimui-analisar` quanto ao concluir uma implementação/ajuste de port) com um resumo final curto e explícito contendo o **Percentual de Acerto total (`XX%`) e o status (`APROVADO`, `APROVADO COM RESSALVAS` ou `REPROVADO`)**, para que o usuário veja o resultado imediatamente sem precisar ler todo o relatório.

## GameMaker (`data.win`)

Se houver `data.win`/`gmloadernext`, siga `16-gamemaker.md`: YYC = REPROVADO; bytecode exige wrapper da mesma versão e checagem de extensões (FMOD/Discord/cURL) no percentual. Sem `data.win`, ignore.
