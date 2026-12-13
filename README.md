# Antigravity Skills — Trimui Porting

Coleção de skills customizadas para auxiliar no port, análise, otimização, correção e gerenciamento de ports para **Trimui Smart Pro** no Antigravity.

## Skills incluídas

- `trimui-portar` — Organiza arquivos e inicializa a estrutura do port (`PORT_STATE.json`, `CHANGELOG.md`, `ERROR_DATABASE.md`).
- `trimui-analisar` — Auditoria somente leitura de arquivos, dependências ELF, GLIBC, scripts e compatibilidade.
- `trimui-implementar` — Aplica otimizações de performance, FPS, clock, gráficos, áudio e controles.
- `trimui-testar` — Validação preventiva contra `TrimuiSmartPro.md` e `ERROR_DATABASE.md` e simulação POSIX.
- `trimui-corrigir` — Aplica correções direcionadas para bugs, crashes, tela preta, áudio, input ou lentidão.
- `trimui-desfazer` — Restaura arquivos a partir de `BACKUP/` mantendo histórico e arquivos originais.
- `trimui-pausar-port` — Salva o progresso do port de volta para o PC, limpa do SD e registra o diagnóstico de falha.
- `trimui-retornar-port` — Retoma um port pausado a partir de `PAUSED_PORTS.json` de volta para o SD.
- `trimui-sugestao` — Analisa histórico de falhas e propõe ideias de solução para ports pausados/revertidos.
- `trimui-finalizar` — Verifica integridade final, exporta o pacote final e atualiza relatórios/documentação.
- `trimui-duvidas` — Modo consultivo somente leitura para dúvidas técnicas sobre porting na Trimui.

## Como usar em outro computador

Clone este repositório diretamente na pasta de skills globais do Antigravity:

### Windows (PowerShell)
```powershell
git clone <URL_DO_REPOSITORIO> "$env:USERPROFILE\.gemini\config\skills"
```

### Linux / macOS
```bash
git clone <URL_DO_REPOSITORIO> ~/.gemini/config/skills
```

> Se a pasta `skills` já existir com outros arquivos, clone em outra pasta e copie as pastas `trimui-*` para dentro de `~/.gemini/config/skills/`.

Para atualizar depois em qualquer máquina:
```bash
git pull
```
