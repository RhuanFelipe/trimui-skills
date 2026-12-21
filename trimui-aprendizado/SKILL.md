---
name: trimui-aprendizado
description: >-
  Use this skill when the user invokes /trimui-aprendizado or asks to learn new techniques,
  libraries, graphics/performance tweaks, or port instructions from C:\Rhuan\ports\aprendizado
  ("aprendizado", "aprender", "ler pasta de aprendizado"). Reads unzipped files in
  C:\Rhuan\ports\aprendizado, generates an approval report of what was learned, and only
  integrates the approved knowledge into TrimuiSmartPro.md and improvement rules after
  explicit user confirmation.
---

# Trimui — Aprendizado (`/trimui-aprendizado`)

> Os caminhos que começam com `../` partem da pasta desta skill. Antes de agir, leia a seção "Caminhos e configuração local" de `../regras/00-sistema-e-regras.md`.

Siga integralmente as regras de:
- `../regras/00-sistema-e-regras.md`
- `../regras/14-aprendizado.md`
- `../regras/TrimuiSmartPro.md`

## Procedimento

1. **Inspecionar `C:\Rhuan\ports\aprendizado` (somente leitura):**
   - Listar as pastas/arquivos disponíveis em `C:\Rhuan\ports\aprendizado` e usar `ask_question` para o usuário selecionar qual aprendizado quer analisar (se estiver vazio, avisar e encerrar).
   - Ler `README*`, guias, `.md`, `.txt`, scripts, códigos, configs e metadados de bibliotecas do item escolhido para entender como cada recurso funciona.
2. **Analisar e confrontar com o perfil do Trimui Smart Pro:**
   - Avaliar aplicabilidade em desempenho/FPS, gráficos/fotográfico, memória/ZRAM, bibliotecas/runtime, controles, áudio ou scripts (`TrimuiSmartPro.md`, `02b-implementar.md`, `13-otimizar-port.md`).
   - Checar compatibilidade com `aarch64`, Kernel `4.9.191`, `GLIBC <= 2.28/2.31`, PowerVR GE8300 (`libEGL.so`/`libGLESv2.so` ou `gl4es`), `1280x720`, 1 GB RAM e BusyBox `sh`.
3. **Apresentar relatório e listar opções para seleção (`ask_question`):**
   - Mostrar o relatório completo do que foi lido, o que foi aprendido e em quais arquivos de regras/melhorias pretende integrar.
   - Chamar `ask_question` (`is_multi_select: true`) listando cada aprendizado encontrado para o usuário marcar exatamente o que aprova gravar (ou cancelar). **Nunca** gravar alterações nas regras antes da confirmação.
4. **Integrar conhecimento aprovado:**
   - Após aprovação, adicionar o conteúdo de forma unificada em `../regras/TrimuiSmartPro.md` (e `../regras/02b-implementar.md` / `../regras/13-otimizar-port.md` quando aplicável), preservando todo o conteúdo existente.
   - Registrar o lote processado em `../historico_aprendizados/REGISTRO.md` e informar o usuário que a pasta `C:\Rhuan\ports\aprendizado` já pode ser esvaziada para futuros aprendizados.
