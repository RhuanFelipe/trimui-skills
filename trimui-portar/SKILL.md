---
name: trimui-portar
description: >-
  Use this skill when the user invokes /trimui-portar or asks to port or organize a game for Trimui
  (including brief triggers like "port", "portar", "fazer um port"). Organizes files,
  initializes PORT_STATE.json/CHANGELOG.md/ERROR_DATABASE.md, and prepares the
  Trimui directory structure without auto-running subsequent steps.
---

# Trimui — Portar (`/trimui-portar`)

> Os caminhos que começam com `../` partem da pasta desta skill. Antes de agir, leia a seção "Caminhos e configuração local" de `../regras/00-sistema-e-regras.md`.

Siga integralmente as regras de:
- `../regras/00-sistema-e-regras.md`
- `../regras/01-portar.md`
- `../regras/TrimuiSmartPro.md`
- `../regras/16-gamemaker.md` — **só se houver `data.win`/`gmloadernext`** (triagem bytecode/YYC antes de montar; YYC = parar e avisar)

## Procedimento

1. Listar **apenas as pastas (diretórios)** disponíveis na pasta padrão `<PASTA_PORTS>` sempre que o usuário iniciar `/trimui-portar` sem especificar um jogo ou caminho (ignorando arquivos compactados como `.zip`, `.rar`, `.7z`, etc., sem sugeri-los) e usar `<PASTA_PORTS>` como origem padrão dos arquivos do jogo/port.
2. Identificar os arquivos originais, executáveis, bibliotecas, configurações, scripts e assets do jogo.
3. Organizar e copiar os arquivos na estrutura padrão do Trimui (`Roms/PORTS/<Nome>.sh`, `Data/ports/<id>/`, `Imgs/PORTS/<Nome>.png` — respeitando `D:\` quando o cartão estiver montado).
   - **Capa obrigatória (`Imgs/PORTS/<Nome>.png`):** criar sempre a capa do port usando a **arte oficial** do jogo (ex.: Steam, loja oficial, Google Play ou site oficial), no tamanho `848x1229` px (PNG, recorte centralizado sem distorcer) com o rodapé discreto `adaptação feita por ig: @rhuanfelipee` conforme `TrimuiSmartPro.md`.
4. Inicializar/atualizar `PORT_STATE.json`, `CHANGELOG.md` e `ERROR_DATABASE.md`, listando eventuais arquivos faltantes já visíveis (sem baixar runtimes nem usar Docker ainda).
5. Entregar o relatório final completo (nome do jogo, estrutura criada, arquivos copiados/modificados, possíveis problemas e próxima etapa `/trimui-analisar`, onde serão verificados downloads e necessidade de Docker).

**Regra crítica:** Não considerar o port funcional apenas pela organização dos arquivos e não executar `/trimui-analisar` ou `/trimui-corrigir` automaticamente sem autorização.
