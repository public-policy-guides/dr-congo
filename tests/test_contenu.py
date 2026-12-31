"""Garde-fous du contenu publié du guide RDC (sans rendu, sans réseau)."""

import json
import re
from pathlib import Path

import pytest
import yaml

RACINE = Path(__file__).resolve().parents[1]
SITE = RACINE / "site" / "fr"
QMD = [p for p in SITE.rglob("*.qmd") if "_site" not in p.parts and ".quarto" not in p.parts]
# Copies privées ou sources tierces : pistes seulement, jamais citées (Q389 b, Q398 a).
TIERS = re.compile(r"leganet|droitcongolais|legalrdc|legali\.cd|ubutabera|dokumen\.tips|afriref|larcier", re.I)


def _references(volume: Path) -> dict:
    return {r["id"]: r for r in json.loads((volume / "references.json").read_text(encoding="utf-8"))}


def test_dispositifs_valides():
    from ppg_core import measure
    fichiers = sorted((RACINE / "dispositifs").glob("*.yml"))
    assert fichiers
    for p in fichiers:
        d = measure.charger(p)
        assert d.etapes, p.name
        for e in d.etapes:
            assert e.textes, (p.name, e.periode)


def test_references_uniques():
    for p in sorted(SITE.glob("*/references.json")):
        ids = [r["id"] for r in json.loads(p.read_text(encoding="utf-8"))]
        assert len(ids) == len(set(ids)), p


@pytest.mark.parametrize("qmd", [q for q in QMD if q.name.startswith("_") and q.parent != SITE], ids=lambda q: q.name)
def test_citations_resolues(qmd):
    ids = set(_references(qmd.parent))
    cles = set(re.findall(r"@(cd-[a-z0-9-]+[a-z0-9])", qmd.read_text(encoding="utf-8")))
    assert cles <= ids, cles - ids


def test_aucune_source_tierce_publiee():
    publies = QMD + list(SITE.glob("*/references.json")) + [RACINE / "glossaire.yml"]
    for p in publies:
        assert not TIERS.search(p.read_text(encoding="utf-8")), p


def test_urls_des_references_officielles():
    """Toute URL citée pointe vers un site officiel (JO, DGI, DGDA, Budget, CNSS, CNSSAP)."""
    officiels = ("journalofficiel.cd", "dgi.gouv.cd", "douane.gouv.cd", "budget.gouv.cd", "cnss.cd", "cnssap.cd")
    for p in sorted(SITE.glob("*/references.json")):
        for r in json.loads(p.read_text(encoding="utf-8")):
            if r.get("URL"):
                assert any(o in r["URL"] for o in officiels), (p.parent.name, r["id"], r["URL"])


def test_taux_cnss_2019():
    d = yaml.safe_load((RACINE / "dispositifs" / "cotisations-sociales.yml").read_text(encoding="utf-8"))
    p = {x["id"]: x["valeurs"] for x in d["parametres"]}
    assert p["pensions_salarie"]["2019-01-01"] == 0.05
    assert p["pensions_employeur"]["2019-01-01"] == 0.05
    assert p["famille"]["2019-01-01"] == 0.065


def test_glossaire_sources_resolues():
    g = yaml.safe_load((RACINE / "glossaire.yml").read_text(encoding="utf-8"))
    ids = set()
    for v in SITE.glob("*/references.json"):
        ids |= {r["id"] for r in json.loads(v.read_text(encoding="utf-8"))}
    for e in g["entries"]:
        ref = (e.get("source_definition") or {}).get("ref")
        assert ref is None or ref in ids, e["id"]
