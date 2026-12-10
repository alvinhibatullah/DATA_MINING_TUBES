# Klasifikasi Serangan Siber pada Sistem UAV (Data Mining)

Proyek **Tugas Besar Data Mining** yang menerapkan metodologi **CRISP-DM** secara menyeluruh untuk mengklasifikasikan serangan siber multikelas (`DDoS`, `malware`, dan `phishing`) pada sistem **UAV (Unmanned Aerial Vehicle)** menggunakan dataset **Drone-Based Malware Detection (DBMD)**. Pipeline analisis di dalam **Jupyter Notebook** menggabungkan pemodelan **Random Forest** (klasifikasi *supervised*) dan **K-Means Clustering** (*unsupervised*), lalu mengekspor model ke **`model_uav.pkl`** untuk disajikan melalui **dashboard interaktif Streamlit**.

### Fitur Utama
- **Pipeline CRISP-DM lengkap:** tersusun sistematis di `Klasifikasi_Serangan_UAV_RandomForest.ipynb`, mulai dari *Business Understanding*, *Data Understanding*, *Data Preparation*, *Modeling*, *Evaluation*, analisis pola *unsupervised*, hingga *Deployment*.
- **Penggabungan 4 sumber data UAV (DBMD):** memadukan `network_traffic_data.csv`, `drone_data.csv`, `environmental_data.csv`, dan `malware_detection_data.csv` dengan variabel target seimbang `attack_type` (`DDoS`, `malware`, `phishing`).
- **Klasifikasi Random Forest + evaluasi lengkap:** menggunakan *stratified train-test split* **`80:20`**, mengevaluasi performa melalui akurasi, *classification report* (*precision*, *recall*, *F1-score*), *confusion matrix*, serta peringkat 20 fitur paling berpengaruh (*Gini importance*).
- **Eksplorasi pola dengan K-Means Clustering (`k = 3`):** memanfaatkan standardisasi fitur (`StandardScaler`), *Elbow Method*, proyeksi **PCA 2D**, dan tabulasi silang cluster terhadap label `attack_type`.
- **Dashboard interaktif Streamlit (`app.py`):** memuat bundel `model_uav.pkl` dan menyediakan 4 tab eksplorasi interaktif beserta simulasi prediksi per baris sampel data uji.
- **Launcher cepat Windows (`jalankan_dashboard.bat`):** membuka server Streamlit pada port **`8501`** sekaligus *tunnel* **ngrok** secara otomatis di dua jendela terpisah.

---

## Alur Pipeline Notebook

Tahapan di dalam `Klasifikasi_Serangan_UAV_RandomForest.ipynb`:

1. **Fase 1 & 2 — Business Understanding & Import Library:** perumusan tujuan deteksi serangan siber UAV dan pemuatan pustaka analisis.
2. **Fase 3 — Data Understanding:** pembacaan 4 file CSV, pratinjau sampel data, serta pemeriksaan distribusi tiga kelas target (`DDoS`, `malware`, `phishing`).
3. **Fase 4 — Data Preparation:** penggabungan tabel (`pd.concat`), penghapusan kolom identitas/teks mentah (`timestamp`, `source_ip`, `destination_ip`, `payload_data`, `drone_id`), pengecekan nilai kosong, *label encoding*, serta *stratified train-test split* `80:20`.
4. **Fase 5 & 6 — Modeling & Evaluation (Random Forest):** pelatihan `RandomForestClassifier`, prediksi data uji, *classification report*, *confusion matrix*, dan *feature importance*.
5. **Fase 5B — K-Means Clustering (*Unsupervised*):** normalisasi `StandardScaler`, penentuan jumlah cluster dengan *Elbow Method*, pembentukan cluster final `k = 3`, visualisasi proyeksi PCA 2D, serta *crosstab* cluster vs `attack_type`.
6. **Fase 7 — Deployment:** penyimpanan model, metrik evaluasi, serta sampel data uji demo ke dalam file `model_uav.pkl`.

> **Catatan akademis:** akurasi klasifikasi (~33%) serta sebaran label serangan yang hampir merata di setiap cluster K-Means mencerminkan keterbatasan relasi antar-sumber pada dataset yang digunakan (digabung per indeks baris tanpa kunci relasi yang valid), bukan kesalahan implementasi algoritma.

---

## Tampilan Tab Dashboard Streamlit

| Tab | Konten yang Ditampilkan |
| :--- | :--- |
| **Ringkasan Dataset** | Metrik jumlah sampel, jumlah fitur, jumlah kelas, & grafik batang distribusi `attack_type` |
| **Performa Model** | Akurasi data uji, *heatmap confusion matrix*, tabel *classification report*, & 20 fitur terpenting (*Gini importance*) |
| **Prediksi** | Pemilihan indeks sampel data uji, perbandingan prediksi vs label aktual, rincian nilai fitur, & grafik probabilitas tiap kelas |
| **Clustering** | Tabulasi silang hasil cluster K-Means (`k = 3`) terhadap label `attack_type` sebenarnya |

---

## Struktur Folder

```text
.
├── Klasifikasi_Serangan_UAV_RandomForest.ipynb   # Notebook utama pipeline CRISP-DM
├── app.py                                        # Aplikasi dashboard web Streamlit (4 tab)
├── model_uav.pkl                                 # Bundel model & metrik hasil ekspor notebook
├── network_traffic_data.csv                      # Dataset lalu lintas jaringan UAV
├── drone_data.csv                                # Dataset telemetri drone
├── environmental_data.csv                        # Dataset kondisi lingkungan
├── malware_detection_data.csv                    # Dataset indikator malware & label attack_type
├── jalankan_dashboard.bat                        # Skrip launcher Windows (Streamlit + ngrok)
├── requirements.txt                              # Daftar dependensi Python
└── README.md
```

---

## Cara Menjalankan di Lokal

Pastikan **Python 3** sudah terpasang di perangkat Anda.

1. **Clone repositori & masuk ke direktori proyek:**
   ```bash
   git clone https://github.com/alvinhibatullah/DATA_MINING_TUBES.git
   cd DATA_MINING_TUBES
   ```
2. **Buat *virtual environment* (disarankan) & pasang dependensi:**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   ```
   *(Dependensi: `pandas`, `numpy`, `scikit-learn`, `matplotlib`, `seaborn`, `streamlit`, dan `joblib`.)*
3. **Jalankan dashboard Streamlit:**
   ```bash
   streamlit run app.py
   ```
   Lalu buka `http://localhost:8501` di browser. *(File `model_uav.pkl` sudah tersedia di repositori; jika ingin melatih ulang atau memperbaruinya, jalankan seluruh sel di `Klasifikasi_Serangan_UAV_RandomForest.ipynb`.)*
4. **Opsional — berbagi lewat ngrok (Windows):**  
   Klik dua kali `jalankan_dashboard.bat` (memerlukan `.venv` aktif di folder proyek dan CLI `ngrok` yang sudah terpasang) untuk menjalankan Streamlit dan `ngrok http 8501` bersamaan.
