# IMPLEMENTATION_PLAN — Pilotage opérationnel

## Objectif MVP

Démontrer une **gateway LLM observable avec routage simple**.

## Livrables du socle initial

- [x] Arborescence documentaire minimale.
- [x] Vision produit.
- [x] Stack MVP définie.
- [x] `AGENTS.md`, `CLAUDE.md`, `.clinerules/00-core.md`.
- [x] Premier ADR : nous utilisons des ADR.
- [x] Commandes initiales `test`, `build`, `lint`, `run`.

## Tranche fonctionnelle 1 — Gateway observable mock

### But

Prouver le flux complet sans dépendre immédiatement d’une Jetson ou d’un vrai modèle LLM.

### Périmètre

- `GET /health`
- `POST /v1/chat/completions`
- `GET /metrics`
- registry statique de backends mock
- politique `least_latency`
- fallback si le backend préféré échoue
- tests unitaires et API

### Hors périmètre initial

- streaming SSE complet ;
- API key/quota ;
- backend Jetson réel ;
- dashboard Grafana ;
- Docker Compose complet ;
- energy-aware routing.

## Plan incrémental

1. Créer le squelette FastAPI.
2. Créer les schémas compatibles OpenAI partiels.
3. Créer `NodeRegistry` et `SimpleRouter`.
4. Créer deux backends mock.
5. Ajouter les métriques Prometheus.
6. Ajouter tests `health`, `chat`, `router`, `metrics`.
7. Exécuter `lint`, `test`, `build`.

## Commandes de validation

```bash
python scripts/dev.py lint
python scripts/dev.py test
python scripts/dev.py build
```

## Risques suivis

- Compatibilité exacte OpenAI volontairement partielle au MVP.
- Les métriques énergie Jetson seront ajoutées plus tard.
- Le routage initial est simple et déterministe ; il servira de base au scoring multi-critères.