# CLAUDE.md — Adaptation Claude Code

Claude Code doit suivre `AGENTS.md` comme contrat principal. Ce fichier précise les attentes opérationnelles pour Claude.

## Comportement attendu

- Travailler par petites étapes vérifiables.
- Lire le contexte avant de modifier.
- Rechercher les usages existants avec `rg` ou équivalent.
- Préférer la réutilisation aux nouveaux patterns.
- Garder les changements cohérents avec l’objectif en cours.
- Ne pas mélanger fonctionnalité, refactor et nettoyage documentaire.

## Avant toute implémentation

Produire le mini-rapport suivant :

```text
Existing code checked:
- Files read:
- Similar implementations found:
- Tests found:
- Conventions inferred:
- Risks / unknowns:
- Proposed change:
```

Puis demander confirmation si la modification est structurelle ou touche une règle listée dans `AGENTS.md`.

## Règles non négociables

- Pas de dépendance de production sans confirmation.
- Pas de changement d’architecture publique sans ADR.
- Pas de suppression de code sans recherche d’usages.
- Pas de reformatage massif sans demande explicite.
- Pas de test cassé ignoré.

## Fichiers de contexte à consulter en priorité

1. `AGENTS.md`
2. `docs/context/MEMORY.md`
3. `docs/planning/IMPLEMENTATION_PLAN.md`
4. ADRs pertinents dans `docs/adr/`
5. Tests existants dans `tests/`

## Commandes standard

```bash
python scripts/dev.py lint
python scripts/dev.py test
python scripts/dev.py build
```