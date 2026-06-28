# Cline core rules — Micro-IA Factory Controller

Ces règles s’appliquent à toute intervention Cline sur ce dépôt.

## Avant de modifier du code

1. Lire les fichiers pertinents.
2. Chercher les fonctions/classes/modules existants avec `rg` ou équivalent.
3. Identifier les conventions déjà utilisées.
4. Vérifier les tests existants.
5. Résumer le plan.
6. Signaler les incertitudes.
7. Demander confirmation avant modification structurelle.

## Mini-rapport obligatoire

Avant toute implémentation, répondre avec :

```text
Existing code checked:
- Files read:
- Similar implementations found:
- Tests found:
- Conventions inferred:
- Risks / unknowns:
- Proposed change:
```

## Règles dures

- Ne pas ajouter de dépendance de production sans confirmation.
- Ne pas créer un nouveau pattern si un pattern équivalent existe.
- Ne pas modifier l’architecture publique sans ADR.
- Ne pas ignorer un test cassé.
- Ne pas supprimer du code sans vérifier ses usages.
- Ne pas reformater massivement sans demande explicite.
- Ne pas mélanger fonctionnalité, refactor et nettoyage documentaire dans le même changement.

## Confirmation humaine obligatoire

Demander confirmation pour :

- nouvelle dépendance ;
- changement de framework ;
- migration de schéma ;
- refactor inter-module ;
- changement d’API publique ;
- suppression de fonctionnalité ;
- modification de modèle de sécurité ;
- changement de stratégie de déploiement ;
- modification d’un ADR accepté.

## Documentation

- Mettre à jour `docs/context/MEMORY.md` quand le contexte court devient obsolète.
- Journaliser les changements notables dans `docs/context/HISTORY.md`.
- Créer ou référencer un ADR pour toute décision structurante durable.

## Qualité

Exécuter autant que possible :

```bash
python scripts/dev.py lint
python scripts/dev.py test
python scripts/dev.py build
```