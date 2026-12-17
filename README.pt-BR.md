<p align="center"><img src="assets/demo.gif" alt="Demo do ARA 1098" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="Logo do ARA 1098" width="120"></p>

# ARA 1098 — Guardião de Agricultura Urbana

**Um escudo de riscos para hortas urbanas: pragas, solo, seca e furto pontuados, ponderados e virando plano preventivo — só na sua máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1098/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1098 protege a agricultura urbana avaliando o risco por horta. Cada horta tem quatro notas de 0–10 — pragas, contaminação do solo, seca e furto — ponderadas (30% / 30% / 25% / 15%) numa nota e nível únicos (baixo, moderado, alto, crítico). Ele encontra o risco dominante, monta um plano de ações preventivas por horta (urgente / planejado / monitorar) e ranqueia todas as hortas com resumo de risco médio, ações urgentes e área total.

- Herói matriz de risco: hortas × os quatro riscos, cores de calor, célula dominante contornada
- Clique numa horta para ver suas ações preventivas, ordenadas por gravidade
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo determinística offline com dados fictícios de data fixa

## Interface

![ARA 1098](assets/print.png)

## Gráfico gerado pelo próprio código

![gráfico](assets/grafico.svg)

## Como rodar

Sem dependências externas. Python 3, só biblioteca padrão.

```bash
./bin/ara1098 demo
./bin/ara1098 demo --lang pt   # en | pt | es
./bin/ara1098 guardiao exemplo/hortas.json
./bin/ara1098 grafico assets/grafico.svg
./bin/ara1098 serve            # http://127.0.0.1:10980
make check
```

## Demo determinística

```text
ARA 1098 — Guardião de Agricultura Urbana (demo, 2026-12-17)
- Rooftop Aurora        5.47 moderado  pragas 8.0 solo 3.0 seca 7.5 furto 2.0  dominant=pragas urgent=2
- Beco Verde            6.17 alto      pragas 5.5 solo 8.5 seca 4.0 furto 6.5  dominant=solo urgent=1
- Escola Girassol       3.73 moderado  pragas 4.0 solo 2.5 seca 5.0 furto 3.5  dominant=seca urgent=0
- Praça Central         6.60 alto      pragas 6.5 solo 6.0 seca 6.0 furto 9.0  dominant=furto urgent=1
- Quintal Coletivo      2.33 baixo     pragas 2.5 solo 2.0 seca 3.0 furto 1.5  dominant=seca urgent=0
5 hortas · média 4.86 (moderado) · maior Praça Central 6.6 · 4 ações urgentes · 770.0 m²
```

## Exemplo de entrada

Veja [`exemplo/hortas.json`](exemplo/hortas.json) — dados fictícios fixos (data de referência 2026-12-17), totalmente offline. Cada horta precisa de `name`, `area_m2`, `crops` opcional e `risks` com `pests`, `soil`, `drought`, `theft` entre 0 e 10.

## API local

| Método | Rota | Descrição |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1098","porta":10980}` |
| GET | `/api/demo` | avaliação da demo determinística |
| POST | `/api/guardiao` | avalia `{"gardens":[...]}` |

## Testes

```bash
make test
make check   # testes + diff byte a byte do gráfico + demo + exemplo
```

## Privacidade

Roda só em `127.0.0.1:10980`, offline, sem telemetria, sem CDN e sem nuvem. Os dados das suas hortas nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com a preferência salva em `localStorage`.

## Limites honestos

É uma ajuda local de pontuação a partir das notas 0–10 que você fornece; a demo é fictícia com data fixa. **Não** substitui agrônomo, laboratório de análise de solo nem órgão oficial, e nunca diagnostica contaminação sozinho — nota alta de solo significa "analise o solo", não "o solo está contaminado".

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
