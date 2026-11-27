# [IA] Copilot SDK - Apoio na implementacao das passadas de K-Means e exportacao dos resultados
from pathlib import Path
import json

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from sklearn.cluster import KMeans
from sklearn.metrics import confusion_matrix, precision_recall_fscore_support
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA


ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data" / "parte_comum" / "winequality-red.csv"
OUT = ROOT / "out" / "parte_comum"
RANDOM_STATE = 42


def map_clusters_to_classes(y_true, cluster_labels):
    mapping = {}
    for cluster in np.unique(cluster_labels):
        mask = cluster_labels == cluster
        values, counts = np.unique(y_true[mask], return_counts=True)
        mapping[int(cluster)] = int(values[counts.argmax()])
    return mapping


def class_metrics(y_true, y_mapped, labels):
    cm = confusion_matrix(y_true, y_mapped, labels=labels)
    precision, recall, f1, support = precision_recall_fscore_support(
        y_true, y_mapped, labels=labels, zero_division=0
    )
    rows = []
    for i, label in enumerate(labels):
        rows.append({
            "classe": int(label),
            "precision": float(precision[i]),
            "recall": float(recall[i]),
            "f1": float(f1[i]),
            "suporte": int(support[i]),
        })
    accuracy = float(np.mean(np.asarray(y_true) == np.asarray(y_mapped)))
    return cm, pd.DataFrame(rows), accuracy


def run_pass(X_scaled, y, k, name):
    model = KMeans(n_clusters=k, random_state=RANDOM_STATE, n_init=20)
    clusters = model.fit_predict(X_scaled)
    mapping = map_clusters_to_classes(y, clusters)
    mapped = np.array([mapping[int(c)] for c in clusters])

    labels = sorted(np.unique(y).tolist())
    cm, metrics, accuracy = class_metrics(y, mapped, labels)

    pd.DataFrame(cm, index=[f"real_{x}" for x in labels],
                 columns=[f"pred_mapeado_{x}" for x in labels]).to_csv(
        OUT / f"matriz_confusao_{name}.csv"
    )
    metrics.to_csv(OUT / f"metricas_{name}.csv", index=False)
    pd.DataFrame({
        "linha_csv": np.arange(2, len(y) + 2),
        "classe_real": y,
        "cluster": clusters,
        "classe_mapeada": mapped,
    }).to_csv(OUT / f"clusters_{name}.csv", index=False)

    plt.figure(figsize=(9, 7))
    pca = PCA(n_components=2, random_state=RANDOM_STATE)
    coords = pca.fit_transform(X_scaled)
    palette = sns.color_palette("tab10", k)
    for cluster in range(k):
        mask = clusters == cluster
        plt.scatter(coords[mask, 0], coords[mask, 1],
                    s=24, alpha=0.70, color=palette[cluster],
                    label=f"Cluster {cluster}")
    plt.title(f"K-Means ({name}) - {k} clusters")
    plt.xlabel(f"PCA 1 ({pca.explained_variance_ratio_[0]:.1%})")
    plt.ylabel(f"PCA 2 ({pca.explained_variance_ratio_[1]:.1%})")
    plt.legend(title="Grupos", bbox_to_anchor=(1.02, 1), loc="upper left")
    plt.tight_layout()
    plt.savefig(OUT / f"clusters_{name}.png", dpi=180)
    plt.close()

    plt.figure(figsize=(8, 6))
    sns.heatmap(cm, annot=True, fmt="d", cmap="Blues",
                xticklabels=labels, yticklabels=labels)
    plt.title(f"Matriz de confusao mapeada - {name}")
    plt.xlabel("Classe mapeada")
    plt.ylabel("Classe real")
    plt.tight_layout()
    plt.savefig(OUT / f"matriz_confusao_{name}.png", dpi=180)
    plt.close()
    return {
        "k": k,
        "accuracy": accuracy,
        "cluster_to_majority": mapping,
        "silhouette": None,
    }


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(DATA, sep=";")
    y = df["quality"].to_numpy()
    X = df.drop(columns=["quality"])
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    inertias = []
    silhouettes = {}
    ks = list(range(2, 11))
    for k in ks:
        model = KMeans(n_clusters=k, random_state=RANDOM_STATE, n_init=20)
        labels = model.fit_predict(X_scaled)
        inertias.append(model.inertia_)
        from sklearn.metrics import silhouette_score
        silhouettes[k] = float(silhouette_score(X_scaled, labels))

    elbow = pd.DataFrame({"k": ks, "inertia": inertias, "silhouette": [silhouettes[k] for k in ks]})
    elbow.to_csv(OUT / "cotovelo_kmeans.csv", index=False)

    plt.figure(figsize=(9, 5))
    plt.plot(elbow["k"], elbow["inertia"], marker="o", linewidth=2)
    plt.title("Metodo do Cotovelo - K-Means")
    plt.xlabel("Numero de clusters (k)")
    plt.ylabel("Inercia")
    plt.xticks(ks)
    plt.grid(alpha=0.25)
    plt.tight_layout()
    plt.savefig(OUT / "cotovelo_kmeans.png", dpi=180)
    plt.close()

    # Metodo do Cotovelo: maior distancia perpendicular dos pontos a reta
    # que liga os extremos da curva normalizada de inercia.
    x = elbow["k"].to_numpy(dtype=float)
    y_inertia = elbow["inertia"].to_numpy(dtype=float)
    x_norm = (x - x.min()) / (x.max() - x.min())
    y_norm = (y_inertia - y_inertia.min()) / (y_inertia.max() - y_inertia.min())
    p1 = np.array([x_norm[0], y_norm[0]])
    p2 = np.array([x_norm[-1], y_norm[-1]])
    distances = []
    for px, py in zip(x_norm, y_norm):
        point = np.array([px, py])
        cross_value = abs((p2[0] - p1[0]) * (p1[1] - point[1]) -
                          (p1[0] - point[0]) * (p2[1] - p1[1]))
        distances.append(float(cross_value / np.linalg.norm(p2 - p1)))
    best_k = int(x[int(np.argmax(distances))])
    # Para o Wine Quality, as notas reais observadas sao classes 3 a 8.
    real_k = int(df["quality"].nunique())
    livre = run_pass(X_scaled, y, best_k, "livre")
    fixo = run_pass(X_scaled, y, real_k, "fixo")

    summary = {
        "dataset": "Wine Quality RED",
        "padronizacao": "StandardScaler",
        "k_livre_criterio": "distancia perpendicular dos pontos da curva de inercia",
        "k_livre": livre["k"],
        "k_fixo_classes_reais": fixo["k"],
        "classes_reais": sorted(np.unique(y).tolist()),
        "passada_livre": livre,
        "passada_fixa": fixo,
    }
    (OUT / "kmeans_resultados.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
