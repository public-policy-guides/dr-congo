# Guide des politiques publiques — République démocratique du Congo

Recueil multi-volumes (fr) sur les politiques sociales et fiscales : République démocratique du Congo,
rangé selon la séquence des comptes nationaux (gabarit `sequence-comptes`).

Dépôt privé (édition en français seul, décision Q396 a) ; le site sera publié sur
<https://public-policy-guides.github.io/dr-congo/> au passage en public.
Dépôt de sources (privé) : `~/data/policy-guides-sources/dr-congo`.

Volumes : `cadre`, `fiscalite`, `cotisations_sociales`, `prestations_sociales`, `marche_travail`, `consommation`.

## Rendu

```bash
uv sync --extra site --extra dev
uv run ppg-structure --manifest structure-fr.yml --root site
uv run ppg-assemble --manifest structure-fr.yml --root site
```

Le site assemblé est dans `local_site/`.

## Organisation

- `structure-<langue>.yml` : manifeste d'une édition (parties, volumes, chapitres).
- `site/<langue>/<volume>/` : un livre Quarto par volume.
- `glossaire.yml` : glossaire du recueil (annexes et infobulles des volumes).
- `docs/notes/backlog.md` : suivi des actions.

## Contrôles

```bash
uv run ppg-verify-all --repo . --manifest structure-fr.yml --root site --no-render
uv run ppg-country status
```

## Chiffrement

`docs/notes/`, `sources/registre.yml` et `sources/tiers/` sont chiffrés par git-crypt (`uv run ppg-crypt init`
importe la clé commune).
