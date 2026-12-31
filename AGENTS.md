# Consignes pour les agents — repères socio-fiscaux : République démocratique du Congo

Dépôt de rédaction du recueil « repères » (RDC) sur core (`ppg-core`, `../core`), édition en français seul
(décision Q396 a du 30/12). Volumes : `cadre`, `fiscalite`, `cotisations_sociales`, `prestations_sociales`,
`marche_travail`, `consommation`.

**Règles générales** : `~/.pi/agent/AGENTS.md` (suivi des tâches, questions à l'auteur, délégation, mémoire, `~/data`,
mode autonome) et les conventions de core, `../core/docs/conventions/` : `core-et-surcharges.md` (agents, scripts),
`rendre-compte.md`, `sources-citations-datation.md`, `sources-tierces.md`, `chiffrement.md`, `structure-volume.md`,
`arborescence-multi-book.md` (manifeste `structure-fr.yml`), `verification.md`, `politique-ia.md` (Q308 a : trailer
« Assisted-by: <modèle> » sur tout commit fait avec un agent, sous-agents compris). Ce fichier ne garde que ce qui est
propre à la RDC.

## Particularités du dépôt

- **Démarrer une session** : `uv run ppg-session start .` (réglages : `[session]` de `socle.toml`).
- **Dépôt privé ; trois régimes de fichiers** (convention `chiffrement.md`) : en clair, `site/`, `dispositifs/`,
  `glossaire.yml`, `catalog.yml` et les `references.json` ; chiffrés par git-crypt, `docs/notes/` (backlog compris),
  `sources/registre.yml` et `sources/tiers/**` ; locaux et ignorés, `corpus/`, les PDF et `.claude/reprise.md`.
- **Dépôt de sources du pays** : `~/data/policy-guides-sources/dr-congo` (privé, benjello/policy-guides-sources-dr-congo) ;
  `corpus/official-gazettes/` (Journal officiel), `corpus/national-sources/` (ministères, régies, INS, BCC),
  `sources/series/` ; une ligne de `provenance.csv` par document (URL, date, octets, SHA256). `ppg-where` avant
  toute écriture.
- **Textes officiels** : pas de catalogue ouvert du Journal officiel constaté (`journalofficiel.cd`) ; copies de Leganet
  et Droitcongolais (sites associatifs) à recouper ; l'URL citée est celle d'où le PDF a été tiré, le JO (numéro, date,
  colonne) est la référence.
- **Sources tierces** (FMI Article IV, Banque mondiale WP 10687, sites RH et cabinets) : pistes seulement, jamais
  citées (`citable: false`) ; chaque piste se vérifie sur le texte officiel.
- **Modèle OpenFisca** : `../../openfisca-dr-congo` (public, openfisca/openfisca-dr-congo, Q406 a), déclaré dans
  `[modele]` de `socle.toml`.
- **Données d'enquêtes** (1-2-3, ECVM, EDS) : notes de lots dans le dépôt privé roadmap,
  `docs/notes/donnees/dr-congo/`, jamais ici.
- **Agents** : génériques de core, câblés par `socle.toml` (`uv run ppg-agents --configure .`) ; ne jamais éditer les
  fichiers générés (`.claude/agents/`, `opencode.json`, `.pi/settings.json`).
- **Contrôles** : `uv run ppg-verify-all --repo . --manifest structure-fr.yml --root site --no-render` ;
  `uv run ppg-country status`.
- **Backlog** : `docs/notes/backlog.md`, tenu à chaque point d'arrêt.
