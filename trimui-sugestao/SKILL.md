---
name: trimui-sugestao
description: >-
  Use this skill when the user invokes /sugestao or /sugestão, or asks for solution ideas for
  paused or reverted Trimui ports ("sugestão", "sugestao", "ideias para resolver port parado",
  "o que tentar no port que falhou"). Reads historico_falhas/*.md and PAUSED_PORTS.json, checks
  what was modified and failed, cross-references TrimuiSmartPro.md, and proposes concrete fixes
  without modifying any files.
---

# Trimui — Sugestão (`/sugestao` / `/sugestão`)

Siga integralmente as regras de:
- `C:\Users\09165616405\.gemini\config\rules\Trimui\00-sistema-e-regras.md`
- `C:\Users\09165616405\.gemini\config\rules\Trimui\10-sugestao.md`
- `C:\Users\09165616405\.gemini\config\rules\TrimuiSmartPro.md`

## Procedimento (Somente Leitura)

1. **Ler registros de falhas e pausas:** consultar `C:\Users\09165616405\.gemini\config\rules\Trimui\PAUSED_PORTS.json` e os arquivos em `C:\Users\09165616405\.gemini\config\rules\Trimui\historico_falhas\*.md`.
2. **Selecionar jogo (se necessário):** se houver mais de um jogo e o usuário não tiver especificado qual, usar `ask_question` para o usuário escolher qual port analisar.
3. **Analisar e cruzar referências:** revisar modificações feitas, bibliotecas baixadas, flags testadas e erros de log; cruzar com `TrimuiSmartPro.md` (soluções novas já validadas em outros ports) e pesquisar alternativas se necessário.
4. **Entregar sugestões objetivas:** listar o que não repetir, as soluções sugeridas em ordem de prioridade e, se o port estiver pausado, lembrar que `/retornar-port` traz o projeto de volta para o `D:\`.

**Regra crítica:** Modo estritamente consultivo — não modificar arquivos nem iniciar o port automaticamente.
