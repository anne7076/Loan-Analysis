# Dictionnaire des Variables du Dataset Lending Club

Ce document regroupe les définitions des variables utilisées dans le cadre de la modélisation du taux d'intérêt.

## 1. Variable Cible (Target)

`int_rate` : Taux d’intérêt appliqué au prêt accordé à l’emprunteur.

## 2. Caractéristiques du Prêt

`term` : Durée du prêt exprimée en mois (36 ou 60 mois).

`loan_amnt` : Montant total du prêt demandé par l'emprunteur.

`application_type` : Indique si la demande de prêt est individuelle ou conjointe avec deux co-emprunteurs.

`purpose` : Objet du prêt déclaré par l’emprunteur (consolidation de dettes, achat, travaux, etc.).

`disbursement_method` : Mode de versement du prêt, soit en espèces, soit par paiement direct.

## 3. Situation de l'Emprunteur

`annual_inc` : Revenu annuel déclaré par l’emprunteur.

`verification_status` : Statut de vérification du revenu de l’emprunteur (non vérifié, source vérifiée ou revenu vérifié).

`home_ownership` : Statut d’occupation du logement de l’emprunteur (locataire, propriétaire, hypothécaire ou autre).

`dti` : Ratio entre les dettes mensuelles et le revenu mensuel de l’emprunteur, hors hypothèque et hors prêt demandé.

## 4. Historique de Crédit et Incidents

`delinq_2yrs` : Nombre d’incidents de retard de paiement d’au moins 30 jours observés au cours des deux dernières années.

`acc_now_delinq` : Nombre de comptes actuellement en situation de retard de paiement.

`num_accts_ever_120_pd` : Nombre de comptes ayant connu un retard d’au moins 120 jours au cours de leur historique.

`num_tl_30dpd` : Nombre de comptes actuellement en retard d’au moins 30 jours.

`num_tl_90g_dpd_24m` : Nombre de comptes ayant connu un retard d’au moins 90 jours au cours des 24 derniers mois.

`pub_rec_bankruptcies` : Nombre de faillites enregistrées dans les dossiers publics.

`tax_liens` : Nombre de privilèges fiscaux enregistrés au nom de l’emprunteur.

## 5. Utilisation et Lignes de Crédit

`open_acc` : Nombre de lignes de crédit actuellement ouvertes.

`total_acc` : Nombre total de lignes de crédit figurant dans le dossier de l’emprunteur.

`revol_bal` : Solde total des crédits renouvelables détenus par l’emprunteur.

`revol_util` : Taux d’utilisation du crédit renouvelable, correspondant à la part du crédit utilisé par rapport au crédit disponible.

`all_util` : Taux global d’utilisation du crédit sur l’ensemble des comptes.

`tot_cur_bal` : Solde total actuel de l’ensemble des comptes de crédit de l’emprunteur.

`total_bc_limit` : Limite totale de crédit associée aux cartes bancaires.

`percent_bc_gt_75` : Pourcentage de cartes bancaires dont l’utilisation dépasse 75 % de la limite de crédit.

`num_actv_rev_tl` : Nombre de comptes renouvelables actuellement actifs.

## 6. Ancienneté et Diversité du Crédit

`mo_sin_old_il_acct` : Nombre de mois écoulés depuis l’ouverture du plus ancien compte à remboursement échelonné.

`mo_sin_old_rev_tl_op` : Nombre de mois écoulés depuis l’ouverture du plus ancien compte renouvelable.

`mort_acc` : Nombre de comptes hypothécaires détenus par l’emprunteur.
