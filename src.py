# %% [markdown]
# ### import et installations

# %%
# installer si necessaire :
# pip install pandas statsmodels numpy seaborn matplotlib
import pandas as pd

# %% [markdown]
# ## Data Import

# %% [markdown]
# ### choix des colonnes et chargement du dataset

# %%
selected_columns = [
    # --- CIBLE (Target) ---
    'int_rate', 

    # --- Bloc 1 : Caractéristiques du prêt ---
    'term',
    'loan_amnt',
    'application_type',
    'purpose',
    'disbursement_method',

    # --- Bloc 2 : Revenus & capacité ---
    'annual_inc',
    'verification_status',
    'dti',

    # --- Bloc 3 : Historique de crédit ---
    'delinq_2yrs',
    'acc_now_delinq',
    'num_accts_ever_120_pd',
    'num_tl_30dpd',
    'num_tl_90g_dpd_24m',
    'pub_rec',
    'pub_rec_bankruptcies',
    'tax_liens',

    # --- Bloc 4 : Utilisation du crédit ---
    'revol_util',
    'revol_bal',
    'bc_util',
    'percent_bc_gt_75',
    'all_util',
    'total_bc_limit',
    'total_rev_hi_lim',

    # --- Bloc 5 : Structure portefeuille ---
    'open_acc',
    'total_acc',
    'num_rev_accts',
    'num_op_rev_tl',
    'num_actv_rev_tl',
    'mort_acc',

    # --- Bloc 6 : Ancienneté / Stabilité ---
    'emp_length',
    'mo_sin_old_rev_tl_op',
    'mo_sin_old_il_acct',
    'home_ownership',

    # --- Variables "Prudence" (Sélection de 2 majeures) ---
    'tot_cur_bal',
    'avg_cur_bal'
]

len(selected_columns)

# %% [markdown]
# ### Import

# %%
path = "../data/loan club"

# %%
# read randomly 500,000 rows from csv file not in order to have a representative sample
import random

df = pd.read_csv(
    f"{path}/loan_cleaned_1.csv", 
    index_col=0,
    usecols=selected_columns,
)
sample_size = 600_000
df = df.sample(n=sample_size, random_state=42)

print(f"Randomly sampled {df.shape[0]} rows.")

# %% [markdown]
# # Data Prepocessing

# %% [markdown]
# ### Une vue globale sur les donnees

# %%
df.columns

# %%
df.info()

# %%
df.isna().sum()

# %% [markdown]
# ### Distribution des variables

# %%
import matplotlib.pyplot as plt
import seaborn as sns

# distribution de la cible
plt.figure(figsize=(8, 5))
sns.histplot(df['int_rate'], bins=60, kde=True)
plt.title('Distribution of Interest Rates')
plt.xlabel('Interest Rate (%)')
plt.ylabel('Frequency')
plt.show()

# %% [markdown]
# ### Analyse de collinearite 

# %% [markdown]
# #### Analyse de multicolinearite

# %%
categorical_columns = df.select_dtypes(include=['object']).columns
numeric_cols = df.select_dtypes(include=['number']).columns

print("Categorical Columns:", categorical_columns.tolist())
print("Numeric Columns:", numeric_cols.tolist())

# %%
corr_matrix = df[numeric_cols].corr()

# %%
# hitmap of the correlation matrix
plt.figure(figsize=(15, 15))
sns.heatmap(corr_matrix, cmap='coolwarm', cbar=True, annot=True, fmt=".1f")
plt.title('Correlation Matrix Heatmap')

# %% [markdown]
# #### Analyse du VIF (Variance Inflation Factor)

# %%
import numpy as np
from statsmodels.stats.outliers_influence import variance_inflation_factor
from statsmodels.tools.tools import add_constant

def feature_select_vif(df, threshold=10.0):
    # 1. On ne garde que les numériques
    df_numeric = df.select_dtypes(include=[np.number]).copy()
    
    # 2. On enlève la cible (int_rate)
    if 'int_rate' in df_numeric.columns:
        df_numeric = df_numeric.drop(columns=['int_rate'])
        
    # 3. Nettoyage des NaN et Infinis (le VIF déteste ça)
    df_numeric = df_numeric.dropna().replace([np.inf, -np.inf], np.nan).dropna()
    
    # On ajoute une constante (intercept) nécessaire pour le calcul correct du VIF
    df_numeric = add_constant(df_numeric)
    
    dropped = True
    while dropped:
        variables = df_numeric.columns
        # Calcul du VIF pour chaque colonne
        vif = [variance_inflation_factor(df_numeric.values, i) for i in range(df_numeric.shape[1])]
        
        vif_df = pd.DataFrame({'Variable': variables, 'VIF': vif})
        
        # On ignore la constante ('const')
        vif_df = vif_df[vif_df['Variable'] != 'const']
        
        # On cherche le pire élève
        max_vif = vif_df['VIF'].max()
        
        if max_vif > threshold:
            feature_to_drop = vif_df.sort_values('VIF', ascending=False)['Variable'].iloc[0]
            print(f"🚫 Suppression de '{feature_to_drop}' (VIF = {max_vif:.2f})")
            df_numeric = df_numeric.drop(columns=[feature_to_drop])
        else:
            dropped = False
            
    print("\n✅ Nettoyage terminé. Variables restantes avec VIF <", threshold)
    print(df_numeric.columns.tolist())
    return df_numeric.columns.tolist()

# %%
final_vars = feature_select_vif(df)

# %% [markdown]
# #### suppression des collinearite parfaite:

# %%
# On ne regarde que le triangle supérieur pour ne pas avoir de doublons (A vs B et B vs A)
upper = corr_matrix.where(np.triu(np.ones(corr_matrix.shape), k=1).astype(bool))
# final_vars.remove('const')

# Trouve les colonnes avec une corrélation > 0.8
to_drop = [column for column in final_vars if any(upper[column] > 0.8)]

print("⚠️ Variables fortement corrélées à supprimer potentiellement :")
print(to_drop)

# Pour voir QUI est corrélé avec QUI (le détail)
print("\n🔍 Détails des couples > 0.8 :")
for col in to_drop:
    for row in upper.index:
        val = upper.loc[row, col]
        if val > 0.8:
            print(f"- {row} <--> {col} : {val:.2f}")

# %%
# todo: garder (revol_bal, bc_limit) et supprimer total_rev_hi_lim
to_drop = ['const', 'bc_util', 'avg_cur_bal', 'num_rev_accts']
final_cols = [var for var in final_vars if var not in to_drop] + ['int_rate']

# %%
## Les colonnes supprimer par l'analyse de colinearite:
numeric_cols.difference(final_cols).tolist()

# %%
## les colonnes finales à utiliser :
df = df[final_cols + categorical_columns.tolist()]
df.info()

# %% [markdown]
# #### Features Creation:

# %%
# Convertir en numérique (0 à 10)
def clean_emp(x):
    if pd.isna(x): return 0
    # Extrait le premier nombre trouvé
    return int(''.join(filter(str.isdigit, str(x))) or 0)

df['emp_length_num'] = df['emp_length'].apply(clean_emp)

# %%
df_final = df.drop(columns=['emp_length'])
numeric_cols = df_final.select_dtypes(include=['number']).columns
categorical_columns = df_final.select_dtypes(include=['object']).columns

# %% [markdown]
# # Le Modele

# %% [markdown]
# ## generation du formule

# %%
def get_formula(
    data,
    target,
    quantitatives_colonnes,
    categorielles_colonnes,
    threshold=0.3
):
    # Matrice de corrélation des variables quantitatives
    corr_matrix = data[quantitatives_colonnes].corr()

    # Triangle supérieur sans la diagonale
    upper_triangle = np.triu(
        np.ones(corr_matrix.shape), k=1
    ).astype(bool)

    # Extraction des corrélations fortes
    strong_corr = (
        corr_matrix
        .where(upper_triangle)
        .stack()
        .reset_index()
    )

    strong_corr.columns = ["variable_1", "variable_2", "correlation"]

    strong_corr = strong_corr[
        strong_corr["correlation"].abs() >= threshold
    ].sort_values(
        by="correlation",
        key=lambda x: x.abs(),
        ascending=False
    )

    # Interactions réelles
    interactions = strong_corr["variable_1"] + "*" + strong_corr["variable_2"]

    # Construction des parties de la formule
    quantitative_formula = " + ".join(quantitatives_colonnes)
    categorical_formula = " + ".join(
        f"C({col})" for col in categorielles_colonnes
    )
    interaction_formula = " + ".join(interactions)

    # Nettoyage si parties vides
    terms = [
        quantitative_formula,
        categorical_formula,
        interaction_formula
    ]
    terms = [t for t in terms if t]

    formula = f"{target} ~ " + " + ".join(terms)

    return formula


# %%
variables_numerical = numeric_cols.tolist().copy()
variables_numerical.remove('int_rate')

formule = get_formula(
    data=df_final,
    target='int_rate',
    quantitatives_colonnes=variables_numerical,  # Exclure la cible
    categorielles_colonnes=categorical_columns.tolist(),
    threshold=0.3
)

# %%
formule.count(' + ')

# %%
import statsmodels.api as sm
from statsmodels.formula.api import ols # OLS = Ordinary Least Squares

# %% [markdown]
# ## Model lineaire avec des termes "simple"

# %%
formule

# %%
model_ols = ols(
    formula = formule,
    data= df_final,
)

results_ols = model_ols.fit()
results_ols.summary()

# %% [markdown]
# #### anova

# %%
anova_table = sm.stats.anova_lm(results_ols, typ=2)
print(anova_table)

# %% [markdown]
# ## Modele avance

# %% [markdown]
# #### Les termes non lineaire

# %%
formule = formule.replace('int_rate', 'np.log(int_rate)').replace('annual_inc','np.log(annual_inc + 1)') + ' + np.power(dti, 2)' + ' + np.power(revol_util, 2)'
formule

# %%
## p-value non significative, on a enleve ces variables et reentre le modele
formule1 = formule.replace('emp_length_num +', '').replace('num_actv_rev_tl*total_bc_limit +', '').replace('open_acc*total_acc +', '').replace('total_acc*num_actv_rev_tl +', '')
formule1

# %%
model_advanced = ols(
    formula = formule1,
    data= df_final,
)

results_advanced = model_advanced.fit()
results_advanced.summary()

# %% [markdown]
# ### anova

# %%
anova_table = sm.stats.anova_lm(results_advanced, typ=2)
anova_table

# %% [markdown]
# ## Diagnostic du model

# %% [markdown]
# ### Residues

# %%
import scipy.stats as stats

residuals = results_advanced.resid
fitted = results_advanced.fittedvalues
influence = results_advanced.get_influence()

# 1. Homoscédasticité (Nuage de points)
# 1.1. Obtenir les résidus standardisés
standardized_residuals = influence.resid_studentized_internal

# 1.2. Calculer la racine carrée de la valeur absolue
sqrt_abs_std_res = np.sqrt(np.abs(standardized_residuals))

fig, ax = plt.subplots(1, 2, figsize=(16, 6))


# 1.3. Graphique Scale-Location
ax[0].scatter(fitted[:10_000], sqrt_abs_std_res[:10_000], alpha=0.3)
ax[0].axhline(y=np.nanmean(sqrt_abs_std_res), color='r', linestyle='--')
ax[0].set_xlabel('Valeurs Prédites (Fitted values)')
ax[0].set_ylabel('$\\sqrt{|Résidus\\ Standardisés|}$')
ax[0].set_title('Scale-Location Plot (Test de l\'Homoscédasticité)')


# 2. Normalité (QQ-Plot vs Poisson)

# On estime le paramètre lambda (mu) à partir de la moyenne de vos résidus ou de vos prédictions
# mu_estimate = np.mean(results_advanced.fittedvalues) 

# Utilisation de stats.probplot avec l'argument sparams pour la loi de Poisson
stats.probplot(
    residuals,
    dist="norm",
                # sparams=(mu_estimate,),
    plot=ax[1]
)
ax[1].set_title('QQ-Plot (Comparaison Loi Normale)')

plt.show()

# %% [markdown]
# ### Les Point influents

# %%

leverage = influence.hat_matrix_diag
cooks_d = influence.cooks_distance[0]
n = len(df_final)
p = len(results_advanced.params) # Nombre de paramètres (constante incluse)

# 2. Définition des seuils
leverage_threshold = 2 * p / n
theorical_cook_threshold = 4 / (n - p) # c'est le seuil theorique mais qui devient tres sensible quand n est tres grand
our_cook_threshold = 0.1  # nous avons choisi un seuil fixe de 0.1 qui est plus pertinent dans notre contexte

# 3. Création des graphiques
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(18, 6))

# --- Graphique des Leviers ---
ax1.stem(np.arange(len(leverage)), leverage, markerfmt=",")
ax1.axhline(y=leverage_threshold, color='r', linestyle='--', label=f'Seuil (2p/n) = {leverage_threshold:.5f}')
ax1.set_title('Leviers (Leverage) par Observation')
ax1.set_xlabel('Index des observations')
ax1.set_ylabel('Valeur du Levier ($h_{ii}$)')
ax1.legend()

# --- Graphique de la Distance de Cook ---
ax2.stem(np.arange(len(cooks_d)), cooks_d, markerfmt=",")
ax2.axhline(y=theorical_cook_threshold, color='r', linestyle='--', label=f'Seuil (4/n) = {theorical_cook_threshold:.5f}')
# Optionnel : Ajout du seuil absolu de 0.5 si vous avez encore des points très hauts
ax2.axhline(y=our_cook_threshold, color='orange', linestyle='-.', label=f'Seuil critique ({our_cook_threshold})')
ax2.set_title('Distance de Cook par Observation')
ax2.set_xlabel('Index des observations')
ax2.set_ylabel('Distance de Cook')
ax2.legend()

plt.tight_layout()
plt.show()

# %% [markdown]
# ## Eleminer les point aberrants et restimer le model:

# %%
# Afficher les points très influents (s'il y en a)
points_influents = np.where((cooks_d > our_cook_threshold) | (np.isnan(cooks_d)))[0]
print(f"Nombre de points très influents (Cook > {our_cook_threshold}) : {len(points_influents)}")

# %%
# Identifier les indices des points influents

print(f"Indices des points à supprimer : {points_influents}")
print(f"Valeurs de Cook correspondantes : {cooks_d[points_influents]}")

# %%
# 1. Identifier les POSITIONS (0, 1, 2...) des points à supprimer
# (C'est ce que tu as déjà fait avec np.where)
indices_positions = np.where((cooks_d > our_cook_threshold) | (np.isnan(cooks_d)))[0]

# 2. Créer un Masque Booléen (Vrai/Faux)
# On crée un tableau de "Vrai" de la taille de ton dataset
mask_to_keep = np.ones(len(df_final), dtype=bool)

# On met à "Faux" les positions identifiées comme aberrantes
mask_to_keep[indices_positions] = False

# 3. Filtrer avec .iloc (Sélection par Position pure)
# On dit au DataFrame : "Garde uniquement les lignes où le masque est Vrai"
df_final_clean = df_final.iloc[mask_to_keep]

# Vérification rapide
print(f"Lignes avant : {len(df_final)}")
print(f"Lignes après : {len(df_final_clean)}")
print(f"Points supprimés : {len(df_final) - len(df_final_clean)}")

# %%
# 3. Relancer le Modèle Log sur les données propres
model_final = ols(
    formula = formule1,
    data= df_final_clean,
).fit()


print("\n--- RÉSULTAT FINAL APRÈS NETTOYAGE ---")
print(f"Ancien R-squared : {results_advanced.rsquared:.4f}")
print(f"Nouveau R-squared : {model_final.rsquared:.4f}")
print(model_final.summary())

# %% [markdown]
# ## Modele GLM
# **Le taux d'interet d'un pret ayant comportement asymetrique semblable a une distribution de poisson, nous proposons le modele GLM ci-dessous base sur la famille de poisson. Cela permet de rendre le modele encore plus performant et donc de pouvoir expliquer plus de la variance de la cible qui est le taux d'interet**

# %%
formule_glm = formule1.replace('np.log(int_rate)', 'int_rate')
formule_glm

# %%
# import glm
from statsmodels.formula.api import glm
model_glm = glm(
    formula = formule_glm,
    data= df_final, # ou df_final_clean ?
    family=sm.families.Poisson()
)

# %%
results_glm= model_glm.fit()
results_glm.summary()


