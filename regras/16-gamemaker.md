# 16 — GameMaker (port do zero via gmloadernext)

> **Regra condicional:** só se aplica quando a pasta do jogo tiver `data.win`
> (jogo de PC feito em GameMaker) ou o port já usar `gmloadernext`.
> Sem `data.win`/`gmloadernext`, ignore esta regra e siga o fluxo normal.

## Triagem obrigatória (antes de montar qualquer coisa)

1. Localize o `data.win` na cópia legítima do usuário e abra no
   UndertaleModTool/UndertaleModCli. Registre no `PORT_STATE.json`:
   versão do GameMaker e tipo da build.
2. **YYC = pare.** Build Windows em YYC não porta por gmloader; informe o
   usuário e não tente montar estrutura. Só **bytecode** segue.
3. Liste extensões do jogo (ex.: FMOD, Discord, cURL). Extensão sem
   equivalente Android/aarch64 é risco de boot: registre e avise, não
   prometa funcionamento.

## Em qual etapa cada coisa acontece

Não pule etapas nem pare no meio achando que já está testável:

1. **`/trimui-portar`** — triagem bytecode/YYC, extensões e estrutura
   inicial (`Roms/PORTS/<Nome>.sh`, `Data/ports/<id>/`,
   `Imgs/PORTS/<Nome>.png`). Nesta etapa **não** baixar loader/wrapper
   nem converter os dados ainda. Se for YYC, parar aqui.
2. **`/trimui-analisar`** — confirmar versão do GameMaker, wrapper
   aarch64 da mesma versão, libs e extensões (FMOD/Discord/cURL), e
   listar exatamente o que falta baixar. Somente leitura.
3. **`/trimui-implementar`** — aqui sim montar o port testável: baixar
   `gmloadernext.aarch64` + wrapper da mesma versão, instalar libs
   aarch64, converter os dados do usuário para `assets/game.droid`
   (+ audiogroups), gerar `gmloader.json`, launcher e log. Ao fim desta
   etapa a estrutura tem de estar pronta para copiar/testar no aparelho.
4. **`/trimui-testar`** no aparelho; se falhar, **`/trimui-corrigir`**
   pelo `logs/tsp-launch.log`.

Ou seja: `/trimui-portar` sozinho organiza e faz a triagem; quem
entrega a estrutura testável é a sequência até o `/trimui-implementar`.

## Peças do port (tudo aarch64, nada de outro aparelho)

- `gmloadernext.aarch64` (nunca armhf/32-bit).
- Wrapper `.port` com runtime Android do GameMaker **da mesma versão**
  do `data.win`. Versão diferente = não usar.
- Libs aarch64 exigidas pelo loader/wrapper, dentro da pasta do port.
- Dados do jogo vêm só da cópia do usuário (BYO-data): converter para
  `assets/game.droid` (+ audiogroups), sem embutir dados comerciais em
  pacote distribuível.

## Estrutura e ajustes do Trimui Smart Pro

- Estrutura padrão: `Roms/PORTS/<Nome>.sh`, `Data/ports/<id>/`,
  `Imgs/PORTS/<Nome>.png` (capa oficial 848x1229 com rodapé padrão).
- `gmloader.json`: `"disable_depth": true` e `"disable_rumble": true`
  (PowerVR/VRAM), salvo se o jogo precisar do contrário.
- Heap/RAM (1 GB, sem zram): `MALLOC_TRIM_THRESHOLD_=65536` e
  `MALLOC_MMAP_THRESHOLD_=65536`. **Não criar swapfile em exFAT**
  (corrompe o volume; caso registrado em `historico_falhas/30xx.md`).
- CPU `performance` até 2000 MHz e `devfreq` em `performance`, com
  restauração no cleanup, como nas demais regras.
- Log sempre em `logs/tsp-launch.log` para o `/trimui-corrigir` ler.

## Validação

- Organizar/montar não é funcionar: só o teste no aparelho confirma.
- Se fechar com `Killed`/137, é OOM: reduzir superfície/texturas,
  desativar efeitos e retestar; não insistir em swap em exFAT.
- Registre o resultado (versão, bytecode/YYC, extensões, erro) em
  `ERROR_DATABASE.md` e, se falhar, em `historico_falhas/<id>.md`.
