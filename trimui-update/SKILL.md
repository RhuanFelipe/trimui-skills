---
name: trimui-update
description: >-
  Use this skill when the user invokes /trimui-update or asks to update a Trimui port with new source
  files or patches ("update", "atualizar port", "atualizar fontes", "adicionar arquivos novos").
  Lists games currently in test or laboratory phase and available update packages in
  C:\Rhuan\ports\update-port in a checklist, waits for the user to confirm which game and when
  to update, compares current project files on D:\ or E:\ against the update source following
  all Trimui port installation learnings, creates a pre-update backup, updates modified sources
  and adds new files while preserving Trimui adaptations, and logs everything in CHANGELOG.md
  and PORT_STATE.json.
---

# Trimui — Update (`/trimui-update`)

> Os caminhos que começam com `../` partem da pasta desta skill. Antes de agir, leia a seção "Caminhos e configuração local" de `../regras/00-sistema-e-regras.md`.

Siga integralmente as regras de:
- `../regras/00-sistema-e-regras.md`
- `../regras/12-update.md`
- `../regras/TrimuiSmartPro.md`

## Procedimento

1. **Listar updates SOMENTE de `C:\Rhuan\ports\update-port` e perguntar para qual jogo aplicar:**
   - Primeiro, listar os pacotes/arquivos disponíveis **apenas** em `C:\Rhuan\ports\update-port` (sem buscar arquivos em `D:\` ou `E:\` nesta etapa; se estiver vazia, avisar e parar).
   - Em seguida, ler **somente** `../LAB_PORTS.json` para exibir o **checklist** dos jogos em laboratório (sem varrer `C:\Rhuan\ports\*\PORT_STATE.json`, `D:\` ou `E:\` nesta etapa).
   - Usar `ask_question` para perguntar **qual update** usar (se houver mais de um) e **para qual jogo** do checklist ele será aplicado, acessando `D:\` ou `E:\` somente após a confirmação.
2. **Comparar arquivos atuais (`D:\` ou `E:\`) vs. novos fontes seguindo o aprendizado do port:**
   - Detectar o drive do cartão SD (`D:\` ou `E:\`), consultar `../regras/TrimuiSmartPro.md` e o histórico do projeto (`CHANGELOG.md`, `ERROR_DATABASE.md`, `LABORATORIO_PERCURSO.md`) para respeitar toda a estrutura e adaptações já aprendidas na instalação do port.
   - Comparar (por tamanho/hash) os arquivos atuais no SD com o pacote selecionado em `C:\Rhuan\ports\update-port`.
   - Separar em: **arquivos novos**, **fontes atualizados**, **arquivos idênticos** e **adaptações exclusivas do Trimui**; em caso de conflito com arquivo customizado no `CHANGELOG.md`, perguntar via `ask_question` antes de sobrescrever.
3. **Backup e aplicação:**
   - Salvar snapshot dos arquivos substituídos em `<pasta_do_port_no_C>\BACKUP\pre_update_<timestamp>\` (preservando `BACKUP/` e `_backup_original/`).
   - Atualizar os fontes modificados e adicionar os arquivos novos diretamente no port no disco `D:\` ou `E:\` (seguindo a estrutura aprendida do port), criar `C:\Rhuan\ports\update\` se não existir e mover/sincronizar a pasta do port para `C:\Rhuan\ports\update\<id_port>\`.
4. **Registrar histórico e orientar retorno ao laboratório:**
   - Atualizar `PORT_STATE.json` (`status: "ATUALIZADO_AGUARDANDO_LABORATORIO"`), `CHANGELOG.md` e (se já estava em laboratório) `LABORATORIO_PERCURSO.md` e `../LAB_PORTS.json` (`status_lab: "AGUARDANDO_REENTRADA_LAB"`).
   - Entregar o relatório final com o que foi adicionado, atualizado, preservado, o caminho do backup e orientar que **após o `/trimui-update` é necessário mandar o jogo novamente para `/trimui-laboratorio`** (ou rodar `/trimui-analisar`/`/trimui-testar` antes, se houver mudança de binários/libs).

**Regra crítica:** Nunca aplicar updates antes de o usuário escolher o jogo no checklist e confirmar quando atualizar; nunca sobrescrever adaptações do Trimui sem aviso e nunca rodar `/trimui-laboratorio`, `/trimui-analisar`, `/trimui-testar`, `/trimui-corrigir` ou `/trimui-finalizar` automaticamente.
