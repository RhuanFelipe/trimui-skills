# Passo 1 — `/trimui-portar` (Iniciar e Organizar a Portabilidade)

> **Referência técnica:** `TrimuiSmartPro.md` (estrutura `Roms/PORTS/`, `Data/ports/<id>/`, `Imgs/PORTS/` e destino `D:\`).

## Etapas Obrigatórias

1. Receber os arquivos do jogo ou do port original.
2. Identificar a estrutura original dos arquivos.
3. Verificar quais arquivos fazem parte do funcionamento do jogo.
4. Identificar executáveis, bibliotecas, configurações, scripts, assets e dependências.
5. Identificar a estrutura de diretórios exigida pelo Trimui (`Roms/PORTS/<Nome>.sh`, `Data/ports/<id>/`, `Imgs/PORTS/<Nome>.png`).
6. Separar e organizar os arquivos nas pastas corretas.
7. Criar a estrutura de diretórios necessária.
8. Copiar os arquivos para seus respectivos destinos.
9. Registrar todas as operações realizadas em `PORT_STATE.json` e `CHANGELOG.md`.

### Escopo do `/trimui-portar` no Fluxo Oficial

- **Objetivo desta etapa:** pegar os arquivos do jogo, separar, organizar na estrutura padrão do Trimui (`Roms/PORTS/`, `Data/ports/<id>/`, `Imgs/PORTS/`), criar a capa oficial `848x1229` e apontar arquivos faltantes óbvios (sem baixar runtimes nem compilar via Docker nesta etapa).
- **Próximo passo:** orientar o usuário a executar `/trimui-analisar`, onde serão avaliados a porcentagem real, o que está faltando e se é possível baixar ou adaptar/compilar (incluindo Docker).

## Regras

- Ao listar os ports disponíveis em `<PASTA_PORTS>`, listar e sugerir **apenas pastas (diretórios)** — nunca sugerir arquivos compactados (`.zip`, `.rar`, `.7z`, etc.).
- **Limpeza obrigatória após copiar para o Trimui:** após validar que o port foi copiado corretamente para o cartão SD (`<SD>:\Data\ports\<id>\`, `<SD>:\Roms\PORTS\<Nome>.sh`, `<SD>:\Imgs\PORTS\<Nome>.png`), **excluir a pasta do jogo de `C:\Rhuan\ports\portar\`**, manter `PORT_STATE.json`, `CHANGELOG.md` e `ERROR_DATABASE.md` dentro de `<SD>:\Data\ports\<id>\` e **registrar o jogo em `../TESTING_PORTS.json`**.
- Não substituir arquivos existentes sem autorização.
- Não inventar arquivos ou dependências.
- Não modificar arquivos desnecessariamente.
- Respeitar a estrutura original sempre que possível.
- Consultar `TrimuiSmartPro.md` quando necessário.
- **Não** considerar o port funcional apenas porque os arquivos foram organizados.

## Relatório Final Obrigatório

- Nome do jogo.
- Estrutura de pastas criada.
- Arquivos organizados.
- Arquivos que foram copiados.
- Arquivos que precisaram ser modificados.
- Possíveis problemas identificados.
- Próxima etapa recomendada (`/trimui-analisar`).

## GameMaker (`data.win`)

Se a pasta tiver `data.win`, siga `16-gamemaker.md`: nesta etapa faça só a triagem bytecode/YYC (YYC = parar), liste as extensões e crie a estrutura inicial. Não baixe loader/wrapper nem converta para `game.droid` ainda — isso é do `/trimui-implementar`, depois do `/trimui-analisar` confirmar a versão. Sem `data.win`, ignore.
