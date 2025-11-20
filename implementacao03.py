import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split, learning_curve
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    confusion_matrix, roc_curve, auc, f1_score, accuracy_score
)

# ============================================
# 1. Carregamento dos dados
# ============================================

X = pd.read_csv("X_features.csv")
y = pd.read_csv("y_labels.csv")

if 'ocorrencia' in y.columns:
    ids = y['ocorrencia']
    y = y.drop(columns=['ocorrencia'])

X, y = X.align(y, join='inner', axis=0)

# ============================================
# 2. Divisão em treino / validação / teste
# ============================================

X_train, X_temp, y_train, y_temp = train_test_split(X, y, test_size=0.30, random_state=42)
X_val, X_test, y_val, y_test = train_test_split(X_temp, y_temp, test_size=1/3, random_state=42)

# ============================================
# 3. Padronização
# ============================================

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_val_scaled = scaler.transform(X_val)
X_test_scaled = scaler.transform(X_test)

# ============================================
# 4. Modelo binário independente para cada rótulo
# ============================================

models = {}   # dicionário para armazenar cada modelo
y_pred = pd.DataFrame(index=y_test.index, columns=y.columns)
y_score = {}

for col in y.columns:
    clf = LogisticRegression(max_iter=1000)
    clf.fit(X_train_scaled, y_train[col])
    models[col] = clf
    
    # Previsões
    y_pred[col] = clf.predict(X_test_scaled)
    y_score[col] = clf.predict_proba(X_test_scaled)[:, 1]  # probabilidade do rótulo 1

# ============================================
# 5. Avaliação no conjunto de teste
# ============================================

acc = (y_pred == y_test).mean().mean()  # acurácia média por rótulo
f1 = f1_score(y_test, y_pred, average='micro')

print(f"\nAcurácia média: {acc:.3f}")
print(f"F1-score (micro): {f1:.3f}\n")

# Mostrar previsões
print("=== Previsões no conjunto de teste ===")
for oc, pred in zip(ids.iloc[y_test.index], y_pred.values):
    print(f"{oc} - {pred}")

# ============================================
# Matrizes de confusão por classe
# ============================================
for col in y.columns:
    cm = confusion_matrix(y_test[col], y_pred[col])
    plt.figure(figsize=(6,5))
    sns.heatmap(cm, annot=True, fmt="d", cmap="Blues")
    plt.title(f"Matriz de Confusão - {col}")
    plt.xlabel("Previsto")
    plt.ylabel("Real")
    plt.tight_layout()
    plt.savefig(f"matriz_confusao_{col}.png")
    plt.close()

# ============================================
# Importância das features (coeficientes) por classe
# ============================================
for col in y.columns:
    coef = np.abs(models[col].coef_[0])
    top_idx = np.argsort(coef)[-10:]  # top 10 features
    plt.figure(figsize=(8,5))
    plt.barh(X.columns[:len(coef)][top_idx], coef[top_idx])  # compatibilidade com tamanho
    plt.title(f"Top 10 Features mais Relevantes ({col})")
    plt.xlabel("Importância (|coef|)")
    plt.tight_layout()
    plt.savefig(f"importancia_features_{col}.png")
    plt.close()
