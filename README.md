# Trimui Skills: portando jogos para o Trimui Smart Pro

Este repositório ensina um agente de IA (Claude Code ou Antigravity) a portar jogos para o **Trimui Smart Pro**. Você pede cada etapa em português, e o agente organiza os arquivos, analisa, ajusta, corrige e registra o que aprendeu.

Ele traz as skills, as regras de cada etapa, a base de conhecimento com erros já resolvidos, o histórico de ports que falharam e duas ferramentas de verificação.

> O repositório **não traz jogos**. Use apenas arquivos de jogos que você tem o direito de usar.

## 1. O que você precisa

| Item | Para quê |
|---|---|
| Trimui Smart Pro com CrossMix ou o sistema original | Aparelho de destino |
| Cartão SD com as pastas `Roms`, `Data` e `Imgs`, e um leitor no PC | Receber o port |
| Windows 10 ou 11 | As regras usam caminhos como `D:\` |
| [Git](https://git-scm.com/download/win) | Baixar e atualizar este repositório |
| [Python 3](https://www.python.org/downloads/) (marque "Add to PATH") | Rodar as ferramentas de verificação |
| [Claude Code](https://claude.com/claude-code) ou Antigravity | Agente que executa as skills |
| PortMaster instalado no aparelho | Controles usados pela maioria dos ports |

Docker ou WSL só são necessários se uma correção exigir compilar uma biblioteca.

## 2. Instalação

Abra o **PowerShell** e siga os três passos.

**Passo 1: baixar o repositório**

```powershell
git clone https://github.com/RhuanFelipe/trimui-skills "$HOME\trimui-skills"
```

**Passo 2: escolher o seu agente**

```powershell
# Claude Code
$destino = "$HOME\.claude\skills"

# Antigravity (use esta linha no lugar da anterior)
# $destino = "$HOME\.gemini\config\skills"
```

**Passo 3: ligar as pastas ao agente**

```powershell
New-Item -ItemType Directory -Force $destino | Out-Null
Get-ChildItem "$HOME\trimui-skills" -Directory | ForEach-Object {
    New-Item -ItemType Junction -Path (Join-Path $destino $_.Name) -Target $_.FullName
}
```

Isso cria atalhos de pasta (junctions), sem precisar de administrador. Ligue **todas** as pastas, inclusive `regras`, `ferramentas` e `historico_falhas`: as skills dependem delas.

Se aparecer erro de pasta já existente, você já tem uma versão antiga. Renomeie a pasta indicada e repita o passo 3.

Depois, feche e abra o agente. No Claude Code, digite `/trimui` e confira se as skills aparecem na lista.

## 3. Preparando os arquivos

1. Crie uma pasta no PC para os seus ports, por exemplo `C:\Ports`.
2. Coloque cada jogo em uma subpasta, já extraído: `C:\Ports\NomeDoJogo\`. Arquivos `.zip` e `.rar` são ignorados.
3. Conecte o cartão SD do Trimui e veja a letra da unidade (normalmente `D:` ou `E:`).

Na primeira vez, o agente pergunta qual é a sua pasta de ports.

## 4. Como usar

No Claude Code, digite o nome da skill (`/trimui-portar`). No Antigravity, peça pelo comando (`/portar`) ou em frase normal ("quero portar o jogo X").

**O agente nunca passa sozinho para a próxima etapa.** Você pede cada uma.

### Caminho normal

| Ordem | Comando | O que faz | Altera arquivos? |
|---|---|---|---|
| 1 | `/trimui-portar` | Organiza o jogo na estrutura do Trimui e cria o registro do port | Sim |
| 2 | `/trimui-analisar` | Verifica arquivos, bibliotecas e scripts, e dá um percentual de chance de funcionar | Não |
| 3 | `/trimui-implementar` | Aplica ajustes de desempenho, vídeo, áudio e controles no cartão | Sim |
| 4 | `/trimui-testar` | Prevê problemas antes de testar no aparelho | Só a lista de ports do cartão |
| 5 | Teste no Trimui | Ejete o cartão com segurança e use **Menu → Refresh Roms** na aba `PORTS` | |
| 6 | `/trimui-corrigir` | Você descreve o erro e ele corrige. Repita 5 e 6 até funcionar | Sim |
| 7 | `/trimui-finalizar` | Gera a versão final e salva o que foi aprendido | Sim |

### Quando precisar

| Comando | Quando usar |
|---|---|
| `/trimui-sistema` | Ver a visão geral das etapas |
| `/trimui-duvidas` | Fazer uma pergunta técnica sem alterar nada |
| `/trimui-desfazer` | Reverter o port e registrar o que falhou |
| `/trimui-pausar-port` | Guardar o progresso no PC e limpar o cartão |
| `/trimui-retornar-port` | Retomar um port pausado |
| `/trimui-sugestao` | Receber ideias para um port que falhou |
| `/trimui-update` | Atualizar fontes ou adicionar arquivos novos em ports em teste ou laboratório |
| `/trimui-otimizar-port` | Melhorar FPS, reduzir engasgos, ajustar RAM/ZRAM e gráficos de um port já funcional |

### Exemplo

```text
/trimui-portar NomeDoJogo
/trimui-analisar
/trimui-implementar
/trimui-testar
   (teste no aparelho)
/trimui-corrigir o jogo abre em tela preta e fecha
/trimui-finalizar
```

Quanto mais detalhe no `/trimui-corrigir`, melhor: diga em que momento o erro acontece e mande o conteúdo de `Data\ports\<id>\logs\` ou do `log.txt`.

## 5. Onde fica o aprendizado

| Arquivo | Conteúdo | Quando é lido |
|---|---|---|
| `regras/TrimuiSmartPro.md` | Perfil do aparelho e erros com solução (seção 7) | Na maioria das etapas |
| `historico_falhas/<id>.md` | O que foi tentado em ports que não deram certo | `/trimui-analisar` e `/trimui-sugestao` |
| `ERROR_DATABASE.md`, na pasta de cada jogo | Erros daquele jogo | Durante o trabalho nele |
| `PAUSED_PORTS.json` | Seus ports pausados (fica só no seu PC) | `/trimui-retornar-port` e `/trimui-sugestao` |

As skills escrevem a base de conhecimento e o histórico dentro da sua cópia do repositório.

## 6. Atualizar e contribuir

Para receber novidades:

```powershell
cd "$HOME\trimui-skills"
git pull
```

Se o `git pull` reclamar de alterações locais, guarde-as antes com `git stash` e traga de volta com `git stash pop`.

Para compartilhar um aprendizado, faça um fork, envie o commit e abra um Pull Request. Antes, revise o `git diff`: não publique nome de usuário do Windows, dados pessoais, chaves ou arquivos de jogos.

## 7. Problemas comuns

| Problema | O que fazer |
|---|---|
| As skills não aparecem | Feche e abra o agente e confira o passo 3 |
| O agente diz que não achou as regras | Faltou ligar a pasta `regras` no passo 3 |
| `python` não é reconhecido | Reinstale o Python marcando "Add to PATH" |
| O agente não acha o cartão | Informe a letra da unidade |
| Jogo ou capa não aparece no aparelho | **Menu → Refresh Roms** na aba `PORTS` |

## Aviso

- O agente copia e apaga arquivos no cartão SD. Tenha um backup do cartão.
- Passar na análise não garante que o jogo funcione: só o teste no aparelho confirma.
- As capas geradas levam o rodapé `adaptação feita por ig: @rhuanfelipee`. Para mudar, edite a seção 2 de `regras/TrimuiSmartPro.md` e a skill `trimui-portar`.
