# ADR 0001 — Nous utilisons des ADR

Date : 2026-06-28

Statut : Accepté

## Contexte

Micro-IA Factory Controller va prendre des décisions structurantes sur l’API publique, l’observabilité, les backends d’inférence, le routage, l’énergie, la sécurité et le déploiement.

Ces décisions doivent rester compréhensibles dans le temps, notamment parce que le projet sert à la fois de démonstrateur technique, de support d’apprentissage et de portfolio.

## Décision

Nous utilisons des **Architecture Decision Records** dans `docs/adr/` pour documenter les décisions structurantes durables.

Chaque ADR doit contenir au minimum :

- un titre ;
- une date ;
- un statut ;
- le contexte ;
- la décision ;
- les conséquences.

Un ADR accepté ne doit pas être modifié sans confirmation humaine explicite. Si une décision évolue, créer de préférence un nouvel ADR qui remplace ou amende l’ancien.

## Conséquences

### Positives

- Les choix structurants deviennent traçables.
- Les futurs agents comprennent mieux les contraintes du projet.
- Les changements d’architecture publique sont mieux contrôlés.

### Négatives

- Petite surcharge documentaire.
- Nécessite de distinguer les décisions temporaires des décisions durables.

## Critères d’application

Créer ou mettre à jour un ADR pour :

- changement d’API publique ;
- changement de framework ;
- nouvelle stratégie d’observabilité ;
- nouvelle stratégie de routage durable ;
- changement de modèle de sécurité ;
- changement de stratégie de déploiement ;
- refactor inter-module structurant.