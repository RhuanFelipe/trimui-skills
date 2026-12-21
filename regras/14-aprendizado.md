# Passo 15 — `/trimui-aprendizado` (Absorção de Novos Conhecimentos para Ports)

> **Escopo:** Este comando é executado sob demanda quando o usuário coloca novos materiais de referência (deszipados) em `C:\Rhuan\ports\aprendizado` para ensinar novas técnicas ao sistema de portabilidade do Trimui Smart Pro.

## Pasta de Origem

- **Pasta oficial de aprendizado:** `C:\Rhuan\ports\aprendizado`
- Pode conter qualquer tipo de material técnico já extraído: `README.md`, `.txt`, guias, scripts `.sh`, códigos-fonte (`.c`, `.h`, `.py`), configurações (`.cfg`, `.ini`, `.json`, `.toml`), shaders, bibliotecas (`.so`) ou pacotes de exemplo.

## Regras Obrigatórias

1. **Somente leitura antes da aprovação:** Durante a fase de análise, **não modifique** `TrimuiSmartPro.md`, `02b-implementar.md`, `13-otimizar-port.md` nem nenhum arquivo do sistema de skills ou de `D:\` / `E:\`.
2. **Não executar binários desconhecidos:** Analise scripts, códigos e textos por leitura; para binários ou `.so`, use apenas inspeção estática (`file`, `readelf`, strings/cabeçalhos quando necessário), sem executar nada no host.
3. **Relatório + aprovação obrigatória:** Sempre apresente o **Relatório de Aprendizado** antes de gravar qualquer conhecimento novo e aguarde aprovação explícita via `ask_question`.
4. **Unificação sem perda:** Ao aplicar após a aprovação, **nunca apague nem sobrescreva regras anteriores**. Integre e unifique o conhecimento novo nos locais corretos, evitando duplicações ou contradições com o hardware do Trimui Smart Pro (TG5040 / Allwinner A133P / PowerVR GE8300 / `aarch64` / Kernel `4.9.191` / BusyBox `sh`).
5. **Execução única por lote:** Este comando lê o conteúdo atual de `C:\Rhuan\ports\aprendizado`, consolida no projeto após aprovação e não deve ficar reprocessando o mesmo material automaticamente.

## Fluxo de Execução

### 1. Verificar e mapear `C:\Rhuan\ports\aprendizado`
- Listar todas as pastas e arquivos na raiz de `C:\Rhuan\ports\aprendizado`.
- Se a pasta estiver vazia, informar ao usuário que não há arquivos novos para aprender e encerrar sem alterar nada.
- Se houver conteúdo, apresentar a listagem via `ask_question` para o usuário selecionar qual pasta/aprendizado deseja analisar (ou todos).

### 2. Ler e extrair conhecimento técnico
- Priorizar arquivos explicativos (`README*`, `LEIA-ME*`, `*.md`, `*.txt`, notas) para entender o contexto e o propósito do material.
- Inspecionar scripts, configs, shaders, códigos-fonte e bibliotecas relacionadas para extrair:
  - **O que é** a técnica, biblioteca, ajuste gráfico/fotográfico, flag de desempenho ou correção.
  - **Como funciona** na prática (variáveis de ambiente, parâmetros, flags, patches, bibliotecas, shaders, estrutura de arquivos).
  - **Quando usar** (qual engine, arquitetura, sintoma ou cenário de port se beneficia).
  - **Cuidados e compatibilidade com o Trimui Smart Pro** (verificar impacto em `aarch64`, `GLIBC <= 2.28/2.31`, PowerVR GLES/GL4ES, `1280x720`, 1 GB RAM, BusyBox `sh`, `LF` sem BOM, `sdl2imgshow`).

### 3. Confrontar com a base atual e mapear destino
- Verificar `TrimuiSmartPro.md`, `02b-implementar.md` e `13-otimizar-port.md` para checar se o aprendizado:
  - Complementa uma regra já existente;
  - Adiciona uma nova opção de melhoria de desempenho, vídeo/gráfico, áudio, controles ou compatibilidade;
  - Registra um novo erro conhecido e sua solução padrão.

### 4. Emitir o Relatório de Aprendizado e pedir aprovação
Apresentar um relatório objetivo contendo:
- **Arquivos analisados:** lista resumida do que foi lido em `C:\Rhuan\ports\aprendizado`.
- **O que foi aprendido:** resumo técnico organizado por categoria (ex.: Gráfico/Fotográfico, Desempenho/FPS/Memória, Bibliotecas/Runtime, Scripts/Compatibilidade).
- **Onde será aplicado no processo:** quais arquivos serão atualizados (`TrimuiSmartPro.md`, `02b-implementar.md`, `13-otimizar-port.md`, etc.) e o que exatamente será adicionado em cada um.
- **Alertas de compatibilidade (se houver):** pontos que precisam de adaptação ou validação no aparelho.

Em seguida, chamar `ask_question` com `is_multi_select: true` listando cada tópico/item aprendido para o usuário selecionar exatamente quais deseja aprovar e integrar nas regras (incluindo opção para cancelar sem alterar nada).

### 5. Integrar após aprovação
Somente se o usuário aprovar:
1. Atualizar os arquivos de regras aprovados (`TrimuiSmartPro.md` e, quando aplicável, `02b-implementar.md` / `13-otimizar-port.md`) mantendo a organização, tabelas e regras existentes intactas.
2. Registrar no histórico de aprendizados (`../historico_aprendizados/REGISTRO.md`, criando o arquivo se não existir) a data, os arquivos analisados em `C:\Rhuan\ports\aprendizado`, um resumo do aprendizado e quais arquivos de regras foram atualizados.
3. Confirmar ao usuário o que foi gravado. Se o lote tiver **apenas** textos/guias já absorvidos, orientar que pode arquivar/limpar de `C:\Rhuan\ports\aprendizado`; se contiver **libs, binários ou scripts reutilizáveis** (como runtimes), alertar explicitamente para **não apagar** e oferecer mover para a pasta de ferramentas das skills ou para uma pasta definitiva no PC antes de liberar `C:\Rhuan\ports\aprendizado`.
