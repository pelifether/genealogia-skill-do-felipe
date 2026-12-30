#!/usr/bin/env python3
"""Confere os dados da família e monta a página, um arquivo HTML que abre sem internet.

  python3 ferramentas/montar.py minha-familia/familia.json minha-familia/arvore.html
  python3 ferramentas/montar.py familia.json parentes.html --compartilhar   (esconde o nome de quem está vivo)
  python3 ferramentas/montar.py familia.json --so-conferir

As imagens citadas no JSON são procuradas ao lado dele e vão embutidas na página.
O formato do JSON está em referencias/09-pagina.md. Só usa a biblioteca padrão do Python.
"""
import argparse
import base64
import datetime
import html
import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent.parent
NIVEIS = ("provado", "certo", "provavel", "familia", "pista")
HOJE = datetime.date.today().year
VIVO = 110
INF = float("inf")
QUANDO = ("antes", "depois")
CRIACAO = ("adocao", "registro", "socioafetiva", "criacao")
VIA = ("mar", "terra", "ar")
TIPOS_FATO = ("nascimento", "batismo", "casamento", "morte", "navio", "mudanca", "casa", "terra", "trabalho",
              "estudo", "guerra", "justica", "liberdade", "papel")
TIPOS = {".jpg": "jpeg", ".jpeg": "jpeg", ".png": "png", ".webp": "webp", ".gif": "gif"}


def ano(p, campo):
    return (p.get(campo) or {}).get("ano")


def faixa(p, campo):
    """(primeiro, último) ano possível. "antes" e "depois" deixam um lado aberto."""
    e = p.get(campo) or {}
    a = e.get("ano")
    if not isinstance(a, int):
        return -INF, INF
    return (-INF if e.get("quando") == "antes" else a), (INF if e.get("quando") == "depois" else a)


def tem_obito(p):
    """"Depois de 1925" só diz que a pessoa ainda vivia em 1925. Não é óbito."""
    m = p.get("morte") or {}
    return bool(m) and m.get("quando") != "depois"


def pode_estar_vivo(p):
    if p.get("vivo") or tem_obito(p):
        return bool(p.get("vivo"))
    limite, visto = HOJE - VIVO, ano(p, "morte")
    if isinstance(ano(p, "nasc"), int):
        return faixa(p, "nasc")[1] > limite
    return isinstance(visto, int) and visto > limite


def conferir(d):
    """Devolve (erros, avisos). Erro impede de montar. Aviso é para ler e decidir."""
    erros, avisos = [], []
    pessoas = d.get("pessoas") or []
    ids = [p.get("id") for p in pessoas]
    for i in sorted({str(i) for i in ids if ids.count(i) > 1}):
        erros.append(f"id repetido: {i}")
    por = {p.get("id"): p for p in pessoas}
    lugares = {l.get("id") for l in d.get("lugares", [])}
    docs = {x.get("id") for x in d.get("documentos", [])}
    if d.get("raiz") not in por:
        erros.append("'raiz' precisa ser o id de uma pessoa da lista")
    for l in d.get("lugares", []):
        if not all(isinstance(l.get(c), (int, float)) for c in ("lat", "lon")):
            erros.append(f"lugar {l.get('id')} sem lat e lon em número")
    for p in pessoas:
        n = p.get("nome") or p.get("id")
        if not p.get("id") or not p.get("nome"):
            erros.append(f"pessoa sem id ou sem nome: {n}")
            continue
        nasc, morte = ano(p, "nasc"), ano(p, "morte")
        for a in (nasc, morte, *(f.get("ano") for f in p.get("fatos", []))):
            if a is not None and not isinstance(a, int):
                erros.append(f"{n}: o ano {a!r} precisa ser número inteiro")
                break
        else:
            for c in ("nasc", "morte"):
                e = p.get(c) or {}
                if e.get("quando") and (e["quando"] not in QUANDO or not e.get("ano")):
                    erros.append(f"{n}, {c}: 'quando' é \"antes\" ou \"depois\", junto com o ano")
            (n0, n1), (m0, m1) = faixa(p, "nasc"), faixa(p, "morte")
            if m1 < n0 or m0 - n1 > VIVO:
                avisos.append(f"{n}: nasceu em {nasc} e morreu em {morte}")
            for f in p.get("fatos", []):
                a = f.get("ano")
                if a and (a < n0 or a > m1 + 1):
                    avisos.append(f"{n}: fato de {a} fora da vida ({f.get('texto', '')[:50]})")
        for alvo in [p.get("nasc") or {}, p.get("morte") or {}, *p.get("fatos", [])]:
            if alvo.get("lugar") and alvo["lugar"] not in lugares:
                erros.append(f"{n}: lugar desconhecido '{alvo['lugar']}'")
            if alvo.get("via") and alvo["via"] not in VIA:
                erros.append(f"{n}: 'via' é {', '.join(VIA)}. Veio '{alvo['via']}'")
            if alvo.get("tipo") and alvo["tipo"] not in TIPOS_FATO:
                erros.append(f"{n}: tipo de fato desconhecido '{alvo['tipo']}'. Use {', '.join(TIPOS_FATO)}, ou deixe sem")
            for x in alvo.get("docs", []):
                if x not in docs:
                    erros.append(f"{n}: documento desconhecido '{x}'")
        for q in ("pai", "mae"):
            if not p.get(q):
                continue
            g = por.get(p[q])
            if not g:
                erros.append(f"{n}: {q} desconhecido '{p[q]}'")
                continue
            l = p.get("ligacao_" + q) or {}
            nivel = l.get("nivel")
            if nivel not in NIVEIS:
                erros.append(f"{n}, {q}: diga o nível em ligacao_{q} ({', '.join(NIVEIS)})")
            for x in l.get("docs", []):
                if x not in docs:
                    erros.append(f"{n}, {q}: documento desconhecido '{x}'")
            if nivel == "provado" and not l.get("docs"):
                erros.append(f"{n}, {q}: 'provado' sem nenhum documento. Cite o papel ou baixe o nível")
            if nivel in ("provavel", "familia", "pista") and not l.get("falta"):
                avisos.append(f"{n}, {q}: diga em 'falta' que papel resolveria a dúvida")
            gn = ano(g, "nasc")
            if isinstance(nasc, int) and isinstance(gn, int):
                (n0, n1), (g0, g1) = faixa(p, "nasc"), faixa(g, "nasc")
                if n1 - g0 < 12 or n0 - g1 > (55 if q == "mae" else 80):
                    avisos.append(f"{n}: {q} ({g['nome']}) teria {nasc - gn} anos no nascimento"
                                  + (". Avó ou tia registrada como mãe? Veja referencias/11-adocao-e-nome-trocado.md" if q == "mae" and nasc - gn > 45 else ""))
            gm = ano(g, "morte")
            if isinstance(nasc, int) and isinstance(gm, int) and faixa(p, "nasc")[0] > faixa(g, "morte")[1] + (1 if q == "pai" else 0):
                avisos.append(f"{n}: nasceu em {nasc}, depois da morte de {g['nome']} ({gm})")
        for c in p.get("criacao", []):
            if c.get("id") not in por:
                erros.append(f"{n}: quem criou desconhecido '{c.get('id')}'")
            elif c["id"] in (p.get("pai"), p.get("mae")):
                erros.append(f"{n}: {por[c['id']]['nome']} está em 'criacao' e também como pai ou mãe. Escolha um")
            elif isinstance(nasc, int) and isinstance(ano(por[c["id"]], "nasc"), int) and faixa(por[c["id"]], "nasc")[0] > faixa(p, "nasc")[1]:
                avisos.append(f"{n}: {por[c['id']]['nome']}, em 'criacao', nasceu depois")
            if c.get("tipo") not in CRIACAO:
                erros.append(f"{n}: em 'criacao', diga o tipo ({', '.join(CRIACAO)})")
            for x in c.get("docs", []):
                if x not in docs:
                    erros.append(f"{n}, criacao: documento desconhecido '{x}'")
            if c.get("nivel") and c["nivel"] not in NIVEIS:
                erros.append(f"{n}, criacao: nível desconhecido '{c['nivel']}'")
            if c.get("nivel") == "provado" and not c.get("docs"):
                erros.append(f"{n}, criacao: 'provado' sem nenhum documento. Cite o papel ou baixe o nível")
            if c.get("nivel") in ("provavel", "familia", "pista") and not c.get("falta"):
                avisos.append(f"{n}, criacao: diga em 'falta' que papel resolveria a dúvida")
    sobe = {p.get("id"): [p.get("pai"), p.get("mae"), *(c.get("id") for c in p.get("criacao", []))] for p in pessoas}
    for p in pessoas:  # ninguém pode ser antepassado de si mesmo
        fila, visto = list(sobe[p.get("id")]), set()
        while fila:
            x = fila.pop()
            if x == p.get("id"):
                erros.append(f"{p.get('nome')} aparece como antepassado de si mesmo")
                break
            if x and x not in visto and x in por:
                visto.add(x)
                fila += sobe[x]
    for i, c in enumerate(d.get("livro", []), 1):
        t = sum(len(x.split()) for x in c.get("texto", []))
        if t > 170:
            avisos.append(f"livro, página {i}: {t} palavras. Acima de 170 não cabe bem: divida em duas")
        if not c.get("fontes"):
            avisos.append(f"livro, página {i}: sem fontes")
        im = c.get("imagem") or {}
        if im.get("src") and not im.get("credito"):
            avisos.append(f"livro, página {i}: imagem sem crédito")
        for x in c.get("pessoas", []):
            if x not in por:
                erros.append(f"livro, página {i}: pessoa desconhecida '{x}'")
    return erros, avisos


def onde_aparece(d, nome):
    """Onde um nome inteiro ainda está escrito: ["documento 'x', transcricao", ...]."""
    acha, lugares = re.compile(r"(?<!\w)" + re.escape(nome) + r"(?!\w)"), []
    def anda(o, caminho):
        if isinstance(o, dict):
            for k, v in o.items():
                anda(v, f"{caminho}, {k}")
        elif isinstance(o, list):
            for v in o:
                anda(v, caminho)
        elif isinstance(o, str) and acha.search(o) and caminho not in lugares:
            lugares.append(caminho)
    for parte, um in (("pessoas", "pessoa"), ("documentos", "documento"), ("lugares", "lugar"),
                      ("livro", "livro, página"), ("descartados", "descartado")):
        for i, x in enumerate(d.get(parte, []), 1):
            anda(x, f"{um} '{x.get('id') or i}'")
    anda({k: d.get(k) for k in ("titulo", "capa")}, "começo do arquivo")
    return lugares


def proteger(d, compartilhar):
    """Tira tudo de quem está vivo. Sem óbito e com menos de 110 anos conta como vivo."""
    avisos, nomes, retirados = [], [], set()
    for p in d["pessoas"]:
        if not p.get("vivo") and pode_estar_vivo(p):
            p["vivo"] = True
            avisos.append(f"{p['nome']}: sem óbito e nasceu há menos de {VIVO} anos. Tratei como pessoa viva")
        if not p.get("vivo"):
            continue
        nomes.append(p["nome"])
        for x in [k for k in p if k not in ("id", "nome", "sexo", "vivo", "pai", "mae", "ligacao_pai", "ligacao_mae", "conjuges", "criacao")]:
            del p[x]
        if p.get("criacao"):
            p["criacao"] = [{k: c[k] for k in ("id", "tipo", "nivel") if k in c} for c in p["criacao"]]
        for q in ("ligacao_pai", "ligacao_mae"):
            if q in p:
                p[q] = {"nivel": p[q].get("nivel", "certo")}
        if compartilhar:
            p["nome"] = "Pessoa viva"
    vivos = {p["id"] for p in d["pessoas"] if p.get("vivo")}
    if compartilhar:
        fica = []
        for x in d.get("documentos", []):
            if vivos & set(x.get("pessoas", [])):
                retirados.add(x["id"])
                avisos.append(f"documento '{x.get('titulo')}' retirado: cita pessoa viva")
            else:
                fica.append(x)
        d["documentos"] = fica
        def limpa(o):
            if isinstance(o, dict):
                for k in ("docs", "fontes"):
                    if isinstance(o.get(k), list):
                        o[k] = [x for x in o[k] if x not in retirados]
                for v in o.values():
                    limpa(v)
            elif isinstance(o, list):
                for v in o:
                    limpa(v)
        limpa(d)
        sobrou = [(n, onde_aparece(d, n)) for n in sorted(set(nomes))]
        if any(o for _, o in sobrou):
            sys.exit("Não montei: ainda há nome de pessoa viva nos textos. Troque por \"a neta\", \"um filho\"...\n"
                     + "\n".join(f"  {n}: {'; '.join(o)}" for n, o in sobrou if o))
        for n in sorted({n.split()[0] for n in nomes}):  # só o primeiro nome pode ser de outra pessoa: avisa
            o = onde_aparece(d, n)
            if o:
                avisos.append(f"confira se este '{n}' é a pessoa viva: {'; '.join(o)}")
    return avisos


def embutir(d, pasta):
    avisos = []
    def dados(s):
        if s.startswith("data:image/"):
            return s
        if re.match(r"https?://", s):
            avisos.append(f"imagem da internet não abre sem conexão, baixe antes: {s}")
            return s
        f = (pasta / s).resolve()
        if pasta.resolve() not in f.parents or f.suffix.lower() not in TIPOS or not f.is_file():
            sys.exit(f"Imagem não encontrada na pasta da família (ou formato não aceito): {s}")
        return f"data:image/{TIPOS[f.suffix.lower()]};base64," + base64.b64encode(f.read_bytes()).decode()
    def anda(o):
        if isinstance(o, dict):
            for k, v in o.items():
                if k in ("foto", "src") or (k == "imagem" and isinstance(v, str)):
                    if v:
                        o[k] = dados(v)
                else:
                    anda(v)
        elif isinstance(o, list):
            for v in o:
                anda(v)
    anda(d)
    return avisos


def montar(d):
    modelo = (AQUI / "modelo" / "modelo.html").read_text(encoding="utf-8")
    geo, icones, rotas = ((AQUI / "modelo" / f).read_text(encoding="utf-8") for f in ("geo.js", "icones.js", "rotas.js"))
    j = json.dumps(d, ensure_ascii=False).replace("<", "\\u003c")
    partes = {"__TITULO__": html.escape(d.get("titulo") or "Nossa família"), "__GEO__": geo, "__ICONES__": icones,
              "__ROTAS__": rotas, "__DADOS__": j}
    return re.sub("__(?:TITULO|GEO|ICONES|ROTAS|DADOS)__", lambda m: partes[m[0]], modelo)


def main():
    for s in (sys.stdout, sys.stderr):  # no Windows, "Łucja" derrubava o programa na hora de escrever
        s.reconfigure(encoding="utf-8")
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("json")
    a.add_argument("saida", nargs="?", default="arvore.html")
    a.add_argument("--compartilhar", action="store_true", help="troca o nome de quem está vivo por 'Pessoa viva'")
    a.add_argument("--so-conferir", action="store_true")
    o = a.parse_args()
    f = Path(o.json)
    d = json.loads(f.read_text(encoding="utf-8"))
    d.setdefault("titulo", "Nossa família")
    erros, avisos = conferir(d)
    if not erros:
        avisos += proteger(d, o.compartilhar)
    for x in avisos:
        print("aviso:", x)
    if erros:
        sys.exit("\n".join("erro: " + x for x in erros))
    if o.so_conferir:
        print(f"Tudo certo com {len(d['pessoas'])} pessoas, {len(avisos)} avisos")
        return
    for x in embutir(d, f.parent):
        print("aviso:", x)
    s = Path(o.saida)
    s.write_text(montar(d), encoding="utf-8")
    print(f"Pronto: {s} ({s.stat().st_size / 1e6:.1f} MB, {len(d['pessoas'])} pessoas)")


if __name__ == "__main__":
    main()
