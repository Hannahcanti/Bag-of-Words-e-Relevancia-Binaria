import pandas as pd

# ===============================
# 1 Caminhos dos arquivos
# ===============================
features_path = "saida.csv"
labels_path = "fator_contribuinte.csv"

# ===============================
# 2 Leitura dos CSVs
# ===============================
df_features = pd.read_csv(features_path, encoding="utf-8", low_memory=False)
df_labels = pd.read_csv(labels_path, encoding="latin-1", low_memory=False)

# ===============================
# 3 Diagnóstico inicial
# ===============================
print("Diagnóstico inicial:")
print(f"Features: {len(df_features)} linhas | Labels: {len(df_labels)} linhas")
print(f"Ocorrências únicas em Features: {df_features['ocorrencia'].nunique()}")
print(f"Ocorrências únicas em Labels:   {df_labels['ocorrencia'].nunique()}")

# ===============================
# 4 Agrupar rótulos repetidos
# ===============================
df_labels_grouped = (
    df_labels
    .groupby('ocorrencia')['fator_area']
    .apply(lambda x: ', '.join(sorted(set(str(v).strip() for v in x))))
    .reset_index()
)

print(f"\nApós agrupamento: {len(df_labels_grouped)} ocorrências únicas de rótulo")

# ===============================
# 5 Interseção das ocorrências
# ===============================
ocorrencias_comuns = set(df_features['ocorrencia']).intersection(df_labels_grouped['ocorrencia'])
print(f"Ocorrências em comum: {len(ocorrencias_comuns)}")


df_features_filtrado = df_features[df_features['ocorrencia'].isin(ocorrencias_comuns)].copy()
df_labels_filtrado = df_labels_grouped[df_labels_grouped['ocorrencia'].isin(ocorrencias_comuns)].copy()

# ===============================
# 6 Merge final
# ===============================
df_merged = pd.merge(df_features_filtrado, df_labels_filtrado, on='ocorrencia', how='inner')
print(f"🔗 Merge final: {len(df_merged)} amostras combinadas")

# ===============================
# 7 Converter valores numéricos → frequências normalizadas
# ===============================
from sklearn.preprocessing import MinMaxScaler


scaler = MinMaxScaler()
features_cols = [c for c in df_features_filtrado.columns if c != 'ocorrencia']
df_merged[features_cols] = scaler.fit_transform(df_merged[features_cols])

# ===============================
# 8 Transformar rótulos em one-hot (multi-label)
# ===============================
df_merged['fator_area'] = df_merged['fator_area'].str.split(', ')
dummies = df_merged['fator_area'].str.join('|').str.get_dummies()

# ===============================
# 9 Separar X e y
# ===============================
X = df_merged.drop(columns=['fator_area'])
y = pd.concat([df_merged[['ocorrencia']], dummies], axis=1)

# ===============================
# 10 Salvar resultados
# ===============================
X.to_csv("X_features.csv", index=False)
y.to_csv("y_labels.csv", index=False)

# ===============================
# 11 Resumo final
# ===============================
print("\nDataset preparado com sucesso!")
print(f"Features salvas em: X_features.csv ({len(X)} linhas)")
print(f"Labels salvos em:   y_labels.csv ({len(y)} linhas)")
print(f"Total de rótulos únicos: {len(dummies.columns)} → {list(dummies.columns)}")
