# Submission Akhir: Menyelesaikan Permasalahan Institusi Pendidikan

- **Nama:** Muhamad Rifqi Afriansyah
- **Email:** rifqiaf7@gmail.com
- **Id Dicoding:** rifqiafr

## Business Understanding

Jaya Jaya Institut merupakan institusi pendidikan tinggi yang telah berdiri sejak tahun 2000 dan telah mencetak banyak lulusan bereputasi baik. Meskipun demikian, institusi ini menghadapi tantangan serius berupa tingginya jumlah mahasiswa yang tidak menyelesaikan pendidikannya (*dropout*).

Tingginya angka *dropout* berdampak pada menurunnya tingkat kelulusan institusi, hilangnya potensi pendapatan pendidikan, serta berkurangnya efektivitas pembinaan akademik. Oleh karena itu, Jaya Jaya Institut membutuhkan sistem pemantauan performa mahasiswa dan deteksi dini berbasis data agar mahasiswa yang berisiko *dropout* dapat segera diidentifikasi dan diberikan bimbingan khusus.

### Permasalahan Bisnis

1. **Tingginya angka *dropout* mahasiswa** tanpa pemetaan yang terstruktur mengenai faktor akademik, finansial, dan demografi yang paling berasosiasi dengannya.
2. **Belum adanya sistem deteksi dini** untuk memprediksi status mahasiswa (`Dropout`, `Enrolled`, `Graduate`) secara cepat agar intervensi bimbingan dapat dilakukan sebelum mahasiswa mengundurkan diri.
3. **Belum tersedianya dashboard pemantauan terpusat** yang mudah diakses oleh pihak akademik untuk memantau performa dan risiko mahasiswa.

### Cakupan Proyek

- **Tahapan:** *Data Understanding*, *Data Preparation* (ekspor dataset siap-dashboard & pemisahan fitur eksplisit), *Exploratory Data Analysis* (EDA) beserta uji *Chi-Square*, pembuatan *Business Dashboard* dengan **Metabase**, *Modeling* klasifikasi 3 kelas, *Evaluation*, serta *Deployment* aplikasi web interaktif dengan **Streamlit**.
- **Tools:** Python (`pandas`, `numpy`, `matplotlib`, `seaborn`, `scipy`, `scikit-learn`, `joblib`), **Metabase**, **Streamlit**, dan Jupyter Notebook.
- **Deliverables:** `notebook.ipynb`, `data_cleaned.csv`, `model/dropout_model.joblib`, `app.py`, `requirements.txt`, dan `README.md`.

### Persiapan

**Sumber data:** [Students' Performance Dataset (Dicoding)](https://github.com/dicodingacademy/dicoding_dataset/blob/main/students_performance/README.md)

**Setup Environment & Menjalankan Secara Lokal:**

```bash
# 1. Buat dan aktifkan virtual environment
python -m venv .venv
# Linux / macOS:
source .venv/bin/activate
# Windows:
.venv\Scripts\activate

# 2. Instal dependensi dengan versi terkunci
pip install -r requirements.txt

# 3. Jalankan aplikasi Streamlit (Dashboard & Prediksi)
streamlit run app.py
```

**Deploy ke Streamlit Community Cloud:**
1. Unggah seluruh file proyek (`app.py`, `requirements.txt`, `data_cleaned.csv`, `model/dropout_model.joblib`) ke repositori GitHub: [rifqiafr/student-dropout-monitoring](https://github.com/rifqiafr/student-dropout-monitoring).
2. Buka [share.streamlit.io](https://share.streamlit.io/), pilih **New app**, arahkan ke repositori GitHub (`main` branch, **Main file path:** `app.py`), lalu klik **Deploy**.
3. **Link Prototype Live:** [https://student-dropout-monitoringgit.streamlit.app/](https://student-dropout-monitoringgit.streamlit.app/)

## Business Dashboard (Metabase)

Dashboard pemantauan performa dan risiko *dropout* mahasiswa dibuat menggunakan **Metabase** pada koleksi `39-submission-akhir` dengan sumber data `Student's Performance` (`public.students_data_cleaned` dari `data_cleaned.csv`).

- **Akses Dashboard Lokal:** `http://localhost:3000/dashboard/68`
- **Kredensial Login Metabase:**
  - **Email:** `root@mail.com`
  - **Password:** `root123`

**Komponen Dashboard (12 Kartu & 4 Filter Interaktif):**
- **Filter Interaktif:** `Status SPP`, `Kelompok Usia`, `Beasiswa`, dan `Gender`.
- **KPI Utama:** `Total Mahasiswa` (4.424), `Tingkat Dropout (%)` (32,12%), `Tingkat Kelulusan (%)` (49,93%), dan `Mahasiswa Aktif (Enrolled)` (794).
- **Analisis Faktor Finansial & Demografi:** `Distribusi Status Mahasiswa`, `Dropout Rate (%) Berdasarkan Status Pembayaran SPP`, `Dropout Rate (%) Berdasarkan Status Beasiswa`, `Dropout Rate (%) Berdasarkan Kepemilikan Utang`, serta `Dropout Rate (%) Berdasarkan Kelompok Usia & Gender`.
- **Analisis Performa Akademik & Daftar Aksi:** `Rata-rata Mata Kuliah Lulus (Sem. 1 & 2) per Status`, `Rata-rata Nilai Akademik (Sem. 1 & 2) per Status`, serta tabel `Prioritas Intervensi: Mahasiswa Aktif (Enrolled) Berisiko Tinggi`.

**Menjalankan Ulang / Ekspor Database Metabase (Docker):**
```bash
# Ekspor database instance dari container Metabase (asumsi nama container: metabase)
docker cp metabase:/metabase-data/metabase.db.mv.db ./metabase.db.mv.db
```

## Prototype Sistem Machine Learning (Streamlit)

- **Link Aplikasi (Streamlit Community Cloud):** [https://student-dropout-monitoringgit.streamlit.app/](https://student-dropout-monitoringgit.streamlit.app/)
- **Source Code (`app.py`):** [rifqiafr/student-dropout-monitoring](https://github.com/rifqiafr/student-dropout-monitoring)

Aplikasi Streamlit menyediakan 3 tab utama untuk pihak manajemen akademik:
1. **📊 Dashboard Monitoring:** Menampilkan KPI (`Total Mahasiswa`, `Dropout Rate`, `Tingkat Kelulusan`, `Masih Aktif`), filter interaktif (`Status SPP`, `Beasiswa`, `Kelompok Usia`, `Gender`), serta visualisasi status mahasiswa, dampak tunggakan SPP & beasiswa, dan rata-rata mata kuliah lulus semester 1–2.
2. **🔍 Prediksi Individu:** Form simulasi input profil akademik dan finansial mahasiswa untuk memprediksi kelas (`Dropout`, `Enrolled`, `Graduate`) beserta probabilitasnya.
3. **📂 Prediksi Batch (CSV):** Unggah file CSV (`data_cleaned.csv` atau `data.csv`) untuk memprediksi banyak mahasiswa sekaligus dan mengunduh hasilnya dalam format CSV.

## Menjalankan Sistem Machine Learning

**Model terpilih:** **RandomForestClassifier** (`n_estimators=200`, `max_depth=16`, `min_samples_leaf=2`, `class_weight="balanced"`) dalam satu `Pipeline` utuh (`StandardScaler` untuk 27 fitur numerik/biner dan `OneHotEncoder` untuk 9 fitur nominal berkode angka), disimpan di `model/dropout_model.joblib`.

**Perbandingan Kandidat Model (5-Fold Stratified Cross-Validation pada Data Latih):**

| Model | CV Accuracy | CV F1-Macro |
| --- | --- | --- |
| HistGradientBoosting | 0,7768 | 0,7214 |
| **RandomForest** | **0,7607** | **0,7165** |
| LogisticRegression | 0,7513 | 0,7093 |
| GradientBoosting | 0,7799 | 0,7082 |

**Hasil Evaluasi pada Data Uji (`885` mahasiswa, proporsi asli):**
- **Accuracy:** `0,7480` | **F1-Macro:** `0,7041` | **ROC-AUC (OvR):** `0,8851`
- **Kelas `Dropout` (`n = 284`):** `Precision = 0,8245`, `Recall = 0,7113`, `F1-Score = 0,7637`
- **Kelas `Enrolled` (`n = 159`):** `Precision = 0,4455`, `Recall = 0,5912`, `F1-Score = 0,5081`
- **Kelas `Graduate` (`n = 442`):** `Precision = 0,8531`, `Recall = 0,8281`, `F1-Score = 0,8404`

**Batasan Model:** Pada data latih, akurasi mencapai `0,9234` vs `0,7480` pada data uji (terdapat indikasi *overfitting* moderat khas model berbasis pohon pada fitur *one-hot* berdimensi tinggi), serta kelas `Enrolled` memiliki pola yang beririsan antara mahasiswa yang akan lulus dan yang berisiko *dropout*.

## Conclusion

1. **Tingkat Dropout Tinggi:** Dari **4.424 mahasiswa**, sebanyak **1.421 (32,12%)** mengalami `Dropout`, **2.209 (49,93%)** `Graduate`, dan **794 (17,95%)** masih `Enrolled`.
2. **Faktor Utama Berasosiasi dengan Dropout:** Status pembayaran SPP menunggak (`Tuition_fees_up_to_date = 0`), kepemilikan utang (`Debtor = 1`), ketiadaan beasiswa (`Scholarship_holder = 0`), usia masuk yang lebih tua, serta rendahnya jumlah mata kuliah yang lulus pada semester 1 dan 2 berasosiasi signifikan dengan status `Dropout` (uji *Chi-Square*, `p < 0,05`).
3. **Deteksi Dini & Pemantauan:** Model `RandomForestClassifier` mampu mendeteksi kelas `Dropout` dengan `Precision = 82,45%` dan `Recall = 71,13%` (`ROC-AUC OvR = 0,8851`), yang langsung terintegrasi ke dashboard dan fitur prediksi di `app.py`.

### Rekomendasi Action Items

- **Peringatan Dini Tunggakan SPP:** Hubungkan sistem administrasi keuangan dengan tim bimbingan akademik agar mahasiswa yang menunggak SPP langsung mendapat konseling dan opsi cicilan/beasiswa darurat.
- **Evaluasi Akademik Akhir Semester 1:** Prioritaskan program *tutoring* atau pendampingan dosen wali bagi mahasiswa yang kelulusan mata kuliahnya di semester 1 rendah.
- **Skoring Berkala via Streamlit (`app.py`):** Jalankan prediksi batch setiap awal semester pada mahasiswa berstatus `Enrolled` untuk memetakan daftar prioritas penerima bimbingan khusus.
