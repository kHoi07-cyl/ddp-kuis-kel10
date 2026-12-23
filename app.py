import streamlit as st
from logika import KuisManager

# Konfigurasi halaman
st.set_page_config(page_title="Quizpy", page_icon="📝", layout="centered")

# Inisialisasi objek logika & state sesi
if "kuis" not in st.session_state:
    st.session_state.kuis = KuisManager()
if "current_q" not in st.session_state:
    st.session_state.current_q = 0
if "score" not in st.session_state:
    st.session_state.score = 0
if "user_answers" not in st.session_state:
    st.session_state.user_answers = {}
if "quiz_finished" not in st.session_state:
    st.session_state.quiz_finished = False

kuis = st.session_state.kuis
total_q = kuis.get_total_questions()

def restart_quiz():
    st.session_state.current_q = 0
    st.session_state.score = 0
    st.session_state.user_answers = {}
    st.session_state.quiz_finished = False

st.title("📝 Quizpy")
st.write("Uji pengetahuan Anda dengan menjawab pertanyaan di bawah ini!")
st.divider()

# Tampilan jika kuis belum selesai
if not st.session_state.quiz_finished:
    q_index = st.session_state.current_q
    current_item = kuis.get_question(q_index)

    # Indikator progres
    st.progress((q_index + 1) / total_q, text=f"Pertanyaan {q_index + 1} dari {total_q}")
    
    # Menampilkan pertanyaan
    st.subheader(f"{q_index + 1}. {current_item['question']}")

    # Pilihan jawaban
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

    # Tombol Sebelumnya
    with col1:
        if q_index > 0:
            if st.button("Sebelumnya", icon=":material/arrow_back:"):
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
            if st.button("Selesai & Lihat Skor :green[**\u2714**]", type="primary", use_container_width=True):
                if selected_option:
                    st.session_state.user_answers[q_index] = selected_option
                    st.session_state.score = kuis.calculate_score(st.session_state.user_answers)
                    st.session_state.quiz_finished = True
                    st.rerun()
                else:
                    st.warning("Silakan pilih salah satu jawaban terlebih dahulu.")

# Tampilan hasil akhir kuis
else:
    final_score = st.session_state.score
    percentage = kuis.calculate_percentage(final_score)

    st.balloons()
    st.success(f"🎉 Kuis Selesai! Skor Anda: **{final_score} / {total_q}** ({percentage}%)")

    st.subheader("Rincian Jawaban:")
    for idx in range(total_q):
        item = kuis.get_question(idx)
        user_ans = st.session_state.user_answers.get(idx)
        correct_ans = item["answer"]
        
        if user_ans == correct_ans:
            st.markdown(f"**{idx + 1}. {item['question']}** :green[**\u2714**]\n- Jawaban Anda: {user_ans} (Benar)")
        else:
            st.markdown(f"**{idx + 1}. {item['question']}** \u274c\n- Jawaban Anda: {user_ans} | Jawaban Benar: {correct_ans}")

    st.divider()
    if st.button("Ulangi Kuis", icon=":material/refresh:", type="primary"):
        restart_quiz()
        st.rerun()
