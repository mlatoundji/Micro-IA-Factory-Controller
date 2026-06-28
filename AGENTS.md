# AGENTS.md — Contrat commun inter-agents

Ce fichier est la référence commune pour tous les agents IA qui travaillent sur **Micro-IA Factory Controller**.

## Mission du projet

Construire une mini tour de contrôle pour LLM serving edge/hybride : une gateway compatible OpenAI qui route les requêtes vers le meilleur backend disponible, expose des métriques observables et prépare l’intégration Jetson.

## Documentation à maintenir

1. `AGENTS.md` : contrat commun inter-agents.
2. `CLAUDE.md` : adaptation Claude Code.
3. `.clinerules/` : règles modulaires Cline.
4. `docs/context/MEMORY.md` : mémoire condensée courte.
5. `docs/context/HISTORY.md` : journal non injecté.
6. `docs/adr/` : vérité décisionnelle durable.
7. `docs/planning/IMPLEMENTATION_PLAN.md` : pilotage opérationnel.

La mémoire courte doit être revue toutes les 1 à 2 semaines ou lors d’un changement majeur de direction.

## Avant de modifier du code

Tout agent doit obligatoirement :

1. Lire les fichiers pertinents.
2. Chercher les fonctions/classes/modules existants avec `rg` ou équivalent.
3. Identifier les conventions déjà utilisées.
4. Vérifier les tests existants.
5. Résumer le plan.
6. Signaler les incertitudes.
7. Demander confirmation avant modification structurelle.

## Mini-rapport obligatoire avant implémentation

Avant toute implémentation, produire ce mini-rapport :

```text
Existing code checked:
- Files read:
- Similar implementations found:
- Tests found:
- Conventions inferred:
- Risks / unknowns:
- Proposed change:
```

Ce rituel réduit :

- la duplication de logique ;
- la création de nouveaux patterns inutiles ;
- les changements non alignés ;
- les inventions de fichiers inexistants ;
- les refactors trop larges.

## Règles dures

- Ne pas ajouter de dépendance de production sans confirmation.
- Ne pas créer un nouveau pattern si un pattern équivalent existe.
- Ne pas modifier l’architecture publique sans ADR.
- Ne pas ignorer un test cassé.
- Ne pas supprimer du code sans vérifier ses usages.
- Ne pas reformater massivement sans demande explicite.
- Ne pas mélanger fonctionnalité, refactor et nettoyage documentaire dans le même changement.

## Confirmation humaine obligatoire

Demander une validation humaine explicite pour :

- nouvelle dépendance ;
- changement de framework ;
- migration de schéma ;
- refactor inter-module ;
- changement d’API publique ;
- suppression de fonctionnalité ;
- modification de modèle de sécurité ;
- changement de stratégie de déploiement ;
- modification d’un ADR accepté.

## ADR

Toute décision structurante durable doit être documentée dans `docs/adr/`.

Un ADR accepté ne doit pas être modifié sans confirmation humaine. Préférer créer un nouvel ADR qui remplace ou amende la décision précédente.

## Tests et commandes

Les commandes de base doivent rester disponibles dès le début :

```bash
python scripts/dev.py lint
python scripts/dev.py test
python scripts/dev.py build
```

Si `make` est disponible :

```bash
make lint
make test
make build
```

Un agent ne doit pas ignorer un test cassé. Si un test échoue pour une raison externe, il doit documenter l’échec et le risque.