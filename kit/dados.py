"""A linha do tempo 2022 → 2027: fonte única do kit (LINHA.md, guia e vídeos saem daqui).

Regras de conteúdo:
- Toda data de lançamento tem fonte primária ou cobertura conferida (campo `fonte`).
- O "ano" de cada fase é o ano do HYPE (quando virou assunto de todo mundo), não só a data do lançamento.
- Os níveis AL são da Escada 2028 (https://github.com/linnoff88-dev/futuro2028). A ligação ano → nível é leitura do ARCKHÉ AI.
- 2027 e AL6 são HIPÓTESE, não previsão com data.
"""

ESCADA = {
    "AL1": "manual: você faz tudo",
    "AL2": "assistido: a IA ajuda, você faz",
    "AL3": "a IA faz e você aprova",
    "AL4": "você só confere (delegação supervisionada)",
    "AL5": "a IA cuida e chama você",
    "AL6": "a IA melhora o próprio processo (hipótese)",
}

ERAS = [
    {
        "id": "2022",
        "ano": "2022",
        "comando": "Responda para mim.",
        "verbo": "Responda",
        "hype": "ChatGPT",
        "desejo": "Conversar com a IA",
        "al": "AL2",
        "marcos": [
            ("30/11/2022", "OpenAI lança o ChatGPT", "https://openai.com/index/chatgpt/"),
        ],
        "pergunta": "Você conversa com uma IA (ChatGPT, Claude ou Gemini) pelo menos uma vez por semana?",
        "proximo": "Abra uma IA de conversa e peça uma coisa real do seu trabalho desta semana, não uma curiosidade.",
        "arckhe": [],
    },
    {
        "id": "2023",
        "ano": "2023",
        "comando": "Produza para mim.",
        "verbo": "Produza",
        "hype": "Engenharia de prompt e IA generativa",
        "desejo": "Produzir conteúdo",
        "al": "AL2",
        "marcos": [
            ("14/03/2023", "OpenAI lança o GPT-4", "https://openai.com/index/gpt-4-research/"),
            ("06/11/2023", "OpenAI anuncia os GPTs personalizados", "https://openai.com/index/introducing-gpts/"),
        ],
        "pergunta": "Você usa pedidos bem montados (com contexto, exemplo e formato) para produzir texto, imagem ou planilha do trabalho?",
        "proximo": "Monte um pedido com contexto, exemplo e formato de saída, e guarde os que funcionam numa pasta de pedidos.",
        "arckhe": [("Prompts 10x", "https://linnoff88-dev.github.io/arckhe-roadmap2027/guia/")],
    },
    {
        "id": "2024",
        "ano": "2024",
        "comando": "Aprenda sobre o meu negócio.",
        "verbo": "Aprenda",
        "hype": "GPTs personalizados, RAG e automações",
        "desejo": "Criar assistentes especializados",
        "al": "AL2",
        "marcos": [
            ("10/01/2024", "Abre a loja de GPTs (GPT Store)", "https://openai.com/index/introducing-the-gpt-store/"),
            ("13/05/2024", "GPT-4o: a IA vê e ouve em tempo real", "https://openai.com/index/hello-gpt-4o/"),
            ("25/11/2024", "Anthropic lança o MCP, o padrão para ligar a IA às ferramentas", "https://www.anthropic.com/news/model-context-protocol"),
        ],
        "pergunta": "Você tem um assistente que já conhece os documentos do seu trabalho (um GPT, um Projeto do Claude, um NotebookLM)?",
        "proximo": "Crie um assistente com 3 a 5 documentos do seu trabalho e faça a ele as perguntas que os clientes fazem a você.",
        "arckhe": [("Nod, o agente pessoal da n8n", "https://linnoff88-dev.github.io/arckhe-roadmap2027/guia/")],
    },
    {
        "id": "2025",
        "ano": "2025",
        "comando": "Construa para mim.",
        "verbo": "Construa",
        "hype": "Vibe coding, MCP e agentes de código",
        "desejo": "Criar sistemas sem dominar programação",
        "al": "AL3",
        "marcos": [
            ("02/02/2025", "Andrej Karpathy dá nome ao vibe coding", "https://en.wikipedia.org/wiki/Vibe_coding"),
            ("24/02/2025", "Anthropic mostra o Claude Code", "https://www.anthropic.com/news/claude-3-7-sonnet"),
            ("16/05/2025", "OpenAI lança o Codex na nuvem", "https://openai.com/index/introducing-codex/"),
        ],
        "pergunta": "Você já criou um site, sistema ou automação descrevendo o que queria em português, sem escrever o código?",
        "proximo": "Peça a um agente de código (Claude Code ou Codex) uma ferramenta pequena que você usaria amanhã, e confira o que ele fez.",
        "arckhe": [("Vibe Coding na Prática (curso)", "https://linnoff88-dev.github.io/arckhe-roadmap2027/vibe-coding/")],
    },
    {
        "id": "2026",
        "ano": "2026",
        "comando": "Trabalhe para mim.",
        "verbo": "Trabalhe",
        "hype": "OpenClaw, os 'Jarvis' e o sistema operacional de agentes",
        "desejo": "Delegar trabalho à IA",
        "al": "AL4",
        "marcos": [
            ("jan–fev/2026", "OpenClaw, agente aberto que roda na sua máquina, vira febre no GitHub",
             "https://www.techtarget.com/it-strategy/feature/OpenClaw-and-Moltbook-explained-The-latest-AI-agent-craze"),
        ],
        "pergunta": "Você tem um agente que trabalha sozinho (agendado ou num servidor) e chama você só quando precisa?",
        "proximo": "Escolha uma rotina semanal que dá para conferir (relatório, resumo, cobrança de pendência) e deixe um agente fazer, com você conferindo.",
        "arckhe": [("/os-agentes: monte o seu sistema de agentes", "https://linnoff88-dev.github.io/arckhe-roadmap2027/guia/"),
                  ("Painel do seu Jarvis", "https://linnoff88-dev.github.io/arckhe-roadmap2027/guia/")],
    },
    {
        "id": "dez2026",
        "ano": "dez/2026",
        "comando": "Opere por mim.",
        "verbo": "Opere",
        "hype": "Skydive, Hover e os operadores de PC",
        "desejo": "Deixar a IA operar o computador",
        "al": "AL4",
        "marcos": [
            ("14/12/2026", "OpenAI lança o Skydive: a IA vê a tela, clica e digita por você",
             "https://deploymentsafety.openai.com/gpt-6-1-terra/skydive"),
            ("dez/2026", "Surgem operadores abertos e grátis, como o Hover (MIT)", "https://linnoff88-dev.github.io/arckhe-roadmap2027/guia/"),
        ],
        "pergunta": "Você já testou, num ambiente separado, uma IA que mexe nas telas do computador por você?",
        "proximo": "Antes de soltar um operador nos seus arquivos, teste-o numa bancada de mentira e veja o que ele faria.",
        "arckhe": [("Skydive ou Skynet? (bancada de teste)", "https://linnoff88-dev.github.io/arckhe-roadmap2027/guia/"),
                  ("Hover, o operador aberto", "https://linnoff88-dev.github.io/arckhe-roadmap2027/guia/")],
    },
    {
        "id": "2027",
        "ano": "2027?",
        "comando": "Resolva e melhore sozinho.",
        "verbo": "Aprimore-se",
        "hype": "Sistemas autônomos e autoaperfeiçoamento (hipótese)",
        "desejo": "Delegar objetivos completos",
        "al": "AL5",
        "hipotese": True,
        "marcos": [],
        "pergunta": "Você já entrega um OBJETIVO inteiro (não uma tarefa) e a IA volta com o resultado e com o que mudaria no próprio processo?",
        "proximo": "Escreva um objetivo com o critério de pronto e as regras que a IA não pode mudar, e guarde a última palavra com você.",
        "arckhe": [("Controle AL6: quem decide é você", "https://linnoff88-dev.github.io/arckhe-roadmap2027/guia/"),
                  ("Placar 2027: as previsões com data de conferir", "https://linnoff88-dev.github.io/arckhe-roadmap2027/guia/")],
    },
]

# Para onde vamos: PREVISÕES (de quem, quando) e o que o ARCKHÉ AI já tem para cada horizonte.
# Nada aqui é fato: cada linha diz quem previu e a data da previsão.
HORIZONTE = [
    {
        "ano": "2027",
        "titulo": "A IA começa a pesquisar a própria IA",
        "previsoes": [
            ("AI Futures Project (autores do AI 2027), 10/11/2026",
             "todos os autores passaram a ver como provável, em 2027, um pesquisador de IA sobre-humano",
             "https://linnoff88-dev.github.io/arckhe-roadmap2027/guia/"),
        ],
        "arckhe": [("Placar 2027: 10 previsões com data de conferir", "https://linnoff88-dev.github.io/arckhe-roadmap2027/guia/"),
                  ("Relógio 2027: refaça as contas e meça a sua semana", "https://linnoff88-dev.github.io/arckhe-roadmap2027/guia/"),
                  ("Controle AL6: a IA melhora, quem decide é você", "https://linnoff88-dev.github.io/arckhe-roadmap2027/guia/")],
        "voce": "Entregar objetivos com critério de pronto e manter as travas que a IA não pode mudar.",
    },
    {
        "ano": "2028",
        "titulo": "O trabalho de escritório na mira",
        "previsoes": [
            ("AI Futures Project, 10/11/2026",
             "de 35% a 65% de chance de uma IA que automatiza todo o trabalho de escritório antes de 2028",
             "https://linnoff88-dev.github.io/arckhe-roadmap2027/guia/"),
        ],
        "arckhe": [("Escada 2028: descubra o seu degrau AL1–AL5", "https://linnoff88-dev.github.io/arckhe-roadmap2027/guia/"),
                  ("Alerta IA 2028: a IA que melhora a si mesma", "https://linnoff88-dev.github.io/arckhe-roadmap2027/ia2028alerta/")],
        "voce": "Estar do lado de quem comanda a IA: cada tarefa sua um degrau acima.",
    },
    {
        "ano": "2030",
        "titulo": "As profissões de quem comanda a IA",
        "previsoes": [
            ("Bill Gates, entrevista ao Decoder (The Verge)",
             "uma transição de uns 20 anos, com IA e robôs, com ganhadores e perdedores",
             "https://linnoff88-dev.github.io/arckhe-roadmap2027/guia/"),
        ],
        "arckhe": [("Profissional 2030: consultor, auditor, mentor e treinador de IA", "https://linnoff88-dev.github.io/arckhe-roadmap2027/profissional-2030/"),
                  ("PHA 2030: preparar pessoas e empresas para adotar IA", "https://linnoff88-dev.github.io/arckhe-roadmap2027/pha2030-aula/"),
                  ("Revolução 2·20: os prazos de Gates", "https://linnoff88-dev.github.io/arckhe-roadmap2027/guia/")],
        "leitura": "Leitura do ARCKHÉ AI: 2030 fica no começo dessa transição, não no fim.",
        "voce": "Ter um papel que a IA não ocupa sozinha: decidir, conferir, ensinar e responder pelo resultado.",
    },
]

ESCADA_LINK ="https://linnoff88-dev.github.io/arckhe-roadmap2027/guia/"
REPO = "https://github.com/linnoff88-dev/arckhe-roadmap2027"
GUIA = "https://linnoff88-dev.github.io/arckhe-roadmap2027/guia/"
HOJE = "dez2026"  # onde o mundo está (20/12/2026)


def era(eid):
    for e in ERAS:
        if e["id"] == eid:
            return e
    raise KeyError(eid)


def indice(eid):
    return [e["id"] for e in ERAS].index(eid)
