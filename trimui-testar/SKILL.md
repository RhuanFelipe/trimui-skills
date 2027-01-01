---
name: trimui-testar
description: >-
  Faz validação preventiva de um port Trimui cruzando com TrimuiSmartPro.md e ERROR_DATABASE.md e
  simulando scripts POSIX no PC. Reporta problemas confirmados vs hipóteses sem alterar arquivos
  nem afirmar execução no portátil.
  Use com /trimui-testar ou ao pedir "testar", "verificar compatibilidade" ou "análise preventiva".
---

# Trimui — Testar (`/trimui-testar`)

> Os caminhos que começam com `../` partem da pasta desta skill. Antes de agir, leia a seção "Caminhos e configuração local" de `../regras/00-sistema-e-regras.md`.

Siga integralmente as regras de:
- `../regras/00-sistema-e-regras.md`
- `../regras/03-testar.md`
- `../regras/TrimuiSmartPro.md`

## Procedimento (Preventivo / Sem Alterar Arquivos)

1. Consultar `TrimuiSmartPro.md` (seções 1–7) e `ERROR_DATABASE.md` para checar requisitos e erros conhecidos.
2. Validar sintaxe POSIX (`bash --posix -n`), `LF`/sem BOM, `tsp_elfinfo.py` e simulação de `SDCARD` no PC (módulo 6.1).
3. Antecipar riscos de tela preta, falha de abertura, `SIGILL`/`SIGSEGV`, `GL4ES` vs `EGL/GLES`, resolução `1280x720`, controles e 1 GB RAM.
4. **Atualizar a lista de ports no SD (`D:\Roms\PORTS\`):** quando `D:\` estiver montado, verificar e atualizar o cache/lista de ports (`D:\Roms\PORTS\PORTS_cache7.db` / `gamelist.xml`, se presentes) para que o novo `<Nome>.sh` e sua capa `D:\Imgs\PORTS\<Nome>.png` já apareçam prontos ao inserir o cartão no aparelho, sem exigir atualização manual prévia.
5. Listar cada possível problema com causa provável, arquivo, evidência, solução documentada e procedimento recomendado, separando **confirmado no PC** de **hipótese / dependente do aparelho**.

**Regra crítica:** Não afirmar teste no hardware após análise estática e não alterar arquivos do jogo/port durante `/trimui-testar` (aguardar `/trimui-corrigir` para correções no port); apenas a atualização do cache/lista de ports em `D:\Roms\PORTS\` é permitida nesta etapa.
