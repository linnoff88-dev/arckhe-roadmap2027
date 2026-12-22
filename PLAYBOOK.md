# PLAYBOOK — Roadmap 2027, da pasta vazia ao kit funcionando

Guia para quem não programa: https://linnoff88-dev.github.io/arckhe-roadmap2027/guia/ · Uso do kit: [README.md](README.md)

## 1. O que você vai construir

Um kit em Python puro que diz **em que "ano da IA" a pessoa parou** (2022 → dez/2026 → 2027?) e qual é o próximo passo.
Tudo sai de uma fonte única (`kit/dados.py`); os comandos só leem essa fonte. Roda no terminal, sem internet e sem
biblioteca externa.

```
kit/dados.py  ──►  kit/roadmap.py  ──►  python3 -m kit linha | horizonte | meuano | pedido | markdown
 (7 fases,          (linha, horizonte,          │
  marcos, perguntas, avaliar, relatorio,        └─► LINHA.md (gerado)
  horizonte)        pedido, markdown)
                         ▲
                tests/test_kit.py (19 testes)
```

## 2. Antes de começar

- Python 3.8 ou mais novo (testado com Python 3.12, Linux, em 20/12/2026). Nenhum `pip install`.
- Custo: zero. Nada chama API.
- Opcional: Claude Code ou Codex para escrever os arquivos pelos prompts abaixo.

## 3. A árvore final

```
roadmap2027/
├── kit/
│   ├── __init__.py      vazio: marca a pasta como pacote
│   ├── dados.py         a fonte única: ESCADA (AL1–AL6), ERAS (7 fases), HORIZONTE (2027/2028/2030), links
│   ├── roadmap.py       a lógica: linha(), horizonte(), avaliar(), relatorio(), pedido(), markdown()
│   └── __main__.py      a linha de comando: python3 -m kit <comando>
├── tests/test_kit.py    19 testes (dados, regra do "ano", linha de comando, LINHA.md em dia)
├── LINHA.md             gerado por python3 -m kit markdown
└── guia/                a página (landing + guia), sem nenhum comando
```

## 4. Passos

### Passo 1 — A pasta e o pacote · 🧠 você

```bash
mkdir -p ~/projetos/arckhe-roadmap2027/kit ~/projetos/arckhe-roadmap2027/tests && cd ~/projetos/roadmap2027
touch kit/__init__.py
```

Conferência: `ls kit` → `__init__.py`

### Passo 2 — A fonte única `kit/dados.py` · 🤖 Claude Code/Codex + 🧠 você confere as fontes

Arquivo completo no repo: [`kit/dados.py`](kit/dados.py) (194 linhas). A forma de cada fase:

```python
{
    "id": "2025", "ano": "2025", "comando": "Construa para mim.", "verbo": "Construa",
    "hype": "Vibe coding, MCP e agentes de código", "desejo": "Criar sistemas sem dominar programação",
    "al": "AL3",
    "marcos": [("02/02/2025", "Andrej Karpathy dá nome ao vibe coding", "https://en.wikipedia.org/wiki/Vibe_coding"), ...],
    "pergunta": "Você já criou um site, sistema ou automação descrevendo o que queria em português, sem escrever o código?",
    "proximo": "Peça a um agente de código (Claude Code ou Codex) uma ferramenta pequena que você usaria amanhã, e confira o que ele fez.",
    "arckhe": [("Vibe Coding na Prática (curso)", "https://linnoff88-dev.github.io/arckhe-roadmap2027/vibe-coding/")],
},
```

Regras do arquivo: toda data tem fonte `https://`; o ano é o do **hype**; só a fase 2027 fica sem marco e leva
`"hipotese": True`; `HOJE = "dez2026"` diz onde o mundo está; cada item de `HORIZONTE` diz **quem previu e quando**.

Prompt:

```
Crie kit/dados.py com: ESCADA (AL1..AL6, AL6 = hipótese), ERAS (7 fases na ordem 2022, 2023, 2024, 2025, 2026,
dez/2026, 2027?) com os campos id, ano, comando, verbo, hype, desejo, al, marcos (data, o quê, url https),
pergunta (sim/não, sobre o que a pessoa já faz), proximo (uma ação concreta) e arckhe (nome, url github.io);
HORIZONTE para 2027, 2028 e 2030 com previsoes (quem e quando, o quê, url), arckhe e voce; HOJE = "dez2026";
as funções era(eid) e indice(eid). Não invente data: deixe TODO onde eu preciso conferir a fonte.
```

Conferência: `python3 -c "from kit.dados import ERAS; print(len(ERAS))"` → `7`

### Passo 3 — A lógica `kit/roadmap.py` · 🤖 Claude Code/Codex

Arquivo completo: [`kit/roadmap.py`](kit/roadmap.py) (126 linhas). O que importa é a regra do ano:

```python
ate = -1
for i, r in enumerate(respostas):
    if r:
        ate = i
    else:
        break          # o ano é a última fase EM SEQUÊNCIA; sim depois de um não vira "pulo"
pulos = [ERAS[i]["ano"] for i, r in enumerate(respostas) if r and i > ate + 1]
atras = max(0, indice(HOJE) - ate)
```

Prompt:

```
Crie kit/roadmap.py lendo só kit/dados.py: linha() (a linha do tempo com nível AL e marcos), horizonte()
(previsões com quem previu e quando), avaliar(respostas) (7 bools; o ano é a última fase em sequência; devolve ano,
comando, al, seguinte, atras até HOJE, adiantado, pulos; ValueError se não forem 7), relatorio(res),
pedido() (texto para colar na IA com as 7 perguntas) e markdown() (gera o LINHA.md). Não trate previsão como fato.
```

Conferência: `python3 -c "from kit.roadmap import avaliar; print(avaliar([True]*3+[False]*4)['ano'])"` → `2024`

### Passo 4 — A linha de comando `kit/__main__.py` · 🤖 Claude Code/Codex

Arquivo completo: [`kit/__main__.py`](kit/__main__.py) (52 linhas): `argparse` com os subcomandos `linha`,
`horizonte`, `meuano [--respostas sssnnnn]`, `pedido` e `markdown`; resposta inválida sai com código 2.

Conferência:

```
python3 -m kit meuano --respostas sssnnnn
→ Você vive em: 2024  (Aprenda sobre o meu negócio.)  · nível AL2
  O mundo está em dez/2026: faltam 3 passo(s) para você chegar lá.
python3 -m kit meuano --respostas xyz ; echo $?   → 2
```

### Passo 5 — O LINHA.md gerado · ⚙️ script

```bash
python3 -m kit markdown > LINHA.md
```

Conferência: `head -1 LINHA.md` → `# Linha do tempo da IA: da conversa à ação (2022 → 2030)`

### Passo 6 — Os testes `tests/test_kit.py` · 🤖 Claude Code/Codex

Arquivo completo: [`tests/test_kit.py`](tests/test_kit.py) (128 linhas). Três grupos: **Dados** (7 fases em ordem,
todo marco com data e fonte https, só 2027 sem marco e marcado como hipótese, níveis que não descem, horizonte com
quem previu), **Avaliar** (nenhum sim, parou em 2023, em dia com dezembro, tudo sim, degrau pulado, quantidade errada)
e **Cli** (cada comando, resposta inválida, pedido com 7 perguntas, LINHA.md igual ao `markdown`).

```bash
python3 -m unittest discover -s tests
```

Conferência: → `Ran 19 tests ... OK`

### Passo 7 — O guia · 🤖 skill `projetos-landing-guia`

A página `guia/` (PT, `en/`, `es/`) reescreve o conteúdo do `kit/dados.py` para quem não usa terminal, com as
7 perguntas rodando no navegador. Mudou `dados.py` → rode o passo 5 e atualize o guia no mesmo commit.

## 5. Agendamento e monitoramento

Não há agendamento: o kit roda quando a pessoa pede. A manutenção é editorial — quando surgir uma fase nova ou um
marco novo, edite `kit/dados.py`, rode o passo 5 e o passo 6. O teste `test_markdown_bate_com_linha_md` falha se o
LINHA.md ficou velho.

## 6. Quando der errado

| Sintoma | Correção |
|---|---|
| `test_markdown_bate_com_linha_md` falha | `python3 -m kit markdown > LINHA.md` |
| `test_todo_marco_tem_data_e_fonte_https` falha | o marco novo ficou sem link `https://`; ache a fonte ou tire o marco |
| `--respostas` sai com código 2 | são 7 letras `s` ou `n`, na ordem 2022 → 2027 |

## 7. Próximos passos

- Outra área (saúde, direito, educação): troque `ERAS` e `HORIZONTE` em `kit/dados.py`; a lógica e os testes servem iguais.
- Daqui a 3 meses: rode `python3 -m kit meuano` de novo e veja se subiu uma fase.
