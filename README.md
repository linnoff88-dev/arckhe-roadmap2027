# Roadmap 2027 — da conversa à ação

[![Roadmap 2027: você ainda só conversa com a IA?](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-roadmap2027/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

Você ainda só conversa com a IA? Em quatro anos ela passou de **responder** para **trabalhar e operar o computador por você**.
O Roadmap 2027 é um kit grátis do ARCKHÉ AI que mostra o que fizemos com a IA, ano a ano, de 2022 a dezembro de 2026,
diz **em que ano da IA você parou** e qual é o próximo passo, e mostra para onde vamos em 2027, 2028 e 2030.

| Ano | O comando da época | O que desejávamos |
|---|---|---|
| 2022 | Responda para mim. | Conversar com a IA |
| 2023 | Produza para mim. | Produzir conteúdo |
| 2024 | Aprenda sobre o meu negócio. | Criar assistentes especializados |
| 2025 | Construa para mim. | Criar sistemas sem dominar programação |
| 2026 | Trabalhe para mim. | Delegar trabalho à IA |
| dez/2026 | Opere por mim. | Deixar a IA operar o computador |
| 2027? | Resolva e melhore sozinho. | Delegar objetivos completos (hipótese) |

Cada fase tem data e fonte em [LINHA.md](LINHA.md). O ano é o ano do hype, quando virou assunto de todo mundo.

## 📖 Guia de uso

Guia completo (landing + passo a passo): **https://linnoff88-dev.github.io/arckhe-roadmap2027/guia/**

🎬 Vídeo: https://www.youtube.com/watch?v=o1Z4W34C-PM

## 🛠️ Construir do zero

Da pasta vazia ao kit funcionando, com os prompts para o Claude Code ou o Codex: **[PLAYBOOK.md](PLAYBOOK.md)**.

## O processo, do início ao fim

| passo | o quê | comando | quem |
|---|---|---|---|
| 1 | Ver a linha do tempo 2022 → 2027 | `python3 -m kit linha` | 🧠 você |
| 2 | Responder as 7 perguntas e ver em que ano da IA você vive | `python3 -m kit meuano` | 🧠 você + ⚙️ kit |
| 3 | Fazer o próximo passo indicado (e o projeto ARCKHÉ AI daquela fase) | o link que o kit mostra | 🧠 você |
| 4 | Ver para onde vamos: 2027, 2028 e 2030 | `python3 -m kit horizonte` | 🧠 você |
| 5 | Sem terminal? Colar o pedido na sua IA, que faz as perguntas e o plano de 4 semanas | `python3 -m kit pedido` | 🤖 sua IA |
| 6 | Diagnóstico tarefa por tarefa (degraus AL1–AL5) | [Escada 2028](https://linnoff88-dev.github.io/arckhe-roadmap2027/guia/) | 🧠 você + 🤖 IA |
| 7 | Refazer daqui a 3 meses e ver se subiu uma fase | `python3 -m kit meuano` | 🧠 você |

## Começar em 1 minuto

```bash
git clone https://github.com/linnoff88-dev/arckhe-roadmap2027 && cd roadmap2027
python3 -m kit meuano                       # 7 perguntas, responda s ou n
python3 -m kit meuano --respostas sssnnnn   # o mesmo, sem perguntar
python3 -m kit horizonte
python3 -m unittest discover -s tests       # 19 testes
```

Saída de exemplo:

```
Você vive em: 2024  (Aprenda sobre o meu negócio.)  · nível AL2
O mundo está em dez/2026: faltam 3 passo(s) para você chegar lá.
Próximo passo (2025, "Construa para mim."): Peça a um agente de código (Claude Code ou Codex) uma ferramenta
pequena que você usaria amanhã, e confira o que ele fez.
```

## O que tem dentro

| arquivo | o quê |
|---|---|
| `kit/dados.py` | a fonte única: 7 fases com marcos datados e fonte, as perguntas, o próximo passo e o horizonte 2027/2028/2030 |
| `python3 -m kit linha` | a linha do tempo, com o nível AL de cada fase |
| `python3 -m kit meuano` | as 7 perguntas → o seu "ano da IA", quantos passos faltam e o próximo |
| `python3 -m kit horizonte` | 2027, 2028 e 2030: quem previu o quê, quando, e o que o ARCKHÉ AI já tem |
| `python3 -m kit pedido` | o pedido para colar no Claude, ChatGPT ou Gemini |
| `LINHA.md` | o mesmo conteúdo em texto, com os links das fontes (gerado: `python3 -m kit markdown > LINHA.md`) |

## Como o kit decide o seu ano

- O seu ano é a **última fase em sequência** que você já faz. Quem cria sistemas (2025) mas não tem um assistente
  com os documentos do trabalho (2024) fica em 2023, e o kit avisa o degrau que você pulou.
- O mundo está em **dezembro de 2026** (Skydive e operadores de PC). A conta mostra quantas fases faltam até lá.
- Os níveis AL são da [Escada 2028](https://github.com/linnoff88-dev/arckhe-futuro2028). Ligar cada ano a um nível é leitura do
  ARCKHÉ AI. 2027 e o AL6 são hipótese; 2028 e 2030 são previsões de terceiros, com nome e data.

## Fonte

Lançamentos: OpenAI (ChatGPT, GPT-4, GPTs, GPT Store, GPT-4o, Codex, Skydive), Anthropic (MCP, Claude Code),
Wikipedia (vibe coding), TechTarget (OpenClaw). Previsões: AI Futures Project (10/11/2026) e Bill Gates (Decoder).
Links completos em [LINHA.md](LINHA.md).

Projetos e cursos gratuitos: https://github.com/linnoff88-dev/arckhe-roadmap2027 · Licença MIT.
