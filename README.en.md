# Roadmap 2027 — from conversation to action

[![Roadmap 2027: Are you still just chatting with AI?](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-roadmap2027/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

Are you still just chatting with AI? In four years, it went from **answering questions** to **doing work and operating a computer for you**.
Roadmap 2027 is a free kit from ARCKHÉ AI that shows what we did with AI each year from 2022 to December 2026,
tells you **which year of AI you stopped at** and what to do next, and looks ahead to 2027, 2028, and 2030.

| Year | The command of the time | What we wanted |
|---|---|---|
| 2022 | Answer me. | Chat with AI |
| 2023 | Produce for me. | Create content |
| 2024 | Learn about my business. | Create specialized assistants |
| 2025 | Build for me. | Build systems without mastering programming |
| 2026 | Work for me. | Delegate work to AI |
| Dec 2026 | Operate it for me. | Let AI operate the computer |
| 2027? | Solve problems and improve on your own. | Delegate entire objectives (hypothesis) |

Each phase has a date and a source in [LINHA.md](LINHA.md). The year reflects when it became a topic of widespread discussion.

## 📖 User guide

Read the full guide, including the overview and step-by-step instructions, at **https://linnoff88-dev.github.io/arckhe-roadmap2027/guia/en/**

🎬 Video: https://www.youtube.com/watch?v=o1Z4W34C-PM

## 🛠️ Build from scratch

Go from an empty folder to a working kit with the Claude Code or Codex prompts in **[PLAYBOOK.md](PLAYBOOK.md)**.

## The process from start to finish

| Step | What to do | Command | Who |
|---|---|---|---|
| 1 | View the 2022 → 2027 timeline | `python3 -m kit linha` | 🧠 You |
| 2 | Answer the 7 questions to find out which year of AI you’re in | `python3 -m kit meuano` | 🧠 You + ⚙️ kit |
| 3 | Take the suggested next step and try the ARCKHÉ AI project for that phase | The link shown by the kit | 🧠 You |
| 4 | See where we’re headed in 2027, 2028, and 2030 | `python3 -m kit horizonte` | 🧠 You |
| 5 | If you don’t have a terminal, paste the prompt into your AI. It will ask the questions and create a 4-week plan | `python3 -m kit pedido` | 🤖 Your AI |
| 6 | Assess your tasks one by one using levels AL1–AL5 | [Escada 2028](https://linnoff88-dev.github.io/arckhe-roadmap2027/guia/) | 🧠 You + 🤖 AI |
| 7 | Take the assessment again in 3 months to see if you’ve moved up a phase | `python3 -m kit meuano` | 🧠 You |

## Get started in 1 minute

```bash
git clone https://github.com/linnoff88-dev/arckhe-roadmap2027 && cd roadmap2027
python3 -m kit meuano                       # 7 questions, answer s or n
python3 -m kit meuano --respostas sssnnnn   # same assessment with answers supplied upfront
python3 -m kit horizonte
python3 -m unittest discover -s tests       # 19 tests
```

Example output

```
Você vive em: 2024  (Aprenda sobre o meu negócio.)  · nível AL2
O mundo está em dez/2026: faltam 3 passo(s) para você chegar lá.
Próximo passo (2025, "Construa para mim."): Peça a um agente de código (Claude Code ou Codex) uma ferramenta
pequena que você usaria amanhã, e confira o que ele fez.
```

## What’s inside

| File or command | What it contains or does |
|---|---|
| `kit/dados.py` | The single source for the 7 phases, their dated milestones and sources, the questions, the next steps, and the outlook for 2027, 2028, and 2030 |
| `python3 -m kit linha` | Shows the timeline and the AL level for each phase |
| `python3 -m kit meuano` | Asks 7 questions and tells you your “AI year,” how many steps remain, and what to do next |
| `python3 -m kit horizonte` | Shows who predicted what for 2027, 2028, and 2030, when they made their predictions, and what ARCKHÉ AI already has |
| `python3 -m kit pedido` | Gives you a prompt to paste into Claude, ChatGPT, or Gemini |
| `LINHA.md` | The same content in text form, with source links. Generate it with `python3 -m kit markdown > LINHA.md` |

## How the kit determines your year

- Your year is the **last consecutive phase** you’ve reached in practice. If you build systems (2025) but don’t have an assistant
  that uses your work documents (2024), you’re in 2023. The kit tells you which step you skipped.
- The world is at **December 2026** (Skydive and AI agents that operate PCs). The kit counts how many phases you have left to get there.
- The AL levels come from [Escada 2028](https://github.com/linnoff88-dev/futuro2028). ARCKHÉ AI mapped each year to a level.
  The link between 2027 and AL6 is a hypothesis. The forecasts for 2028 and 2030 come from third parties and include their names and dates.

## Sources

Launches and milestones are documented by OpenAI (ChatGPT, GPT-4, GPTs, GPT Store, GPT-4o, Codex, Skydive), Anthropic (MCP, Claude Code),
Wikipedia (vibe coding), and TechTarget (OpenClaw). Forecasts come from the AI Futures Project (November 10, 2026) and Bill Gates (Decoder).
All source links are in [LINHA.md](LINHA.md).

Find free projects and courses at https://arckhe · MIT License.