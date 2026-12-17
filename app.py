import os
import joblib
import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Jaya Jaya Institut - Student Dropout Monitoring & Prediction",
    page_icon="🎓",
    layout="wide",
)

MODEL_PATH = os.path.join("model", "dropout_model.joblib")
DATA_PATH = "data_cleaned.csv"

FEATURE_COLS = [
    "Marital_status", "Application_mode", "Application_order", "Course",
    "Daytime_evening_attendance", "Previous_qualification", "Previous_qualification_grade",
    "Nacionality", "Mothers_qualification", "Fathers_qualification",
    "Mothers_occupation", "Fathers_occupation", "Admission_grade",
    "Displaced", "Educational_special_needs", "Debtor",
    "Tuition_fees_up_to_date", "Gender", "Scholarship_holder",
    "Age_at_enrollment", "International",
    "Curricular_units_1st_sem_credited", "Curricular_units_1st_sem_enrolled",
    "Curricular_units_1st_sem_evaluations", "Curricular_units_1st_sem_approved",
    "Curricular_units_1st_sem_grade", "Curricular_units_1st_sem_without_evaluations",
    "Curricular_units_2nd_sem_credited", "Curricular_units_2nd_sem_enrolled",
    "Curricular_units_2nd_sem_evaluations", "Curricular_units_2nd_sem_approved",
    "Curricular_units_2nd_sem_grade", "Curricular_units_2nd_sem_without_evaluations",
    "Unemployment_rate", "Inflation_rate", "GDP",
]


@st.cache_resource
def load_model():
    if not os.path.exists(MODEL_PATH):
        st.error(f"Model tidak ditemukan di `{MODEL_PATH}`. Jalankan `notebook.ipynb` terlebih dahulu.")
        st.stop()
    return joblib.load(MODEL_PATH)


@st.cache_data
def load_data():
    if os.path.exists(DATA_PATH):
        return pd.read_csv(DATA_PATH)
    return None


model = load_model()
df_dash = load_data()

st.title("🎓 Jaya Jaya Institut — Dashboard & Deteksi Dini Dropout")
st.caption("Pemantauan performa akademik & finansial mahasiswa serta prediksi 3 kelas (`Dropout`, `Enrolled`, `Graduate`).")

tab_dash, tab_single, tab_batch = st.tabs([
    "📊 Dashboard Monitoring",
    "🔍 Prediksi Individu",
    "📂 Prediksi Batch (CSV)",
])

with tab_dash:
    if df_dash is None:
        st.warning("File `data_cleaned.csv` belum ditemukan.")
    else:
        st.subheader("Filter Data Mahasiswa")
        f1, f2, f3, f4 = st.columns(4)
        with f1:
            sel_tuition = st.multiselect("Status SPP", df_dash["TuitionStatus"].unique(), default=list(df_dash["TuitionStatus"].unique()))
        with f2:
            sel_schol = st.multiselect("Beasiswa", df_dash["ScholarshipStatus"].unique(), default=list(df_dash["ScholarshipStatus"].unique()))
        with f3:
            sel_age = st.multiselect("Kelompok Usia", ["<=20", "21-25", "26-35", ">35"], default=["<=20", "21-25", "26-35", ">35"])
        with f4:
            sel_gender = st.multiselect("Gender", df_dash["GenderLabel"].unique(), default=list(df_dash["GenderLabel"].unique()))

        fdf = df_dash[
            df_dash["TuitionStatus"].isin(sel_tuition)
            & df_dash["ScholarshipStatus"].isin(sel_schol)
            & df_dash["AgeGroup"].isin(sel_age)
            & df_dash["GenderLabel"].isin(sel_gender)
        ].copy()

        total_n = len(fdf)
        dropout_n = int((fdf["Status"] == "Dropout").sum())
        grad_n = int((fdf["Status"] == "Graduate").sum())
        enr_n = int((fdf["Status"] == "Enrolled").sum())

        k1, k2, k3, k4 = st.columns(4)
        k1.metric("Total Mahasiswa", f"{total_n:,}")
        k2.metric("Dropout Rate", f"{(dropout_n / total_n * 100):.2f}%" if total_n else "0%", f"{dropout_n:,} siswa")
        k3.metric("Tingkat Kelulusan", f"{(grad_n / total_n * 100):.2f}%" if total_n else "0%", f"{grad_n:,} siswa")
        k4.metric("Masih Aktif (Enrolled)", f"{(enr_n / total_n * 100):.2f}%" if total_n else "0%", f"{enr_n:,} siswa")

        st.divider()
        c1, c2 = st.columns(2)
        with c1:
            st.markdown("**Distribusi Status Mahasiswa**")
            st.bar_chart(fdf["Status"].value_counts())
        with c2:
            st.markdown("**Dropout Rate (%) berdasarkan Status Pembayaran SPP**")
            fdf["IsDropout"] = (fdf["Status"] == "Dropout").astype(int)
            spp_rate = (fdf.groupby("TuitionStatus")["IsDropout"].mean() * 100).round(2)
            st.bar_chart(spp_rate)

        c3, c4 = st.columns(2)
        with c3:
            st.markdown("**Dropout Rate (%) berdasarkan Beasiswa**")
            sch_rate = (fdf.groupby("ScholarshipStatus")["IsDropout"].mean() * 100).round(2)
            st.bar_chart(sch_rate)
        with c4:
            st.markdown("**Rata-rata Mata Kuliah Lulus (Sem. 1 & Sem. 2) per Status**")
            sem_avg = fdf.groupby("Status")[["Curricular_units_1st_sem_approved", "Curricular_units_2nd_sem_approved"]].mean().round(2)
            st.bar_chart(sem_avg)

with tab_single:
    st.subheader("Simulasi Prediksi Risiko Mahasiswa")
    with st.form("single_pred_form"):
        col_a, col_b, col_c = st.columns(3)
        with col_a:
            age = st.number_input("Usia saat Mendaftar", min_value=17, max_value=70, value=20)
            gender = st.selectbox("Gender", options=[(1, "Laki-laki"), (0, "Perempuan")], format_func=lambda x: x[1])[0]
            marital = st.selectbox("Status Pernikahan (Kode)", [1, 2, 3, 4, 5, 6], index=0)
            attendance = st.selectbox("Waktu Kuliah", options=[(1, "Reguler (Siang)"), (0, "Kelas Malam")], format_func=lambda x: x[1])[0]
            admission_grade = st.number_input("Nilai Masuk (Admission Grade)", min_value=0.0, max_value=200.0, value=125.0)
        with col_b:
            tuition_ok = st.selectbox("Pembayaran SPP Lancar?", options=[(1, "Ya (Lancar)"), (0, "Tidak (Menunggak)")], format_func=lambda x: x[1])[0]
            debtor = st.selectbox("Memiliki Utang?", options=[(0, "Tidak"), (1, "Ya")], format_func=lambda x: x[1])[0]
            scholarship = st.selectbox("Penerima Beasiswa?", options=[(0, "Tidak"), (1, "Ya")], format_func=lambda x: x[1])[0]
            sem1_enrolled = st.number_input("SKS/MK Diambil Sem. 1", min_value=0, max_value=30, value=6)
            sem1_approved = st.number_input("SKS/MK Lulus Sem. 1", min_value=0, max_value=30, value=5)
        with col_c:
            sem1_grade = st.number_input("Rata-rata Nilai Sem. 1 (0-20)", min_value=0.0, max_value=20.0, value=12.5)
            sem2_enrolled = st.number_input("SKS/MK Diambil Sem. 2", min_value=0, max_value=30, value=6)
            sem2_approved = st.number_input("SKS/MK Lulus Sem. 2", min_value=0, max_value=30, value=5)
            sem2_grade = st.number_input("Rata-rata Nilai Sem. 2 (0-20)", min_value=0.0, max_value=20.0, value=12.5)
            course = st.number_input("Kode Program Studi (Course)", min_value=1, max_value=9999, value=9254)

        submitted = st.form_submit_button("Prediksi Status Mahasiswa", type="primary")

    if submitted:
        row = {
            "Marital_status": marital,
            "Application_mode": 1,
            "Application_order": 1,
            "Course": course,
            "Daytime_evening_attendance": attendance,
            "Previous_qualification": 1,
            "Previous_qualification_grade": 130.0,
            "Nacionality": 1,
            "Mothers_qualification": 1,
            "Fathers_qualification": 1,
            "Mothers_occupation": 5,
            "Fathers_occupation": 5,
            "Admission_grade": admission_grade,
            "Displaced": 1,
            "Educational_special_needs": 0,
            "Debtor": debtor,
            "Tuition_fees_up_to_date": tuition_ok,
            "Gender": gender,
            "Scholarship_holder": scholarship,
            "Age_at_enrollment": age,
            "International": 0,
            "Curricular_units_1st_sem_credited": 0,
            "Curricular_units_1st_sem_enrolled": sem1_enrolled,
            "Curricular_units_1st_sem_evaluations": sem1_enrolled,
            "Curricular_units_1st_sem_approved": sem1_approved,
            "Curricular_units_1st_sem_grade": sem1_grade,
            "Curricular_units_1st_sem_without_evaluations": 0,
            "Curricular_units_2nd_sem_credited": 0,
            "Curricular_units_2nd_sem_enrolled": sem2_enrolled,
            "Curricular_units_2nd_sem_evaluations": sem2_enrolled,
            "Curricular_units_2nd_sem_approved": sem2_approved,
            "Curricular_units_2nd_sem_grade": sem2_grade,
            "Curricular_units_2nd_sem_without_evaluations": 0,
            "Unemployment_rate": 10.8,
            "Inflation_rate": 1.4,
            "GDP": 1.74,
        }
        X_in = pd.DataFrame([row])[FEATURE_COLS]
        pred_label = model.predict(X_in)[0]
        probs = model.predict_proba(X_in)[0]
        prob_df = pd.DataFrame({"Status": model.classes_, "Probabilitas": np.round(probs, 4)})

        if pred_label == "Dropout":
            st.error(f"Prediksi: **{pred_label}** — Mahasiswa ini memerlukan bimbingan akademik/finansial segera.")
        elif pred_label == "Enrolled":
            st.warning(f"Prediksi: **{pred_label}** — Pantau perkembangan akademik semester berjalan.")
        else:
            st.success(f"Prediksi: **{pred_label}** — Performa akademik dan finansial berada pada jalur lulus.")

        st.bar_chart(prob_df.set_index("Status"))

with tab_batch:
    st.subheader("Prediksi Massal dari File CSV")
    sep_choice = st.radio("Pemisah kolom CSV:", options=[",", ";"], horizontal=True)
    uploaded = st.file_uploader("Unggah file CSV mahasiswa (misalnya `data_cleaned.csv` atau `data.csv`)", type=["csv"])
    if uploaded is not None:
        df_up = pd.read_csv(uploaded, sep=sep_choice)
        cols = list(getattr(model, "feature_names_in_", FEATURE_COLS))
        missing = [c for c in cols if c not in df_up.columns]
        if missing:
            st.error(f"Kolom berikut tidak ditemukan (cek juga pemisah `,` vs `;`): {missing[:5]}...")
        else:
            preds = model.predict(df_up[cols])
            probs = model.predict_proba(df_up[cols])
            out = df_up.copy()
            out["Predicted_Status"] = preds
            for idx, cls_name in enumerate(model.classes_):
                out[f"Prob_{cls_name}"] = np.round(probs[:, idx], 4)
            st.success(f"Berhasil memprediksi {len(out):,} baris data.")
            st.dataframe(out.head(20), use_container_width=True)
            st.download_button(
                "Unduh Hasil Prediksi (CSV)",
                data=out.to_csv(index=False).encode("utf-8"),
                file_name="hasil_prediksi_jaya_jaya_institut.csv",
                mime="text/csv",
            )
