from logika import KuisManager
from tampilan_soal import tampilkan_header, tampilkan_soal
from validasi_input import minta_jawaban
from skor_dan_pembahasan import tampilkan_hasil

def jalankan_kuis():
    kuis = KuisManager()
    total_q = kuis.get_total_questions()
    user_answers = {}

    tampilkan_header(total_q)

    for idx in range(total_q):
        item = kuis.get_question(idx)
        tampilkan_soal(idx + 1, total_q, item)
        user_answers[idx] = minta_jawaban(item["options"])
        print("-" * 50)

    tampilkan_hasil(kuis, user_answers)

if __name__ == "__main__":
    jalankan_kuis()