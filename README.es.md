<p align="center"><img src="assets/demo.gif" alt="Demo de ARA 1098" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="Logo de ARA 1098" width="120"></p>

# ARA 1098 — Guardián de Agricultura Urbana

**Un escudo de riesgos para huertos urbanos: plagas, suelo, sequía y robo puntuados, ponderados y convertidos en plan preventivo — solo en tu máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1098/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1098 protege la agricultura urbana evaluando el riesgo por huerto. Cada huerto tiene cuatro notas de 0–10 — plagas, contaminación del suelo, sequía y robo — ponderadas (30% / 30% / 25% / 15%) en una nota y nivel únicos (bajo, moderado, alto, crítico). Encuentra el riesgo dominante, arma un plan de acciones preventivas por huerto (urgente / planificado / vigilar) y ordena todos los huertos con resumen de riesgo medio, acciones urgentes y área total.

- Héroe matriz de riesgo: huertos × los cuatro riesgos, colores de calor, celda dominante con contorno
- Haz clic en un huerto para ver sus acciones preventivas, ordenadas por gravedad
- Interfaz trilingüe EN (predeterminado) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinista sin conexión con datos ficticios de fecha fija

## Interfaz

![ARA 1098](assets/print.png)

## Gráfico generado por el propio código

![gráfico](assets/grafico.svg)

## Cómo ejecutar

Sin dependencias externas. Python 3, solo biblioteca estándar.

```bash
./bin/ara1098 demo
./bin/ara1098 demo --lang es   # en | pt | es
./bin/ara1098 guardiao exemplo/hortas.json
./bin/ara1098 grafico assets/grafico.svg
./bin/ara1098 serve            # http://127.0.0.1:10980
make check
```

## Demo determinista

```text
ARA 1098 — Guardián de Agricultura Urbana (demo, 2026-12-17)
- Rooftop Aurora        5.47 moderado  plagas 8.0 suelo 3.0 sequía 7.5 robo 2.0  dominant=plagas urgent=2
- Beco Verde            6.17 alto      plagas 5.5 suelo 8.5 sequía 4.0 robo 6.5  dominant=suelo urgent=1
- Escola Girassol       3.73 moderado  plagas 4.0 suelo 2.5 sequía 5.0 robo 3.5  dominant=sequía urgent=0
- Praça Central         6.60 alto      plagas 6.5 suelo 6.0 sequía 6.0 robo 9.0  dominant=robo urgent=1
- Quintal Coletivo      2.33 bajo      plagas 2.5 suelo 2.0 sequía 3.0 robo 1.5  dominant=sequía urgent=0
5 huertos · media 4.86 (moderado) · mayor Praça Central 6.6 · 4 acciones urgentes · 770.0 m²
```

## Ejemplo de entrada

Mira [`exemplo/hortas.json`](exemplo/hortas.json) — datos ficticios fijos (fecha de referencia 2026-12-17), totalmente sin conexión. Cada huerto necesita `name`, `area_m2`, `crops` opcional y `risks` con `pests`, `soil`, `drought`, `theft` entre 0 y 10.

## API local

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1098","porta":10980}` |
| GET | `/api/demo` | evaluación de la demo determinista |
| POST | `/api/guardiao` | evalúa `{"gardens":[...]}` |

## Pruebas

```bash
make test
make check   # pruebas + diff byte a byte del gráfico + demo + ejemplo
```

## Privacidad

Funciona solo en `127.0.0.1:10980`, sin conexión, sin telemetría, sin CDN y sin nube. Los datos de tus huertos nunca salen de tu máquina. La interfaz es trilingüe (EN predeterminado, PT, ES) con la preferencia guardada en `localStorage`.

## Límites honestos

Es una ayuda local de puntuación a partir de las notas 0–10 que aportas; la demo es ficticia con fecha fija. **No** sustituye a un agrónomo, un laboratorio de análisis de suelo ni un organismo oficial, y nunca diagnostica contaminación por sí solo — una nota alta de suelo significa «analiza el suelo», no «el suelo está contaminado».

## Licencia

MIT © 2026 allyxzs. Mira [LICENSE](LICENSE).
