"""Gera tribunais/TJxx.md e fontes.md a partir de atlas.json.

Uso: python3 gerar_fichas.py
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = ["cpc", "lei-eletronica", "cnj-norma", "oab"]


def sigla(uf):
    return "TJDFT" if uf == "DF" else "TJ" + uf


def ficha(c, refs, status, corte):
    linhas = [
        "# %s (%s)" % (sigla(c["uf"]), c["name"]),
        "",
        "Região: %s. Corte documental: %s. Status: **%s**." % (
            c["region"], corte, status[c["status"]]),
        "",
        "> Ficha de referência, não regra de protocolo. Confira as fontes "
        "oficiais abaixo antes de criar qualquer regra local. Sem comprovação "
        "atual, trate como \"a confirmar\".",
        "",
        "## Ferramentas documentadas",
        "",
        c["tools"],
        "",
        "## O que as fontes mostram",
        "",
        c["summary"],
        "",
        "## Alcance da evidência",
        "",
        c["scope"],
        "",
        "## Regra local da skill",
        "",
        c["advice"],
        "",
        "## Teste local",
        "",
        c["test"],
        "",
        "## Fontes oficiais",
        "",
    ]
    vistos = []
    for k in c["sources"] + BASE:
        if k not in vistos:
            vistos.append(k)
    for k in vistos:
        r = refs[k]
        marca = " (fonte principal)" if k == c.get("primary") else ""
        linhas.append("- [%s](%s)%s" % (r["title"], r["url"], marca))
    linhas.append("")
    return "\n".join(linhas)


def main():
    with open(os.path.join(HERE, "atlas.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    pasta = os.path.join(HERE, "tribunais")
    os.makedirs(pasta, exist_ok=True)
    for c in d["courts"]:
        with open(os.path.join(pasta, sigla(c["uf"]) + ".md"), "w",
                  encoding="utf-8") as fh:
            fh.write(ficha(c, d["refs"], d["status"], d["corte"]))
    idx = ["# Fontes de partida", "",
           "Corte documental: %s. Abra e confira a vigência antes de usar." % d["corte"], "",
           "## Índice dos tribunais", "",
           "| tribunal | região | status | ferramentas |",
           "| --- | --- | --- | --- |"]
    for c in d["courts"]:
        idx.append("| [%s](tribunais/%s.md) | %s | %s | %s |" % (
            sigla(c["uf"]), sigla(c["uf"]), c["region"],
            d["status"][c["status"]], c["tools"]))
    idx += ["", "## Plataformas nacionais", ""]
    for n in d["national"]:
        idx.append("- **%s** (%s): %s" % (n["tools"], n["name"], n["desc"]))
    idx += ["", "## Todas as fontes", ""]
    for k in sorted(d["refs"]):
        idx.append("- `%s`: [%s](%s)" % (k, d["refs"][k]["title"], d["refs"][k]["url"]))
    idx.append("")
    with open(os.path.join(HERE, "fontes.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(idx))
    print("%d fichas geradas" % len(d["courts"]))


if __name__ == "__main__":
    main()
