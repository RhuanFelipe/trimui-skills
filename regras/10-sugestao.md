# Passo 10 — `/trimui-sugestao` (`/trimui-sugestao` — Sugestões de Solução para Ports Pausados ou Desfeitos)

> Use este comando quando quiser revisar ports que foram **pausados** (`/trimui-pausar-port`) ou **desfeitos** (`/trimui-desfazer`) e receber **novas sugestões de solução** com base no histórico do que deu errado, na base atualizada do `TrimuiSmartPro.md` e em pesquisa técnica.

## Processo (Somente Leitura)

1. **Consultar o histórico de ports pausados e desfeitos:**
   - Ler `../PAUSED_PORTS.json`.
   - Listar todos os relatórios em `../historico_falhas/*.md`.
   - Se não houver nenhum registro ainda, informar claramente ao usuário.

2. **Selecionar o jogo (quando houver mais de um):**
   - Se o usuário não tiver especificado o jogo e houver mais de 1 registro, apresentar uma lista clicável (`ask_question`) com os jogos pausados/desfeitos disponíveis (incluindo `"Analisar todos"` ou `"Cancelar"`).
   - Se houver apenas 1 registro ou o usuário já tiver citado o jogo, abrir diretamente o registro correspondente.

3. **Analisar o que foi tentado e cruzamento técnico:**
   - Ler o relatório `historico_falhas/<id_port>.md` (e, se disponível no `C:\`, `ERROR_DATABASE.md` / `CHANGELOG.md` do projeto):
     - Arquivos modificados, bibliotecas/shims adicionados, flags testadas e erros observados nos logs.
   - Cruzar com a seção 7 de `TrimuiSmartPro.md` (para aproveitar soluções descobertas em **outros ports** posteriores).
   - Quando necessário, pesquisar alternativas atualizadas (`search_web`) para a engine/erro específico no Trimui Smart Pro / PowerVR GE8300 / Box64 / GL4ES / PortMaster.

4. **Entregar o plano de sugestões:**
   - **Resumo do bloqueio anterior:** o que já foi tentado e não funcionou (para não repetir caminho morto).
   - **Sugestões práticas de solução** (ordenadas da mais provável para a mais avançada): ajustes de wrapper/ambiente, troca de backend (`GLES` vs `GL4ES`), shims/patches, flags `Box64`, bibliotecas faltantes, otimização de RAM/shaders, etc.
   - **Como retomar:** se o port estiver pausado, lembrar que basta rodar `/trimui-retornar-port` para colocá-lo de volta no `D:\` e testar as sugestões.

## Regras Críticas

- **Somente leitura:** `/trimui-sugestao` não modifica, cria ou exclui nenhum arquivo do port ou do cartão `D:\`.
- Nunca executar `/trimui-retornar-port`, `/trimui-corrigir` ou `/trimui-implementar` automaticamente sem solicitação do usuário.
