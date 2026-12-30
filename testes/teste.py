#!/usr/bin/env python3
"""Testes do montar.py e do exemplo. Rode: python3 testes/teste.py"""
import copy
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "ferramentas"))
import montar  # noqa: E402

EXEMPLO = json.loads((RAIZ / "exemplo" / "familia.json").read_text(encoding="utf-8"))


def com(**troca):
    d = copy.deepcopy(EXEMPLO)
    for p in d["pessoas"]:
        if p["id"] in troca:
            p.update(troca[p["id"]])
    return d


class Conferir(unittest.TestCase):
    def test_exemplo_nao_tem_erro(self):
        erros, _ = montar.conferir(copy.deepcopy(EXEMPLO))
        self.assertEqual(erros, [])

    def test_lugar_que_nao_existe(self):
        d = com(damiana={"nasc": {"ano": 1872, "texto": "x", "lugar": "narnia"}})
        self.assertTrue(any("narnia" in e for e in montar.conferir(d)[0]))

    def test_provado_sem_documento(self):
        d = com(damiana={"ligacao_mae": {"nivel": "provado", "porque": "porque sim"}})
        self.assertTrue(any("sem nenhum documento" in e for e in montar.conferir(d)[0]))

    def test_nivel_inventado(self):
        d = com(damiana={"ligacao_mae": {"nivel": "quase", "porque": "x"}})
        self.assertTrue(any("nível" in e for e in montar.conferir(d)[0]))

    def test_ancestral_de_si_mesmo(self):
        d = com(luzia={"mae": "damiana", "ligacao_mae": {"nivel": "pista", "porque": "x", "falta": "y"}})
        self.assertTrue(any("si mesm" in e for e in montar.conferir(d)[0]))

    def test_mae_jovem_demais_e_so_aviso(self):
        d = com(damiana={"nasc": {"ano": 1856, "texto": "x", "lugar": "cachoeira"}})
        erros, avisos = montar.conferir(d)
        self.assertEqual(erros, [])
        self.assertTrue(any("anos no nascimento" in a for a in avisos))

    def test_nasceu_depois_da_morte_da_mae(self):
        d = com(firmino={"nasc": {"ano": 1945, "texto": "x", "lugar": "cachoeira"}})
        self.assertTrue(any("depois da morte" in a for a in montar.conferir(d)[1]))

    def test_id_repetido(self):
        d = copy.deepcopy(EXEMPLO)
        d["pessoas"].append(dict(d["pessoas"][0]))
        self.assertTrue(any("repetido" in e for e in montar.conferir(d)[0]))


class Vivos(unittest.TestCase):
    def test_sem_obito_e_recente_vira_vivo(self):
        d = com(antonio={"morte": None, "nasc": {"ano": 2000, "texto": "x", "lugar": "campinas"}})
        montar.proteger(d, False)
        self.assertTrue(next(p for p in d["pessoas"] if p["id"] == "antonio")["vivo"])

    def test_vivo_perde_tudo_menos_nome_e_parentesco(self):
        d = copy.deepcopy(EXEMPLO)
        montar.proteger(d, False)
        p = next(x for x in d["pessoas"] if x["id"] == "paulo")
        self.assertEqual(set(p) - {"id", "nome", "sexo", "vivo", "pai", "mae", "ligacao_pai", "ligacao_mae", "conjuges"}, set())

    def test_compartilhar_tira_o_nome(self):
        d = copy.deepcopy(EXEMPLO)
        montar.proteger(d, True)
        self.assertNotIn("Marina", json.dumps(d, ensure_ascii=False))

    def test_compartilhar_tira_documento_que_cita_vivo(self):
        d = copy.deepcopy(EXEMPLO)
        d["documentos"].append({"id": "x", "titulo": "Papel", "pessoas": ["marina"]})
        d["livro"].append({"titulo": "T", "texto": ["a"], "fontes": ["x"]})
        montar.proteger(d, True)
        self.assertNotIn("x", [y["id"] for y in d["documentos"]])
        self.assertEqual(d["livro"][-1]["fontes"], [])


    def test_diz_onde_sobrou_o_nome(self):
        d = copy.deepcopy(EXEMPLO)
        d["livro"][0]["texto"].append("Quem conta é Marina Araçari Montalume.")
        with self.assertRaises(SystemExit) as e:
            montar.proteger(d, True)
        self.assertIn("livro, página '1', texto", str(e.exception))

    def test_primeiro_nome_solto_e_aviso(self):
        d = copy.deepcopy(EXEMPLO)
        d["livro"][0]["texto"].append("A neta Marina guardou a carta.")
        self.assertTrue(any("'Marina'" in a for a in montar.proteger(d, True)))

    def test_nome_dentro_de_outro_nome_nao_barra(self):
        d = copy.deepcopy(EXEMPLO)
        next(p for p in d["pessoas"] if p["id"] == "marina")["nome"] = "Luz"  # existe uma Luzia na família
        montar.proteger(d, True)

    def test_compartilhar_mantem_a_adocao(self):
        d = com(marina={"criacao": [{"id": "geraldo", "tipo": "adocao", "texto": "x"}]})
        montar.proteger(d, True)
        self.assertEqual(next(p for p in d["pessoas"] if p["id"] == "marina")["criacao"], [{"id": "geraldo", "tipo": "adocao"}])


class Datas(unittest.TestCase):
    def test_antes_e_depois_nao_viram_ano_certo(self):
        d = com(luzia={"nasc": {"ano": 1870, "quando": "antes"}, "morte": {"ano": 1880, "quando": "depois"}})
        erros, avisos = montar.conferir(d)
        self.assertEqual(erros, [])
        self.assertFalse([a for a in avisos if "Luzia" in a])

    def test_morto_antes_de_o_filho_nascer_continua_avisando(self):
        d = com(luzia={"morte": {"ano": 1860, "quando": "antes"}})
        self.assertTrue(any("depois da morte" in a for a in montar.conferir(d)[1]))

    def test_quando_errado(self):
        d = com(luzia={"morte": {"ano": 1880, "quando": "talvez"}})
        self.assertTrue(any("quando" in e for e in montar.conferir(d)[0]))

    def test_vista_viva_ha_pouco_conta_como_viva(self):
        self.assertTrue(montar.pode_estar_vivo({"morte": {"ano": 2010, "quando": "depois"}}))
        self.assertTrue(montar.pode_estar_vivo({"nasc": {"ano": 1880, "quando": "depois"}}))
        self.assertFalse(montar.pode_estar_vivo({"nasc": {"ano": 1880}, "morte": {"ano": 1925, "quando": "depois"}}))
        self.assertFalse(montar.pode_estar_vivo({"nasc": {"ano": 1950}, "morte": {"ano": 2010, "quando": "antes"}}))


class Criacao(unittest.TestCase):
    def test_quem_criou_precisa_existir_e_ter_tipo(self):
        e = montar.conferir(com(luzia={"criacao": [{"id": "ninguem"}]}))[0]
        self.assertTrue(any("ninguem" in x for x in e))
        self.assertTrue(any("tipo" in x for x in e))

    def test_criado_pelo_proprio_neto(self):
        e = montar.conferir(com(luzia={"criacao": [{"id": "damiana", "tipo": "criacao"}]}))[0]
        self.assertTrue(any("si mesm" in x for x in e))

    def test_hipotese_de_filho_pela_lei_tem_nota(self):
        def ve(**c):
            return montar.conferir(com(luzia={"criacao": [{"id": "assunta", **c}]}))
        self.assertFalse([x for x in ve(tipo="registro", nivel="pista", falta="o batismo")[0] if "Luzia" in x])
        self.assertTrue(any("falta" in x and "Luzia" in x for x in ve(tipo="registro", nivel="pista")[1]))
        self.assertTrue(any("sem nenhum documento" in x for x in ve(tipo="adocao", nivel="provado")[0]))
        self.assertTrue(any("nível desconhecido" in x for x in ve(tipo="adocao", nivel="talvez")[0]))
        self.assertTrue(any("nasceu depois" in x for x in ve(tipo="adocao")[1]))

    def test_mae_velha_demais_lembra_de_quem_registra_neto(self):
        a = montar.conferir(com(firmino={"nasc": {"ano": 1930}}))[1]
        self.assertTrue(any("registrada como mãe" in x for x in a))

    def test_a_pagina_conhece_todos_os_tipos(self):
        laco = re.search(r"const LACO=\{.*", (RAIZ / "modelo" / "modelo.html").read_text(encoding="utf-8"))[0]
        for x in montar.CRIACAO:
            self.assertRegex(laco, r"[{,]" + x + r":\{m:")

    @unittest.skipUnless(shutil.which("node"), "precisa do Node para rodar o JavaScript da página")
    def test_pais_de_quem_adotou_ficam_do_lado_certo(self):
        h = (RAIZ / "modelo" / "modelo.html").read_text(encoding="utf-8")
        js = [re.search(x, h)[0] for x in (r"FORCA=\{.*", r"const ligacao=.*", r"const LACO=.*", r"const AVO=.*",
                                           r"function sobe\([\s\S]*?\n  return n\}", r"function parentesco\([\s\S]*?slice\(1\)\}")]
        gente = [{"id": "eu", "sexo": "F", "pai": "a", "mae": "b", "criacao": [{"id": "novo", "tipo": "adocao"}, {"id": "nova", "tipo": "adocao"}]},
                 {"id": "a", "sexo": "M"}, {"id": "b", "sexo": "F"},
                 {"id": "novo", "sexo": "M", "pai": "n1", "mae": "n2"}, {"id": "nova", "sexo": "F", "pai": "n3", "mae": "n4"},
                 *({"id": f"n{i}", "sexo": "MF"[i % 2 == 0]} for i in range(1, 5))]
        conta = "const S={};(function f(n){S[n.p.id]=parentesco(n);n.sobe.forEach(f)})(sobe('eu'));console.log(JSON.stringify(S))"
        r = subprocess.run(["node", "-"], input="\n".join([f"const P=new Map({json.dumps(gente)}.map(p=>[p.id,p]));", "const " + js[0], *js[1:], conta]),
                           capture_output=True, text=True, encoding="utf-8")
        s = json.loads(r.stdout or "{}")
        self.assertEqual([s.get(f"n{i}") for i in range(1, 5)],
                         ["Avô, pelo lado do pai, por adoção", "Avó, pelo lado do pai, por adoção",
                          "Avô, pelo lado da mãe, por adoção", "Avó, pelo lado da mãe, por adoção"], r.stderr)


def terra():
    """O contorno do mapa da página, em polígonos de (longitude, latitude)."""
    geo = (RAIZ / "modelo" / "geo.js").read_text(encoding="utf-8")
    passo = float(re.search(r"\bpasso:\s*([\d.]+)", geo)[1])
    contornos = re.search(r"\bterra:\s*'([^']+)'", geo)[1].split(" ")
    v = {c: i for i, c in enumerate("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_")}
    sai = []
    for s in contornos:
        n, u, k = [], 0, 0
        for c in s:
            u |= (v[c] & 31) << k
            k += 5
            if not v[c] & 32:
                n.append(-((u + 1) >> 1) if u & 1 else u >> 1)
                u = k = 0
        x = y = 0
        pol = []
        for a, b in zip(n[::2], n[1::2]):
            x, y = x + a, y + b
            pol.append((x * passo, y * passo))
        xs, ys = [q[0] for q in pol], [q[1] for q in pol]
        sai.append((min(xs), max(xs), min(ys), max(ys), pol))
    return sai


class Mapa(unittest.TestCase):
    js = (RAIZ / "modelo" / "rotas.js").read_text(encoding="utf-8")
    ESTREITO = {"portsaid suez", "suez golfosuez", "colon panama", "magalhaes3 magalhaes2", "magalhaes2 magalhaes1",
                "dardanelos marmara", "istambul bosforo", "mandeb aden", "vermelho3 mandeb"}

    def test_navio_nao_atravessa_continente(self):
        mar = {n: (float(x), float(y)) for n, x, y in re.findall(r"(\w+):\[(-?[\d.]+),(-?[\d.]+)", self.js.split("const LINHAS_DO_MAR")[0])}
        linhas = re.search(r"LINHAS_DO_MAR=`([^`]+)`", self.js)[1]
        pares = {p for l in re.split(r"[|\n]", linhas) for p in zip(l.split(), l.split()[1:])}
        self.assertEqual({n for p in pares for n in p}, set(mar))
        chao = terra()

        def em_terra(x, y):
            dentro = False
            for x0, x1, y0, y1, pol in chao:
                if x0 <= x <= x1 and y0 <= y <= y1:
                    for (p, q), (r, s) in zip(pol, pol[-1:] + pol[:-1]):
                        if (q > y) != (s > y) and x < (r - p) * (y - q) / (s - q) + p:
                            dentro = not dentro
            return dentro
        self.assertTrue(em_terra(-47.9, -15.8))
        self.assertFalse(em_terra(-30, 0))
        for a, b in pares:
            if f"{a} {b}" in self.ESTREITO:
                continue
            (x0, y0), (x1, y1) = mar[a], mar[b]
            km = 111 * (((x1 - x0) * .8) ** 2 + (y1 - y0) ** 2) ** .5
            n = max(4, int(km / 25))
            seco = sum(em_terra(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n) for i in range(1, n)) * km / n
            self.assertLess(seco, 80, f"de {a} a {b}, {seco:.0f} km por cima da terra")

    @unittest.skipUnless(shutil.which("node"), "precisa do Node para rodar o JavaScript da página")
    def test_navio_ou_aviao(self):
        def como(ano0, ano1, texto):
            fato = lambda ano, t, lon, lat: {"ano": ano, "texto": t, "l": {"lon": lon, "lat": lat}}
            conta = f"como({json.dumps(fato(ano0, 'Casa.', -8.4, 41.5))},{json.dumps(fato(ano1, texto, -46.3, -23.9))})"
            limpa = "const limpa=t=>(t||'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();"
            return subprocess.run(["node", "-"], input=f"{limpa}\n{self.js}\nconsole.log({conta})", capture_output=True, text=True, encoding="utf-8").stdout.strip()
        self.assertEqual(como(1890, 1905, "Nasce o filho."), "mar")
        self.assertEqual(como(1921, 1979, "Morre em maio."), "mar")
        self.assertEqual(como(1921, 1979, "Morre por volta de 1979."), "mar")
        self.assertEqual(como(1921, 1979, "Muda para Santos."), "ar")
        self.assertEqual(como(1970, 1979, "Morre em maio."), "ar")

    def test_via_e_tipo_errados(self):
        e = montar.conferir(com(luzia={"fatos": [{"ano": 1880, "texto": "x", "via": "trem", "tipo": "festa"}]}))[0]
        self.assertTrue(any("trem" in x for x in e))
        self.assertTrue(any("festa" in x for x in e))

    def test_todo_tipo_de_fato_tem_icone(self):
        js = (RAIZ / "modelo" / "icones.js").read_text(encoding="utf-8")
        for x in montar.TIPOS_FATO:
            self.assertRegex(js, r"(?m)(^|[\s{,])" + x + r":\s*['`\"]", f"falta o ícone de {x}")


class Ferramentas(unittest.TestCase):
    def roda(self, script, *args):
        # sem UTF-8 no ambiente, como num terminal comum do Windows
        amb = {k: v for k, v in os.environ.items() if k not in ("PYTHONUTF8", "PYTHONIOENCODING")}
        r = subprocess.run([sys.executable, str(RAIZ / "ferramentas" / script), *map(str, args)], capture_output=True, env=amb)
        return r.returncode, (r.stdout + r.stderr).decode("utf-8")

    def test_letra_estrangeira_nao_derruba(self):
        with tempfile.TemporaryDirectory() as t:
            d = com(damiana={"nome": "Łucja Wójcik", "morte": {"ano": 1800}})
            f = Path(t) / "familia.json"
            f.write_text(json.dumps(d), encoding="utf-8")
            cod, saida = self.roda("montar.py", f, "--so-conferir")
            self.assertEqual(cod, 0, saida)
            self.assertIn("Łucja", saida)

    def test_lista_de_nomes_sai_do_familia_json_sem_gente_viva(self):
        with tempfile.TemporaryDirectory() as t:
            f = Path(t) / "familia.json"
            f.write_text(json.dumps(EXEMPLO), encoding="utf-8")
            cod, saida = self.roda("nomes.py", "montar", f)
            self.assertEqual(cod, 0, saida)
            lista = (Path(t) / "nomes.csv").read_text(encoding="utf-8-sig")
            self.assertIn("Damiana Araçari", lista)
            self.assertNotIn("Marina", lista)

    def test_diario_em_outra_pasta(self):
        with tempfile.TemporaryDirectory() as t:
            self.roda("diario.py", "--pasta", t, "pagina", "Livro 4", "34", "Batismo de Rita", "--link", "https://exemplo.org/34")
            self.assertIn("https://exemplo.org/34", self.roda("diario.py", "--pasta", t, "ja", "Livro 4")[1])

    def test_nenhum_texto_manda_usar_script_que_nao_existe(self):
        tem = {f.name for f in RAIZ.rglob("*.py")}
        for f in [*RAIZ.glob("*.md"), *(RAIZ / "referencias").glob("*.md"), *(RAIZ / "ferramentas").glob("*.py")]:
            for s in re.findall(r"\b[a-z_]+\.py\b", f.read_text(encoding="utf-8")):
                self.assertTrue(s in tem or s == "log.py", f"{f.name} cita {s}, que não existe")


class Montagem(unittest.TestCase):
    def test_pagina_sai_inteira(self):
        d = copy.deepcopy(EXEMPLO)
        montar.proteger(d, False)
        h = montar.montar(d)
        self.assertNotIn("__DADOS__", h)
        for m in ("__GEO__", "__ICONES__", "__ROTAS__"):
            self.assertNotIn(m, h)
        self.assertIn("Montalume", h)
        self.assertGreater(len(h), 150000)

    def test_script_fecha_mesmo_com_tag_no_texto(self):
        d = copy.deepcopy(EXEMPLO)
        d["pessoas"][6]["resumo"] = "um </script><script>mau</script> texto"
        montar.proteger(d, False)
        h = montar.montar(d)
        self.assertNotIn("</script><script>mau", h)

    def test_linha_de_comando(self):
        with tempfile.TemporaryDirectory() as t:
            s = Path(t) / "a.html"
            subprocess.run([sys.executable, str(RAIZ / "ferramentas" / "montar.py"),
                            str(RAIZ / "exemplo" / "familia.json"), str(s)], check=True, capture_output=True)
            self.assertGreater(s.stat().st_size, 150000)


class Textos(unittest.TestCase):
    def test_links_internos_existem(self):
        for f in [RAIZ / "SKILL.md", RAIZ / "README.md", *(RAIZ / "referencias").glob("*.md")]:
            for alvo in re.findall(r"\]\((?!https?:|#)([^)]+)\)", f.read_text(encoding="utf-8")):
                self.assertTrue((f.parent / alvo).exists(), f"{f.name} aponta para {alvo}, que não existe")

    def test_skill_tem_frontmatter(self):
        t = (RAIZ / "SKILL.md").read_text(encoding="utf-8")
        self.assertTrue(t.startswith("---\nname: genealogia-skill-do-felipe\n"))
        self.assertIn("description:", t.split("---")[1])


if __name__ == "__main__":
    unittest.main(verbosity=2)
