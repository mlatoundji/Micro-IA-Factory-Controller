# MEMORY — Mémoire condensée courte

Dernière mise à jour : 2026-06-28

## Projet

**Micro-IA Factory Controller** est une gateway/control plane pour LLM serving edge/hybride. Le MVP doit démontrer une API compatible OpenAI partielle, observable et capable de router vers plusieurs backends.

## Vision

Répondre à la question : où exécuter une requête d’inférence maintenant pour respecter les SLO tout en minimisant coût, charge et énergie ?

## État actuel

- Dépôt initialisé avec un socle documentaire minimal.
- Règles agents définies dans `AGENTS.md`, `CLAUDE.md` et `.clinerules/00-core.md`.
- Premier ADR créé : nous utilisons des ADR.
- Squelette MVP FastAPI préparé avec backends mock.
- Commandes initiales `lint`, `test`, `build`, `run` disponibles via `scripts/dev.py`.

## Stack MVP validée

- Python 3.11+
- FastAPI
- Pydantic
- Uvicorn
- HTTPX
- prometheus-client
- pytest
- ruff

## Prochaine priorité

Stabiliser la démonstration : `POST /v1/chat/completions`, routage `least_latency`, fallback mock, métriques Prometheus et tests.

## Règles critiques

- Pas de dépendance de production sans confirmation.
- Pas de changement d’architecture publique sans ADR.
- Confirmation humaine obligatoire pour toute modification structurelle.
- Tests et exploration du code obligatoires avant chaque implémentation.
- Revue de cette mémoire toutes les 1 à 2 semaines.