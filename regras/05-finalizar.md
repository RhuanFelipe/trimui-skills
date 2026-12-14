# Passo 5 — `/finalizar` (Consolidação e Base de Conhecimento)

> **Pré-requisito:** O usuário confirmou que o port foi testado e está funcionando corretamente no Trimui (ou confirmou o encerramento bem-sucedido sem mais alterações, conforme critério aberto de conclusão).

## Etapas

1. Verificar a integridade dos arquivos finais diretamente no disco `D:\` (ou unidade montada do cartão SD):
   - Dados do jogo em `D:\Data\ports\<id>\`
   - Capa em `D:\Imgs\PORTS\<Nome>.png`
   - Launcher em `D:\Roms\PORTS\<Nome>.sh`
2. Copiar e consolidar os arquivos definitivos na pasta final do port com o sufixo **`_versao_final`** (sem acento, ex.: `<PASTA_PORTS>\<NomeDoPort>_versao_final\`) **no formato plano (PortMaster), sem criar subpastas `Roms/`, `Data/` ou `Imgs/`**:
   ```text
   <NomeDoPort>_versao_final/
   ├── <id>/          # Pasta com os dados do jogo (de D:\Data\ports\<id>\)
   ├── <Nome>.png     # Imagem da capa (de D:\Imgs\PORTS\<Nome>.png)
   └── <Nome>.sh      # Script launcher (de D:\Roms\PORTS\<Nome>.sh)
   ```
3. Registrar a versão final em `PORT_STATE.json`.
4. Criar um relatório técnico completo.
5. Registrar todos os problemas encontrados em `ERROR_DATABASE.md`.
6. Registrar as soluções aplicadas e identificar quais correções foram responsáveis pelo funcionamento.
7. Atualizar a base de conhecimento de portabilidade em `TrimuiSmartPro.md` (seção 7), sem duplicar entradas e sem registrar hipóteses como soluções comprovadas.

## Dados na Base de Conhecimento

- Nome do jogo, engine utilizada, arquitetura e bibliotecas necessárias.
- Estrutura de diretórios e configurações utilizadas.
- Problemas encontrados, causas identificadas e soluções aplicadas (comprovadas).
- Compatibilidade identificada e observações importantes.

> **Importante:** Se o usuário indicar que o port **não deu certo / não foi concluído**, não registrar as tentativas como soluções comprovadas em `TrimuiSmartPro.md`.
