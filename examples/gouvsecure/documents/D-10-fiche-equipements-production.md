# Fiche technique — équipements de production des titres (Zone B)

Document établi par la direction métier (Marc Lefèvre) à la demande du RSSI.
Date : 28 février 2026. **Ne figure dans aucun inventaire IT.**

## Parc

| Famille | Nombre | Sites | Système | Maintenance |
| --- | --- | --- | --- | --- |
| Imprimantes sécurisées de personnalisation | 24 | Lyon, Bordeaux | Firmware constructeur propriétaire | Contrat constructeur, télémaintenance |
| Stations d'enrôlement biométrique | 42 | Paris, Lyon, Bordeaux | OS ancien, mise à jour impossible (contrainte constructeur) | Contrat constructeur |
| Automates de mise sous pli | 8 | Lyon, Bordeaux | Firmware propriétaire | Contrat constructeur |
| Contrôleurs de qualité optique | 6 | Lyon | OS ancien | Contrat constructeur |

Total : 80 équipements.

## Contraintes

- Les systèmes ne peuvent pas être mis à jour : le constructeur conditionne la garantie
  et la conformité de production au maintien de la version installée.
- Les équipements ne supportent ni agent EDR ni supervision par le SIEM.
- La télémaintenance constructeur s'effectue par un accès dédié, ouvert à la demande.

## Mesures compensatoires en place

- Réseau Zone B isolé, sans accès Internet.
- Accès physique restreint aux ateliers de personnalisation.
- Journalisation locale des équipements, non centralisée.

## Point ouvert

Aucun propriétaire d'actif n'est formellement désigné pour ce parc côté SSI. La
direction métier assure l'exploitation, la DSI n'en assure pas le suivi.
