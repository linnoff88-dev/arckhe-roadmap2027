"""Comandos do Roadmap 2027. Só Python 3, nada sai da sua máquina."""
from .dados import ERAS, HORIZONTE, ESCADA, ESCADA_LINK, GUIA, HOJE, indice


def linha():
    out = ["DA CONVERSA À AÇÃO — o que fizemos com a IA (2022 → dez/2026) e para onde vamos", ""]
    for e in ERAS:
        tag = "  (hipótese)" if e.get("hipotese") else ""
        out.append(f"{e['ano']:>9}  {e['comando']:<30} {e['hype']}{tag}")
        out.append(f"{'':>9}  desejo: {e['desejo']} · nível {e['al']} ({ESCADA[e['al']]})")
        for data, oque, _ in e["marcos"]:
            out.append(f"{'':>9}  · {data}: {oque}")
        out.append("")
    out.append("A ligação ano → nível AL é leitura do ARCKHÉ AI (escada AL1–AL5 da Escada 2028). AL6 = hipótese.")
    return "\n".join(out)


def horizonte():
    out = ["PARA ONDE VAMOS — 2027, 2028, 2030 (previsões, com quem previu e quando)", ""]
    for h in HORIZONTE:
        out.append(f"{h['ano']}: {h['titulo']}")
        for quem, oque, _ in h["previsoes"]:
            out.append(f"  previsão · {quem}: {oque}")
        if h.get("leitura"):
            out.append(f"  {h['leitura']}")
        out.append(f"  você: {h['voce']}")
        for nome, url in h["arckhe"]:
            out.append(f"  ARCKHÉ AI · {nome}: {url}")
        out.append("")
    out.append("Previsão não é fato. Confira a data de cada uma no Placar 2027.")
    return "\n".join(out)


def avaliar(respostas):
    """respostas: lista de bool, uma por era, na ordem de ERAS.

    O seu "ano da IA" é o último ano em sequência que você já faz (sem pular degrau).
    Devolve dict com ano, era seguinte, distância até hoje e o próximo passo.
    """
    if len(respostas) != len(ERAS):
        raise ValueError(f"preciso de {len(ERAS)} respostas, recebi {len(respostas)}")
    ate = -1
    for i, r in enumerate(respostas):
        if r:
            ate = i
        else:
            break
    pulos = [ERAS[i]["ano"] for i, r in enumerate(respostas) if r and i > ate + 1]
    hoje = indice(HOJE)
    atual = ERAS[ate] if ate >= 0 else None
    seguinte = ERAS[ate + 1] if ate + 1 < len(ERAS) else None
    atras = max(0, hoje - ate)
    return {
        "ano": atual["ano"] if atual else "antes de 2022",
        "comando": atual["comando"] if atual else "—",
        "al": atual["al"] if atual else "AL1",
        "seguinte": seguinte,
        "atras": atras,
        "adiantado": ate > hoje,
        "pulos": pulos,
    }


def relatorio(res):
    out = [f"Você vive em: {res['ano']}  ({res['comando']})  · nível {res['al']}"]
    if res["adiantado"]:
        out.append("Você já está à frente do mundo: entrega objetivos inteiros. Cuide das travas (Controle AL6).")
    elif res["atras"] == 0:
        out.append("Você está em dia com dezembro de 2026.")
    else:
        out.append(f"O mundo está em dez/2026: faltam {res['atras']} passo(s) para você chegar lá.")
    if res["pulos"]:
        out.append(f"Você já faz coisas de {', '.join(res['pulos'])}, mas pulou um degrau antes: firme o degrau que faltou primeiro.")
    s = res["seguinte"]
    if s:
        out.append(f"Próximo passo ({s['ano']}, \"{s['comando']}\"): {s['proximo']}")
        for nome, url in s["arckhe"]:
            out.append(f"  Comece por: {nome} — {url}")
    out.append(f"Diagnóstico tarefa por tarefa: Escada 2028 — {ESCADA_LINK}")
    return "\n".join(out)


PEDIDO = """Leia o Roadmap 2027 do ARCKHÉ AI: {guia}
São 7 fases da IA, de 2022 a 2027: Responda (2022), Produza (2023), Aprenda sobre o meu negócio (2024),
Construa (2025), Trabalhe (2026), Opere (dez/2026) e Resolva e melhore sozinho (2027, hipótese).

1. Me faça, uma de cada vez, as 7 perguntas do kit (uma por fase) e espere eu responder sim ou não.
2. Diga em que "ano da IA" eu vivo: o último ano em sequência que eu já faço, sem pular fase.
3. Monte um plano de 4 semanas para eu subir UMA fase, com uma ação por semana, usando coisas do meu trabalho.
4. Marque o que não pode sair sem eu conferir (dinheiro, contrato, dado de cliente, o que não dá para desfazer).
Use linguagem simples. Não trate previsão como fato e não invente número.

As 7 perguntas:
{perguntas}"""


def pedido():
    perguntas = "\n".join(f"- {e['ano']}: {e['pergunta']}" for e in ERAS)
    return PEDIDO.format(guia=GUIA, perguntas=perguntas)


def markdown():
    """Gera o LINHA.md (fonte única → texto com links)."""
    out = ["# Linha do tempo da IA: da conversa à ação (2022 → 2030)", "",
           "Gerado por `python3 -m kit markdown` a partir de `kit/dados.py`. O ano de cada fase é o ano do hype.",
           "A ligação ano → nível AL é leitura do ARCKHÉ AI; 2027 e AL6 são hipótese.", "",
           "## O que fizemos", "",
           "| Ano | Comando | Hype | O que desejávamos | Nível |", "|---|---|---|---|---|"]
    for e in ERAS:
        out.append(f"| {e['ano']} | {e['comando']} | {e['hype']} | {e['desejo']} | {e['al']} |")
    out += ["", "## Marcos com fonte", ""]
    for e in ERAS:
        for data, oque, url in e["marcos"]:
            out.append(f"- **{data}** — {oque} ([fonte]({url}))")
    out += ["", "## Para onde vamos (previsões)", ""]
    for h in HORIZONTE:
        out.append(f"### {h['ano']}: {h['titulo']}")
        for quem, oque, url in h["previsoes"]:
            out.append(f"- Previsão de {quem}: {oque} ([ver]({url}))")
        if h.get("leitura"):
            out.append(f"- {h['leitura']}")
        out.append(f"- **Você:** {h['voce']}")
        for nome, url in h["arckhe"]:
            out.append(f"- ARCKHÉ AI: [{nome}]({url})")
        out.append("")
    out += ["## O que o ARCKHÉ AI já tem para cada fase", ""]
    for e in ERAS:
        for nome, url in e["arckhe"]:
            out.append(f"- {e['ano']}: [{nome}]({url})")
    return "\n".join(out) + "\n"
