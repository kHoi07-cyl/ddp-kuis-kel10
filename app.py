import streamlit as st
from logika import muat_dan_acak_soal, evaluasi_hasil

# Konfigurasi halaman
st.set_page_config(page_title="Kuis Interaktif", page_icon="📝", layout="centered")

# Inisialisasi state sesi (session_state)
if "quiz_data" not in st.session_state:
    st.session_state.quiz_data = muat_dan_acak_soal()
if "current_q" not in st.session_state:
    st.session_state.current_q = 0
if "user_answers" not in st.session_state:
    st.session_state.user_answers = {}
if "soal_sudah_muncul" not in st.session_state:
    st.session_state.soal_sudah_muncul = set()  # Menggunakan tipe data set
if "quiz_finished" not in st.session_state:
    st.session_state.quiz_finished = False


def restart_quiz():
    st.session_state.quiz_data = muat_dan_acak_soal()
    st.session_state.current_q = 0
    st.session_state.user_answers = {}
    st.session_state.soal_sudah_muncul = set()
    st.session_state.quiz_finished = False


st.title("📝 Aplikasi Kuis Interaktif")
st.write("Uji pengetahuan Anda dengan menjawab pertanyaan di bawah ini!")
st.divider()

# Tampilan jika kuis belum selesai
if not st.session_state.quiz_finished:
    quiz_data = st.session_state.quiz_data
    q_index = st.session_state.current_q
    total_q = len(quiz_data)
    current_item = quiz_data[q_index]

    # Catat ID soal yang sudah muncul ke dalam set
    st.session_state.soal_sudah_muncul.add(current_item.id_soal)

    # Indikator progres
    st.progress((q_index + 1) / total_q, text=f"Pertanyaan {q_index + 1} dari {total_q} (Poin: {current_item.poin})")

    # Menampilkan pertanyaan
    st.subheader(f"{q_index + 1}. {current_item.question}")

    # Pilihan jawaban
    default_index = None
    if q_index in st.session_state.user_answers:
        saved_ans = st.session_state.user_answers[q_index]
        if saved_ans in current_item.options:
            default_index = current_item.options.index(saved_ans)

    selected_option = st.radio(
        "Pilih jawaban Anda:",
        current_item.options,
        index=default_index,
        key=f"q_{q_index}"
    )

    st.write("")
    col1, col2 = st.columns([1, 1])

    # Tombol Sebelumnya
    with col1:
        if q_index > 0:
            if st.button("Sebelumnya", icon=":material/arrow_back:"):
                if selected_option:
                    st.session_state.user_answers[q_index] = selected_option
                st.session_state.current_q -= 1
                st.rerun()

    # Tombol Selanjutnya / Selesai
    with col2:
        if q_index < total_q - 1:
            if st.button("Selanjutnya", icon=":material/arrow_forward:", use_container_width=True):
                if selected_option:
                    st.session_state.user_answers[q_index] = selected_option
                    st.session_state.current_q += 1
                    st.rerun()
                else:
                    st.warning("Silakan pilih salah satu jawaban terlebih dahulu.")
        else:
            if st.button("Selesai & Lihat Skor", icon=":material/check:", type="primary", use_container_width=True):
                if selected_option:
                    st.session_state.user_answers[q_index] = selected_option
                    st.session_state.quiz_finished = True
                    st.rerun()
                else:
                    st.warning("Silakan pilih salah satu jawaban terlebih dahulu.")

# Tampilan hasil akhir kuis
else:
    hasil = evaluasi_hasil(st.session_state.quiz_data, st.session_state.user_answers)

    st.balloons()
    st.success(f"🎉 Kuis Selesai! Predikat: **{hasil['predikat']}**")

    # Menampilkan metrik skor
    col1, col2, col3 = st.columns(3)
    col1.metric("Jawaban Benar", f"{hasil['jumlah_benar']} / {hasil['total_soal']}")
    col2.metric("Nilai Akhir", f"{hasil['persentase']}%")
    col3.metric("Total Poin", hasil["total_poin"])

    # Rekap khusus jawaban salah (dalam bentuk tabel)
    if hasil["rekap_salah"]:
        st.subheader("Rekap Jawaban Salah")
        st.table(hasil["rekap_salah"])
    else:
        st.info("Luar biasa! Semua jawaban Anda benar.")

    # Rincian seluruh jawaban beserta pembahasan
    st.subheader("Rincian & Pembahasan Lengkap:")
    for idx, item in enumerate(st.session_state.quiz_data):
        user_ans = st.session_state.user_answers.get(idx)
        if item.cek_jawaban(user_ans):
            st.markdown(
                f"**{idx + 1}. {item.question}** :green[**✔**]\n"
                f"- Jawaban Anda: {user_ans} (Benar)\n"
                f"- *Pembahasan:* {item.pembahasan}"
            )
        else:
            st.markdown(
                f"**{idx + 1}. {item.question}** ❌\n"
                f"- Jawaban Anda: {user_ans} | Jawaban Benar: {item.answer}\n"
                f"- *Pembahasan:* {item.pembahasan}"
            )

    st.divider()
    if st.button("Ulangi Kuis", icon=":material/refresh:", type="primary"):
        restart_quiz()
        st.rerun()