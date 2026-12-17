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

**Setup Virtual Environment (`venv`) & Menjalankan Aplikasi Lokal:**

```bash
# 1. Buat virtual environment
python -m venv .venv

# 2. Aktifkan virtual environment
# Windows (Command Prompt / CMD):
.venv\Scripts\activate.bat
# Windows (PowerShell):
.venv\Scripts\Activate.ps1
# Linux / macOS:
source .venv/bin/activate

# 3. Instal dependensi dengan versi terkunci
pip install -r requirements.txt

# 4. Jalankan aplikasi Streamlit (Dashboard & Prediksi)
streamlit run app.py
```

> **Catatan:** Setelah `streamlit run app.py` dijalankan, aplikasi akan terbuka di browser pada alamat lokal `http://localhost:8501`. Untuk menonaktifkan virtual environment setelah selesai, jalankan perintah `deactivate`.

**Deploy ke Streamlit Community Cloud:**
1. Unggah seluruh file proyek (`app.py`, `requirements.txt`, `data_cleaned.csv`, `model/dropout_model.joblib`) ke repositori GitHub: [rifqiafr/student-dropout-monitoring](https://github.com/rifqiafr/student-dropout-monitoring).
2. Buka [share.streamlit.io](https://share.streamlit.io/), pilih **New app**, arahkan ke repositori GitHub (`main` branch, **Main file path:** `app.py`), lalu klik **Deploy**.
3. **Link Prototype Live:** [https://student-dropout-monitoringgit.streamlit.app/](https://student-dropout-monitoringgit.streamlit.app/)

## Business Dashboard (Metabase)

**Penjelasan Business Dashboard:**
Business Dashboard ini dibangun untuk membantu manajemen dan tim akademik **Jaya Jaya Institut** memahami profil mahasiswa secara menyeluruh, memantau tren performa akademik, serta mengidentifikasi faktor finansial dan demografi yang paling berkontribusi terhadap angka *dropout*. Melalui 4 filter interaktif dan 12 kartu visualisasi, pihak kampus dapat langsung melihat gambaran makro (KPI) hingga daftar mikro mahasiswa aktif (`Enrolled`) yang membutuhkan intervensi bimbingan dan bantuan finansial segera.

**Letak Dashboard & Kredensial Metabase:**
- **Koleksi Metabase:** `39-submission-akhir` (`http://localhost:3000/collection/39-submission-akhir`)
- **URL Dashboard:** `http://localhost:3000/dashboard/68` (*Jaya Jaya Institut - Student Performance & Dropout Monitoring*)
- **Sumber Data:** Database `Student's Performance` — tabel `public.students_data_cleaned` (hasil ekspor `data_cleaned.csv`)
- **Kredensial Login Metabase:**
  - **Email:** `root@mail.com`
  - **Password:** `root123`

**Daftar Filter Interaktif & Question (Card) yang Dibuat:**
- **4 Filter Interaktif Dashboard:** `Status SPP` (`TuitionStatus`), `Kelompok Usia` (`AgeGroup`), `Beasiswa` (`ScholarshipStatus`), dan `Gender` (`GenderLabel`).
- **12 Question (Card):**

| Card ID | Nama Question | Tipe Visualisasi | Tujuan Pemantauan |
| :---: | :--- | :--- | :--- |
| `125` | Total Mahasiswa | Scalar (KPI) | Menampilkan total populasi mahasiswa (`4.424`). |
| `126` | Tingkat Dropout (%) | Scalar (KPI) | Memantau persentase mahasiswa berstatus `Dropout` (`32,12%`). |
| `127` | Tingkat Kelulusan (%) | Scalar (KPI) | Memantau persentase mahasiswa berstatus `Graduate` (`49,93%`). |
| `128` | Mahasiswa Aktif (Enrolled) | Scalar (KPI) | Menampilkan jumlah mahasiswa aktif saat ini (`794`). |
| `129` | Distribusi Status Mahasiswa | Bar Chart | Membandingkan jumlah mahasiswa `Graduate`, `Dropout`, dan `Enrolled`. |
| `130` | Dropout Rate (%) Berdasarkan Status Pembayaran SPP | Bar Chart | Mengukur lonjakan risiko *dropout* pada mahasiswa yang menunggak SPP. |
| `131` | Dropout Rate (%) Berdasarkan Status Beasiswa | Bar Chart | Mengevaluasi dampak beasiswa terhadap penurunan angka *dropout*. |
| `132` | Dropout Rate (%) Berdasarkan Kepemilikan Utang | Bar Chart | Membandingkan *dropout rate* mahasiswa berutang vs tidak berutang. |
| `133` | Dropout Rate (%) Berdasarkan Kelompok Usia & Gender | Grouped Bar | Memetakan risiko *dropout* lintas kelompok usia masuk dan gender. |
| `134` | Rata-rata Mata Kuliah Lulus (Sem. 1 & 2) per Status | Grouped Bar | Membandingkan jumlah SKS/MK lulus semester 1–2 antar status. |
| `156` | Rata-rata Nilai Akademik (Sem. 1 & 2) per Status | Grouped Bar | Membandingkan rata-rata nilai akademik semester 1–2 antar status. |
| `135` | Prioritas Intervensi: Mahasiswa Aktif (Enrolled) Berisiko Tinggi | Table | Daftar hingga 50 mahasiswa `Enrolled` yang menunggak SPP, berutang, atau MK lulus Sem. 1 `<= 2`. |

**Langkah-langkah Menjalankan & Mengekspor Metabase dengan Docker:**
1. **Menjalankan Metabase baru menggunakan Docker:**
   ```bash
   docker run -d -p 3000:3000 --name metabase metabase/metabase
   ```
2. **Mengekspor database instance Metabase** (setelah dashboard selesai dibuat pada container bernama `metabase`):
   ```bash
   docker cp metabase:/metabase-data/metabase.db.mv.db ./metabase.db.mv.db
   ```
3. **Menjalankan ulang Metabase dengan database hasil ekspor (`metabase.db.mv.db`):**
   ```bash
   # Pastikan berada di direktori yang berisi metabase.db.mv.db
   docker run -d -p 3000:3000 \
     -v "${PWD}/metabase.db.mv.db:/metabase-data/metabase.db.mv.db" \
     -e MB_DB_FILE=/metabase-data/metabase.db \
     --name metabase-submission \
     metabase/metabase
   ```
   Setelah container berjalan, buka `http://localhost:3000` dan login menggunakan `root@mail.com` / `root123`.

## Prototype Sistem Machine Learning (Streamlit)

- **Link Aplikasi Web (Streamlit Community Cloud):** [https://student-dropout-monitoringgit.streamlit.app/](https://student-dropout-monitoringgit.streamlit.app/)
- **Source Code (`app.py`):** [rifqiafr/student-dropout-monitoring](https://github.com/rifqiafr/student-dropout-monitoring)

**Fitur Web Streamlit & Kegunaannya bagi Jaya Jaya Institut:**

| Fitur / Tab | Deskripsi Fitur | Kegunaan Praktis |
| :--- | :--- | :--- |
| **📊 Dashboard Monitoring** | 4 filter interaktif (*Status SPP*, *Beasiswa*, *Kelompok Usia*, *Gender*), 4 metrik KPI (*Total Mahasiswa*, *Dropout Rate*, *Tingkat Kelulusan*, *Masih Aktif*), serta 4 grafik tren *dropout* & kelulusan MK semester 1–2. | Membantu pimpinan akademik dan tim kemahasiswaan memantau kondisi performa mahasiswa secara cepat tanpa perlu membuka SQL/Metabase, serta mengeksplorasi segmen mana yang paling rentan *dropout*. |
| **🔍 Prediksi Individu** | Formulir input profil akademik & finansial untuk 1 mahasiswa dengan hasil klasifikasi 3 kelas (`Dropout`, `Enrolled`, `Graduate`) dan grafik probabilitasnya. | Digunakan oleh **dosen wali / konselor akademik** saat sesi bimbingan untuk mendeteksi risiko *dropout* seorang mahasiswa secara *real-time* sekaligus mensimulasikan skenario perbaikan (mis. dampak pelunasan SPP atau peningkatan SKS lulus). |
| **📂 Prediksi Batch (CSV)** | Unggah file CSV massal (mendukung pemisah `,` maupun `;`), pratinjau 20 baris hasil prediksi (`Predicted_Status`, `Prob_Dropout`, `Prob_Enrolled`, `Prob_Graduate`), dan tombol unduh CSV. | Digunakan oleh **bagian administrasi akademik** setiap awal/akhir semester untuk melakukan *scoring* ratusan hingga ribuan mahasiswa aktif sekaligus dan menghasilkan daftar prioritas penerima bimbingan atau bantuan keuangan. |

**Panduan Lengkap Penggunaan Web Streamlit & `app.py`:**
Anda dapat mengakses aplikasi melalui link Streamlit Cloud di atas secara langsung tanpa instalasi, atau secara lokal melalui `streamlit run app.py` (`http://localhost:8501`). Aplikasi memiliki 3 tab utama:

1. **Tab `📊 Dashboard Monitoring`:**
   - Gunakan 4 filter di bagian atas (**Status SPP**, **Beasiswa**, **Kelompok Usia**, **Gender**) untuk menyaring data `data_cleaned.csv` secara *real-time*.
   - Bagian KPI di bawah filter otomatis memperbarui **Total Mahasiswa**, **Dropout Rate**, **Tingkat Kelulusan**, dan **Masih Aktif (Enrolled)** sesuai filter yang aktif.
   - Empat grafik di bawahnya menampilkan distribusi status mahasiswa, persentase *dropout* berdasarkan status SPP dan beasiswa, serta rata-rata mata kuliah lulus semester 1 dan 2.

2. **Tab `🔍 Prediksi Individu`:**
   - Isi formulir profil mahasiswa (Usia saat Mendaftar, Gender, Status Pernikahan, Waktu Kuliah, Nilai Masuk, Status SPP, Status Utang, Penerima Beasiswa, Kode Prodi, serta jumlah SKS/MK diambil, lulus, dan rata-rata nilai Semester 1 & 2).
   - Klik tombol **Prediksi Status Mahasiswa**.
   - Sistem akan menampilkan hasil klasifikasi:
     - **Dropout** (merah): mahasiswa berisiko tinggi dan perlu bimbingan akademik/finansial segera.
     - **Enrolled** (kuning): mahasiswa perlu pemantauan perkembangan akademik semester berjalan.
     - **Graduate** (hijau): performa akademik dan finansial berada pada jalur lulus.
   - Di bawah status prediksi, ditampilkan grafik batang probabilitas untuk ketiga kelas (`Dropout`, `Enrolled`, `Graduate`).

3. **Tab `📂 Prediksi Batch (CSV)`:**
   - Pilih pemisah kolom CSV yang sesuai dengan file Anda: koma (`,`) untuk `data_cleaned.csv` atau titik koma (`;`) untuk dataset mentah `data.csv`.
   - Unggah file `.csv` yang memuat 36 kolom fitur mahasiswa.
   - Aplikasi akan memprediksi seluruh baris sekaligus, menampilkan pratinjau 20 baris pertama lengkap dengan kolom `Predicted_Status`, `Prob_Dropout`, `Prob_Enrolled`, dan `Prob_Graduate`.
   - Klik **Unduh Hasil Prediksi (CSV)** untuk mengunduh file `hasil_prediksi_jaya_jaya_institut.csv`.

## Menjalankan Sistem Machine Learning

**Model terpilih:** **HistGradientBoostingClassifier** (`max_iter=200`, `learning_rate=0.05`, `class_weight="balanced"`) — dipilih berdasarkan skor **CV F1-Macro tertinggi (`0,7214`)** — dalam satu `Pipeline` utuh (`StandardScaler` untuk 27 fitur numerik/biner dan `OneHotEncoder(sparse_output=False)` untuk 9 fitur nominal berkode angka), disimpan di `model/dropout_model.joblib`.

**Perbandingan Kandidat Model (5-Fold Stratified Cross-Validation pada Data Latih):**

| Model | CV Accuracy | CV F1-Macro |
| --- | --- | --- |
| **HistGradientBoosting** | **0,7768** | **0,7214** |
| RandomForest | 0,7607 | 0,7165 |
| LogisticRegression | 0,7513 | 0,7093 |
| GradientBoosting | 0,7799 | 0,7082 |

**Hasil Evaluasi pada Data Uji (`885` mahasiswa, proporsi asli):**
- **Accuracy:** `0,7446` | **F1-Macro:** `0,6934` | **ROC-AUC (OvR):** `0,8777`
- **Kelas `Dropout` (`n = 284`):** `Precision = 0,7876`, `Recall = 0,7183`, `F1-Score = 0,7514`
- **Kelas `Enrolled` (`n = 159`):** `Precision = 0,4541`, `Recall = 0,5283`, `F1-Score = 0,4884`
- **Kelas `Graduate` (`n = 442`):** `Precision = 0,8413`, `Recall = 0,8394`, `F1-Score = 0,8403`

**Batasan Model:** Pada data latih, akurasi mencapai `0,9989` vs `0,7446` pada data uji (terdapat indikasi *overfitting* khas model *gradient boosting* pada fitur *one-hot* berdimensi tinggi), serta kelas `Enrolled` memiliki pola yang beririsan antara mahasiswa yang akan lulus dan yang berisiko *dropout*.

## Conclusion

1. **Tingkat Dropout Tinggi:** Dari **4.424 mahasiswa**, sebanyak **1.421 (32,12%)** mengalami `Dropout`, **2.209 (49,93%)** `Graduate`, dan **794 (17,95%)** masih `Enrolled`.
2. **Faktor Utama Berasosiasi dengan Dropout:** Status pembayaran SPP menunggak (`Tuition_fees_up_to_date = 0`), kepemilikan utang (`Debtor = 1`), ketiadaan beasiswa (`Scholarship_holder = 0`), usia masuk yang lebih tua, serta rendahnya jumlah mata kuliah yang lulus pada semester 1 dan 2 berasosiasi signifikan dengan status `Dropout` (uji *Chi-Square*, `p < 0,05`).
3. **Deteksi Dini & Pemantauan:** Model `HistGradientBoostingClassifier` mampu mendeteksi kelas `Dropout` dengan `Precision = 78,76%` dan `Recall = 71,83%` (`ROC-AUC OvR = 0,8777`), yang langsung terintegrasi ke dashboard dan fitur prediksi di `app.py`.

### Rekomendasi Action Items

- **Peringatan Dini Tunggakan SPP:** Hubungkan sistem administrasi keuangan dengan tim bimbingan akademik agar mahasiswa yang menunggak SPP langsung mendapat konseling dan opsi cicilan/beasiswa darurat.
- **Evaluasi Akademik Akhir Semester 1:** Prioritaskan program *tutoring* atau pendampingan dosen wali bagi mahasiswa yang kelulusan mata kuliahnya di semester 1 rendah.
- **Skoring Berkala via Streamlit (`app.py`):** Jalankan prediksi batch setiap awal semester pada mahasiswa berstatus `Enrolled` untuk memetakan daftar prioritas penerima bimbingan khusus.
