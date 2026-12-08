
# ===== 1. Importer les bibliothèques =====
import shutil
import mlflow.sklearn
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

# ===== 2. Lire et préparer les données =====
df = pd.read_csv("churn_data.csv")

# Vérifier que les colonnes nécessaires existent
if "churn" not in df.columns or "abonnement" not in df.columns:
    raise ValueError("Les colonnes 'churn' et 'abonnement' sont nécessaires.")

# Séparer les variables explicatives et la variable cible
X = pd.get_dummies(
    df.drop(columns=["churn"]),
    columns=["abonnement"]
)

y = df["churn"]

# ===== 3. Entraîner le modèle =====
modele = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

modele.fit(X, y)

# ===== 4. Sauvegarder le modèle =====
# Supprimer l'ancien dossier s'il existe
shutil.rmtree("model", ignore_errors=True)

# Sauvegarder le modèle avec MLflow
mlflow.sklearn.save_model(
    sk_model=modele,
    path="model",
    serialization_format="cloudpickle"
)

print("Modèle entraîné et sauvegardé dans le dossier model/")
