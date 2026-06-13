# -*- coding: utf-8 -*-
"""
Dashboard Streamlit — Klasifikasi Serangan Siber pada Sistem UAV
Menjalankan:  streamlit run app.py
Prasyarat  :  jalankan dulu Klasifikasi_Serangan_UAV_RandomForest.ipynb sampai sel terakhir agar
              file 'model_uav.pkl' terbentuk.
"""
import os
import joblib
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st

st.set_page_config(page_title="Deteksi Serangan Siber UAV", layout="wide")

BUNDLE_PATH = "model_uav.pkl"


@st.cache_resource
def load_bundle(path):
    return joblib.load(path)


# ---------------------------------------------------------------- Header
st.title("Dashboard Klasifikasi Serangan Siber pada Sistem UAV")
st.caption("Random Forest + K-Means · Metodologi CRISP-DM · Dataset Drone-Based "
           "Malware Detection (DBMD)")

if not os.path.exists(BUNDLE_PATH):
    st.error(f"File **{BUNDLE_PATH}** belum ada. Jalankan dulu seluruh sel pada "
             f"`Klasifikasi_Serangan_UAV_RandomForest.ipynb` hingga selesai untuk membuatnya.")
    st.stop()

b = load_bundle(BUNDLE_PATH)
classes = b["target_classes"]

tab1, tab2, tab3, tab4 = st.tabs(
    ["Ringkasan Dataset", "Performa Model", "Prediksi", "Clustering"])

# ---------------------------------------------------------------- Tab 1
with tab1:
    st.subheader("Ringkasan Dataset Master")
    c1, c2, c3 = st.columns(3)
    c1.metric("Jumlah Sampel", f"{b['master_shape'][0]:,}")
    c2.metric("Jumlah Fitur", b["n_features"])
    c3.metric("Jumlah Kelas", len(classes))

    st.subheader("Distribusi Kelas Serangan (attack_type)")
    cc = pd.Series(b["class_counts"]).sort_values(ascending=False)
    fig, ax = plt.subplots(figsize=(6, 3.2))
    sns.barplot(x=cc.index, y=cc.values, ax=ax)
    ax.set_xlabel("Tipe Serangan"); ax.set_ylabel("Jumlah Sampel")
    for i, v in enumerate(cc.values):
        ax.text(i, v, f"{v:,}", ha="center", va="bottom", fontsize=9)
    st.pyplot(fig)
    st.info("Dataset tergolong **seimbang** — ketiga kelas berjumlah hampir sama.")

# ---------------------------------------------------------------- Tab 2
with tab2:
    st.subheader("Metrik Performa Random Forest")
    st.metric("Akurasi pada Data Uji", f"{b['accuracy'] * 100:.2f}%")

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("**Confusion Matrix**")
        fig, ax = plt.subplots(figsize=(5, 4))
        sns.heatmap(b["confusion_matrix"], annot=True, fmt="d", cmap="Blues",
                    xticklabels=classes, yticklabels=classes, ax=ax)
        ax.set_xlabel("Prediksi"); ax.set_ylabel("Aktual")
        st.pyplot(fig)
    with col2:
        st.markdown("**Classification Report**")
        rep = pd.DataFrame(b["report"]).T
        st.dataframe(rep.style.format("{:.3f}"), use_container_width=True)

    st.markdown("**20 Fitur Paling Berpengaruh (Gini Importance)**")
    imp = b["importances"].head(20)
    fig, ax = plt.subplots(figsize=(7, 6))
    sns.barplot(x=imp.values, y=imp.index, ax=ax)
    ax.set_xlabel("Tingkat Kepentingan")
    ax.set_ylabel("Fitur")
    st.pyplot(fig)

# ---------------------------------------------------------------- Tab 3
with tab3:
    st.subheader("Coba Prediksi pada Sampel Data Uji")
    st.write("Pilih satu baris sampel dari data uji; model akan memprediksi tipe "
             "serangannya dan dibandingkan dengan label sebenarnya.")

    Xd = b["X_demo"]
    yd = b["y_demo"]
    i = st.number_input(f"Indeks sampel (0 – {len(Xd) - 1})",
                        min_value=0, max_value=len(Xd) - 1, value=0, step=1)

    row = Xd.iloc[[i]]
    pred = int(b["model"].predict(row)[0])
    proba = b["model"].predict_proba(row)[0]
    predicted, actual = classes[pred], classes[int(yd[i])]

    c1, c2 = st.columns(2)
    c1.metric("Prediksi Model", predicted)
    c2.metric("Label Aktual", actual)
    if predicted == actual:
        st.success("Prediksi BENAR")
    else:
        st.error("Prediksi SALAH")

    with st.expander("Lihat nilai fitur sampel ini"):
        st.dataframe(row.T, use_container_width=True)

    st.markdown("**Probabilitas tiap kelas**")
    st.bar_chart(pd.Series(proba, index=classes))

# ---------------------------------------------------------------- Tab 4
with tab4:
    st.subheader("Analisis Cluster K-Means vs Tipe Serangan")
    st.write("Tabulasi silang antara cluster hasil K-Means (k=3) dengan label "
             "`attack_type` sebenarnya:")
    st.dataframe(b["cluster_crosstab"], use_container_width=True)
    st.info("Distribusi tipe serangan yang **hampir merata** di setiap cluster "
            "menunjukkan fitur tidak membentuk kelompok alami yang selaras dengan "
            "jenis serangan — konsisten dengan akurasi klasifikasi ~33%.")

# ---------------------------------------------------------------- Sidebar
with st.sidebar:
    st.header("Tentang Dashboard")
    st.write("Dashboard ini merupakan tahap **Deployment** dari pipeline CRISP-DM "
             "untuk klasifikasi serangan siber pada sistem UAV.")
    st.write("**Algoritma:** Random Forest (klasifikasi) & K-Means (clustering).")
    st.write("**Catatan akademis:** akurasi ~33% mencerminkan keterbatasan dataset "
             "(antar-sumber tidak memiliki relasi yang valid), bukan kesalahan model.")
