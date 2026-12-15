# Passo 5 — `/finalizar` (Consolidação e Base de Conhecimento)

> **Pré-requisito:** O usuário confirmou que o port foi testado (em `/laboratório` ou diretamente no Trimui) e está funcionando corretamente (ou confirmou o encerramento bem-sucedido sem mais alterações, conforme critério aberto de conclusão).

## Etapas

1. **Selecionar qual jogo foi finalizado (`../LAB_PORTS.json` e `D:\`):**
   - Ler `../LAB_PORTS.json` (se existir) e verificar quais ports estão em `EM_LABORATORIO` (ex.: Mario, Sonic, Zelda), além de eventual port ativo em `D:\`.
   - Sempre que houver jogos em `../LAB_PORTS.json` (ou mais de um port possível), usar **`ask_question`** para perguntar ao usuário **qual jogo foi finalizado**, listando cada jogo como opção clicável (ex.: `<Nome do Jogo> (<id_port>) — em laboratório desde <data>`), além de uma opção `"Outro port"` / `"Cancelar"`.
   - Aguardar a escolha do usuário antes de prosseguir.
2. **Verificar a integridade dos arquivos finais e o percurso completo:**
   - Verificar os arquivos finais diretamente no disco `D:\` (ou unidade montada do cartão SD):
     - Dados do jogo em `D:\Data\ports\<id>\`
     - Capa em `D:\Imgs\PORTS\<Nome>.png`
     - Launcher em `D:\Roms\PORTS\<Nome>.sh`
     *(Caso o port não esteja mais em `D:\`, usar o snapshot salvo no `C:\` em conjunto com o usuário, validando a integridade antes de exportar).*
   - Ler e consolidar **todo o percurso do port** a partir de `PORT_STATE.json`, `CHANGELOG.md`, `ERROR_DATABASE.md`, `LABORATORIO_PERCURSO.md` e `../LAB_PORTS.json` (todas as etapas percorridas, todas as correções aplicadas, arquivos/bibliotecas/flags modificados e observações do laboratório).
3. **Copiar e consolidar os arquivos definitivos** na pasta final do port com o sufixo **`_versao_final`** (sem acento, ex.: `<PASTA_PORTS>\<NomeDoPort>_versao_final\`) **no formato plano (PortMaster), sem criar subpastas `Roms/`, `Data/` ou `Imgs/`**:
   ```text
   <NomeDoPort>_versao_final/
   ├── <id>/          # Pasta com os dados do jogo (de D:\Data\ports\<id>\)
   ├── <Nome>.png     # Imagem da capa (de D:\Imgs\PORTS\<Nome>.png)
   └── <Nome>.sh      # Script launcher (de D:\Roms\PORTS\<Nome>.sh)
   ```
4. **Registrar conclusão, percurso completo e remover da fila de laboratório:**
   - Atualizar `PORT_STATE.json` (`FINALIZADO`, data de conclusão, resumo completo do percurso e versão final).
   - Criar um relatório técnico completo contendo **todo o percurso do port** (etapas, falhas encontradas, correções aplicadas e resultado do laboratório).
   - Registrar no `CHANGELOG.md` e em `ERROR_DATABASE.md` todos os problemas encontrados, soluções aplicadas e quais correções foram comprovadamente responsáveis pelo funcionamento.
   - Atualizar a base de conhecimento de portabilidade em `TrimuiSmartPro.md` (seção 7), sem duplicar entradas e sem registrar hipóteses como soluções comprovadas.
   - Remover **apenas** o jogo finalizado de `../LAB_PORTS.json` (mantendo intactos os demais jogos que continuam em laboratório).

## Dados na Base de Conhecimento

- Nome do jogo, engine utilizada, arquitetura e bibliotecas necessárias.
- Estrutura de diretórios e configurações utilizadas.
- Problemas encontrados, causas identificadas e soluções aplicadas (comprovadas).
- Compatibilidade identificada e observações importantes.

> **Importante:** Se o usuário indicar que o port **não deu certo / não foi concluído**, não registrar as tentativas como soluções comprovadas em `TrimuiSmartPro.md`.
