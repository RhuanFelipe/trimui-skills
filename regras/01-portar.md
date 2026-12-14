# Passo 1 — `/portar` (Iniciar e Organizar a Portabilidade)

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

## Regras

- Ao listar os ports disponíveis em `<PASTA_PORTS>`, listar e sugerir **apenas pastas (diretórios)** — nunca sugerir arquivos compactados (`.zip`, `.rar`, `.7z`, etc.).
- Não excluir arquivos originais.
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
- Próxima etapa recomendada (`/analisar`).
