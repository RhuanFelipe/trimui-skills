---
name: trimui-relatorio
description: >-
  Exibe um relatório somente leitura do status de todos os ports Trimui (em que etapa está cada
  jogo), lendo C:\Rhuan\ports\, PORT_STATE.json, PAUSED_PORTS.json e LAB_PORTS.json sem alterar
  nenhum arquivo.
  Use com /trimui-relatorio ou ao pedir "relatório" ou "status dos jogos".
---

# Trimui — Relatório (`/trimui-relatorio`)

> Os caminhos que começam com `../` partem da pasta desta skill. Antes de agir, leia a seção "Caminhos e configuração local" de `../regras/00-sistema-e-regras.md`.

Siga integralmente as regras de:
- `../regras/00-sistema-e-regras.md`
- `../regras/15-relatorio.md`

## Procedimento (Somente Leitura)

1. Varrer todas as pastas de `C:\Rhuan\ports\` (`portar\`, `pausar-port\`, `retornar-port\`, `laboratorio\`, `otimizar-port\`, `update\`, `finalizar\`, `update-port\`, `aprendizado\`, `verificar\`).
2. Ler o `PORT_STATE.json` de cada jogo encontrado e cruzar com `../PAUSED_PORTS.json` e `../LAB_PORTS.json` (e verificar presença em `D:\` / `E:\` se o SD estiver conectado).
3. Exibir o relatório organizado mostrando **cada jogo**, **pasta atual no `C:\`**, **etapa atual**, **status**, **último comando** e **presença no SD**.

**Regra crítica:** Modo estritamente somente leitura — não criar, mover, editar ou excluir nenhum arquivo.
