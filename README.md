<<<<<<< HEAD
# Analyse de la rentabilité d'une boutique en ligne

Projet de portfolio data analyst, réalisé avec Python, Power BI et Excel.

**Auteur :** HOUESSOU Y. Gilles-Christ

## Question centrale

> Où la boutique perd-elle de la marge, et comment peut-elle la protéger ?

Les ventes sont stables d'une année sur l'autre (environ 6 300 commandes par an). J'ai donc cherché les gains dans la rentabilité plutôt que dans le volume.

## Les données

- Jeu de données Kaggle : [`mmumairkhattak/e-commerce-orders-dataset-2026-scra`](https://www.kaggle.com/datasets/mmumairkhattak/e-commerce-orders-dataset-2026-scra)
- 30 000 commandes et 41 variables, de janvier 2023 à décembre 2026, dix pays, huit catégories de produits.
- Les données ne sont pas incluses dans ce dépôt : le script `01_telecharger.py` les télécharge.
- Elles ressemblent beaucoup à des données simulées (répartitions quasi uniformes, relation remise-marge presque linéaire, commandes datées dans le futur). Mes conclusions valent pour ce jeu de données, pas forcément pour une vraie boutique.
- Le fichier ne précise pas la devise : j'ai retenu le dollar ($).

## Questions spécifiques

1. Les remises et les coupons font-ils gagner de l'argent ?
2. Quelles catégories rapportent vraiment ?
3. D'où viennent les retours et combien coûtent-ils ?
4. La livraison influence-t-elle la satisfaction ?
5. Qui sont les meilleurs clients ?

## Ce que j'ai trouvé

| Indicateur | Valeur |
|---|---|
| Chiffre d'affaires (hors commandes annulées et retournées) | 9,32 M$ |
| Profit estimé | 1,81 M$ |
| Marge | 19,45 % |
| Taux de retour (commandes livrées ou retournées) | 13,46 % |

- **Remises :** de 0 % à 40 % de remise, la marge passe de 22,15 % à 12,55 % et le profit par commande de 95,48 $ à 39,16 $, sans hausse visible de la quantité achetée. Les coupons concernent 68 % des commandes et réduisent le profit par commande de 30 %.
- **Catégories :** l'électronique fait 55,8 % du chiffre d'affaires avec la marge la plus basse (16,5 %).
- **Retours :** la mode (18,2 %) et les livraisons de plus de 8 jours (19,95 %) ressortent. Les remises et le mode de livraison choisi n'ont pas d'effet significatif.
- **Clients :** les 20 % de meilleurs clients font 53,5 % du chiffre d'affaires. 755 clients « à risque » n'ont plus commandé depuis plus de 437 jours.

Le détail, avec les recommandations chiffrées et les limites, est dans le [rapport](rapport/Rapport_analyse_ecommerce.pdf).

## Dashboard Power BI

Trois pages : vue d'ensemble, rentabilité et remises, retours et clients.

![Vue_ensemble](dashboard/page1_vue_ensemble.png)
![Rentabilite_remises](dashboard/page2_rentabilite_remises.png)
![Retours_clients](dashboard/page3_retours_clients.png)

## Contenu du dépôt

```
scripts/      scripts Python, à lancer dans l'ordre des numéros
graphiques/   graphiques produits par les scripts
dashboard/    captures du dashboard Power BI
rapport/      rapport d'analyse (PDF et Word)
data/         données (non versionnées)
excel/        classeur de synthèse (formules et tableaux croisés dynamiques)
```

| Script | Rôle |
|---|---|
| `01_telecharger.py` | Télécharge les données depuis Kaggle |
| `02_controle_qualite.py` | Types, valeurs manquantes, doublons, cohérence du montant |
| `03_diagnostic.py` | Mesure les problèmes avant de nettoyer |
| `04_nettoyage.py` | Exclut les commandes futures, définit la règle du CA, crée les colonnes utiles |
| `05_renommer_colonnes.py` | Noms de colonnes en français |
| `06_analyse_exploratoire.py` | CA, panier moyen et marge par période et par dimension |
| `07_remises.py` | Remises, coupons et rentabilité |
| `08_retours.py` | Taux de retour, tests du khi-deux, coût des retours |
| `09_segmentation_rfm.py` | Profils de clients (récence, fréquence, montant) |
| `10_verification_rfm.py` | Rythme d'achat et poids de l'électronique par profil |
| `11_traduction_valeurs.py` | Valeurs en français pour Power BI |
| `12_finition.py` | Dernières corrections avant l'import dans Power BI |

## Reproduire l'analyse

```bash
pip install -r requirements.txt
python scripts/01_telecharger.py
python scripts/02_controle_qualite.py
# ... puis les scripts suivants dans l'ordre
```

Les scripts se lancent depuis la racine du dépôt, car les chemins sont relatifs. Un compte Kaggle gratuit peut être demandé pour le téléchargement.
Le classeur `excel/analyse_ecommerce_synthese.xlsx` contient une feuille de synthèse (formules SOMME.SI.ENS, NB.SI.ENS, RECHERCHEX) et trois tableaux croisés dynamiques. Les données brutes en sont retirées : seuls les résultats sont publiés.

## Méthode

- Contrôle qualité avant toute analyse : doublons, valeurs manquantes, formule du montant final.
- Chaque règle de nettoyage est justifiée par un chiffre mesuré (723 commandes datées après le 26/11/2026 exclues, valeur vie client écartée car instable).
- Les marges sont calculées en divisant les totaux (profit total sur CA total), pas en moyennant des pourcentages.
- Les écarts entre groupes sont testés (khi-deux) avant d'être commentés.
- Les chiffres clés ont été recoupés entre Python, Power BI et Excel.

## Limites

- Données probablement simulées.
- Gains estimés à ventes constantes : ce sont des ordres de grandeur, pas des prévisions.
- Les liens observés sont des associations, pas des causes.
- Le profit du fichier est calculé sur le montant final, taxe et livraison comprises.
=======
# ECOM-RENTABILITE
>>>>>>> 4dba64fba20511a7caee6455d65c7833275f2017
