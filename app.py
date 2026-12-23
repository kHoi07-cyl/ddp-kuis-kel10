import streamlit as st
from pengendali_alur import inisialisasi_sesi, restart_quiz
from tampilan_soal import tampilkan_header, tampilkan_soal
from validasi_input import validasi_pilihan
from skor_dan_pembahasan import tampilkan_hasil

# 1. Konfigurasi halaman & siapkan sesi dari pengendali_alur.py
st.set_page_config(page_title="Quizpy", page_icon="📝", layout="centered")
inisialisasi_sesi()

kuis = st.session_state.kuis
total_q = kuis.get_total_questions()

# 2. Panggil judul dari tampilan_soal.py
tampilkan_header()

# 3. Alur pengerjaan kuis
if not st.session_state.quiz_finished:
    q_index = st.session_state.current_q
    current_item = kuis.get_question(q_index)

    # Panggil tampilan soal dari tampilan_soal.py
    tampilkan_soal(q_index + 1, total_q, current_item)

    # Cek jawaban tersimpan untuk radio button
    default_index = None
    if q_index in st.session_state.user_answers:
        saved_ans = st.session_state.user_answers[q_index]
        default_index = current_item["options"].index(saved_ans)

    selected_option = st.radio(
        "Pilih jawaban Anda:",
        current_item["options"],
        index=default_index,
        key=f"q_{q_index}"
    )

    st.write("")
    col1, col2 = st.columns([1, 1])

    with col1:
        if q_index > 0:
            if st.button("Sebelumnya", icon=":material/arrow_back:"):
                st.session_state.current_q -= 1
                st.rerun()

    with col2:
        # Panggil pengecekan dari validasi_input.py
        is_valid, hasil_validasi = validasi_pilihan(selected_option)

        if q_index < total_q - 1:
            if st.button("Selanjutnya", icon=":material/arrow_forward:", use_container_width=True):
                if is_valid:
                    st.session_state.user_answers[q_index] = hasil_validasi
                    st.session_state.current_q += 1
                    st.rerun()
                else:
                    st.warning(hasil_validasi)
        else:
            if st.button("Selesai & Lihat Skor :green[**\u2714**]", type="primary", use_container_width=True):
                if is_valid:
                    st.session_state.user_answers[q_index] = hasil_validasi
                    st.session_state.quiz_finished = True
                    st.rerun()
                else:
                    st.warning(hasil_validasi)

# 4. Panggil hasil akhir dari skor_dan_pembahasan.py
else:
    tampilkan_hasil(kuis, st.session_state.user_answers)
    st.divider()
    if st.button("Ulangi Kuis", icon=":material/refresh:", type="primary"):
        restart_quiz()
        st.rerun()
