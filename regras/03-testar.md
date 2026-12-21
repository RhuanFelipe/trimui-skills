# Passo 3 — `/trimui-testar` (Análise Preventiva com Base na Skill e Documentação)

> **Importante:** Não afirmar que um teste foi executado no hardware quando apenas realizou análise estática no PC. **Não** aplicar correções automaticamente — aguardar `/trimui-corrigir`.

## O que Verificar

1. Requisitos necessários para executar o port.
2. Compatibilidade com o sistema do Trimui (`TrimuiSmartPro.md`).
3. Bibliotecas e dependências necessárias (`DT_NEEDED`, `dlopen`, `GLIBC <= 2.28`).
4. Configurações dos arquivos.
5. Scripts de inicialização (`bash --posix -n`, simulação de `SDCARD`, `LF` sem BOM).
6. Estrutura de diretórios e permissões de execução.
7. Possíveis problemas de desempenho (1 GB RAM, CPU/GPU, shaders).
8. Compatibilidade de controles (`gamecontrollerdb.txt`, `gptokeyb`, `NEXTOSCONTROLLERS.gptk`).
9. Problemas conhecidos e soluções documentadas em `TrimuiSmartPro.md` / `ERROR_DATABASE.md`.
10. **Lista/Cache de Ports (`D:\Roms\PORTS\`):** com `D:\` montado, verificar e atualizar o arquivo de cache/lista de ports (`PORTS_cache7.db` / `gamelist.xml`, quando presentes) para incluir o novo `<Nome>.sh` e a capa `Imgs/PORTS/<Nome>.png`, evitando que o usuário precise atualizar manualmente a lista no aparelho antes de testar.

## Análise Preventiva

Antecipar possíveis causas de:
- Tela preta ou jogo que não inicia.
- Fechamento inesperado (`SIGILL`, `SIGSEGV`, `GLIBC` ausente, `bionic_mutex_unlock`).
- Bibliotecas ausentes ou conflito `GL4ES` vs `EGL/GLES`.
- Erros de inicialização, resolução/proporção ou controles que não respondem.

## Relatório Obrigatório

Para cada problema identificado (diferenciando **problemas confirmados** de **hipóteses**):
- Nome do possível problema.
- Causa provável.
- Arquivo relacionado.
- Evidência encontrada.
- Solução documentada, quando disponível.
- Procedimento recomendado.
