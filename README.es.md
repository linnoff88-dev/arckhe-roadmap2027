# Roadmap 2027 — de la conversación a la acción

[![Roadmap 2027: ¿todavía solo conversas con la IA?](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-roadmap2027/guia/es/)

**🇪🇸 [Español](README.es.md) · 🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md)**

## Qué es

¿Todavía solo conversas con la IA? En cuatro años pasó de **responder** a **trabajar y manejar la computadora por ti**.
Roadmap 2027 es un kit gratuito de ARCKHÉ AI que muestra lo que hicimos con la IA, año a año, desde 2022 hasta diciembre de 2026.
Te dice **en qué año de la IA te quedaste** y cuál es el siguiente paso, y muestra hacia dónde vamos en 2027, 2028 y 2030.

| Año | La instrucción de la época | Lo que queríamos |
|---|---|---|
| 2022 | Respóndeme. | Conversar con la IA |
| 2023 | Produce para mí. | Producir contenido |
| 2024 | Aprende sobre mi negocio. | Crear asistentes especializados |
| 2025 | Construye para mí. | Crear sistemas sin dominar la programación |
| 2026 | Trabaja para mí. | Delegar trabajo a la IA |
| dic/2026 | Maneja la computadora por mí. | Dejar que la IA maneje la computadora |
| 2027? | Resuelve y mejora por tu cuenta. | Delegar objetivos completos (hipótesis) |

Cada fase tiene fecha y fuente en [LINHA.md](LINHA.md). El año indicado es aquel en que el tema se popularizó y todo el mundo empezó a hablar de él.

## 📖 Guía de uso

Guía completa (página de presentación + paso a paso): **https://linnoff88-dev.github.io/arckhe-roadmap2027/guia/es/**

🎬 Vídeo: https://www.youtube.com/watch?v=o1Z4W34C-PM

## 🛠️ Construir desde cero

De una carpeta vacía a un kit en funcionamiento, con los prompts para Claude Code o Codex: **[PLAYBOOK.md](PLAYBOOK.md)**.

## El proceso de principio a fin

| paso | qué | comando | quién |
|---|---|---|---|
| 1 | Ver la línea de tiempo 2022 → 2027 | `python3 -m kit linha` | 🧠 tú |
| 2 | Responder las 7 preguntas y ver en qué año de la IA vives | `python3 -m kit meuano` | 🧠 tú + ⚙️ kit |
| 3 | Dar el siguiente paso indicado y hacer el proyecto de ARCKHÉ AI de esa fase | el enlace que muestra el kit | 🧠 tú |
| 4 | Ver hacia dónde vamos: 2027, 2028 y 2030 | `python3 -m kit horizonte` | 🧠 tú |
| 5 | ¿Sin terminal? Pega la instrucción en tu IA para que te haga las preguntas y prepare el plan de 4 semanas | `python3 -m kit pedido` | 🤖 tu IA |
| 6 | Diagnóstico tarea por tarea (escalones AL1–AL5) | [Escalera 2028](https://linnoff88-dev.github.io/arckhe-roadmap2027/guia/) | 🧠 tú + 🤖 IA |
| 7 | Repetir el diagnóstico dentro de 3 meses y ver si avanzaste una fase | `python3 -m kit meuano` | 🧠 tú |

## Empezar en 1 minuto

```bash
git clone https://github.com/linnoff88-dev/arckhe-roadmap2027 && cd roadmap2027
python3 -m kit meuano                       # 7 preguntas, responde s o n
python3 -m kit meuano --respostas sssnnnn   # lo mismo, sin hacer preguntas
python3 -m kit horizonte
python3 -m unittest discover -s tests       # 19 pruebas
```

Ejemplo de salida:

```
Você vive em: 2024  (Aprenda sobre o meu negócio.)  · nível AL2
O mundo está em dez/2026: faltam 3 passo(s) para você chegar lá.
Próximo passo (2025, "Construa para mim."): Peça a um agente de código (Claude Code ou Codex) uma ferramenta
pequena que você usaria amanhã, e confira o que ele fez.
```

## Qué incluye

| archivo | qué contiene |
|---|---|
| `kit/dados.py` | la fuente única: 7 fases con hitos fechados y sus fuentes, las preguntas, el siguiente paso y el horizonte 2027/2028/2030 |
| `python3 -m kit linha` | la línea de tiempo, con el nivel AL de cada fase |
| `python3 -m kit meuano` | las 7 preguntas → tu «año de la IA», cuántos pasos te faltan y cuál es el siguiente |
| `python3 -m kit horizonte` | 2027, 2028 y 2030: quién predijo qué, cuándo y qué tiene ya ARCKHÉ AI |
| `python3 -m kit pedido` | la instrucción para pegar en Claude, ChatGPT o Gemini |
| `LINHA.md` | el mismo contenido en texto, con los enlaces a las fuentes (generado con `python3 -m kit markdown > LINHA.md`) |

## Cómo decide el kit tu año

- Tu año corresponde a la **última fase que ya practicas sin saltarte ninguna anterior**. Si creas sistemas (2025) pero no tienes un asistente
  con los documentos de tu trabajo (2024), te quedas en 2023 y el kit te indica qué escalón te saltaste.
- El mundo está en **diciembre de 2026** (Skydive y operadores de PC). El cálculo muestra cuántas fases te faltan para llegar hasta ahí.
- Los niveles AL proceden de la [Escalera 2028](https://github.com/linnoff88-dev/futuro2028). La correspondencia entre cada año y un nivel es una interpretación de
  ARCKHÉ AI. La relación entre 2027 y el AL6 es una hipótesis. Para 2028 y 2030 se citan previsiones de terceros, con nombre y fecha.

## Fuentes

Lanzamientos: OpenAI (ChatGPT, GPT-4, GPTs, GPT Store, GPT-4o, Codex, Skydive), Anthropic (MCP, Claude Code),
Wikipedia (vibe coding), TechTarget (OpenClaw). Previsiones: AI Futures Project (10/11/2026) y Bill Gates (Decoder).
Enlaces completos en [LINHA.md](LINHA.md).

Proyectos y cursos gratuitos: https://arckhe · Licencia MIT.