import random

# ==========================================
# OOP: Class Induk dan Class Turunan (Inheritance)
# ==========================================
class Soal:
    def __init__(self, id_soal, question, options, answer, pembahasan):
        self.id_soal = id_soal
        self.question = question
        self.options = options
        self.answer = answer
        self.pembahasan = pembahasan

    def cek_jawaban(self, jawaban_user):
        return jawaban_user == self.answer


# Nilai Tambah: Inheritance (mewarisi class Soal, menambah atribut poin)
class SoalBerbobot(Soal):
    def __init__(self, id_soal, question, options, answer, pembahasan, poin=10):
        super().__init__(id_soal, question, options, answer, pembahasan)
        self.poin = poin


# ==========================================
# Bank Soal (List of Dictionary) - sudah dirapikan dari typo
# ==========================================
RAW_QUIZ_DATA = [
    {
        "id": 1,
        "question": "Apa ibu kota negara Indonesia saat ini?",
        "options": ["Bandung", "Jakarta", "Surabaya", "Medan"],
        "answer": "Jakarta",
        "pembahasan": "Saat ini Jakarta masih berstatus sebagai ibu kota negara Indonesia secara administratif.",
        "poin": 10
    },
    {
        "id": 2,
        "question": "Siapa presiden Indonesia saat ini?",
        "options": ["Prabowo", "Gufron", "Gibran", "Jokowi"],
        "answer": "Prabowo",
        "pembahasan": "Prabowo Subianto dilantik sebagai Presiden RI ke-8 periode 2024–2029.",
        "poin": 10
    },
    {
        "id": 3,
        "question": "Pulau Indonesia manakah yang disebut paru-paru dunia?",
        "options": ["Jawa", "Sumatra", "Sulawesi", "Kalimantan"],
        "answer": "Kalimantan",
        "pembahasan": "Kalimantan memiliki hutan hujan tropis yang sangat luas sehingga dijuluki paru-paru dunia.",
        "poin": 10
    },
    {
        "id": 4,
        "question": "Bahasa pemrograman manakah yang sering digunakan untuk ilmu data (Data Science)?",
        "options": ["HTML", "CSS", "Python", "PHP"],
        "answer": "Python",
        "pembahasan": "Python memiliki banyak pustaka populer untuk Data Science seperti Pandas, NumPy, dan Scikit-learn.",
        "poin": 10
    },
    {
        "id": 5,
        "question": "Tipe data manakah di Python yang bersifat immutable (tidak dapat diubah setelah dibuat)?",
        "options": ["List", "Tuple", "Dictionary", "Set"],
        "answer": "Tuple",
        "pembahasan": "Tuple bersifat immutable, artinya elemen di dalamnya tidak bisa ditambah, diubah, atau dihapus.",
        "poin": 10
    },
    {
        "id": 6,
        "question": "Kata kunci apa yang digunakan di dalam perulangan Python untuk melompati iterasi dan lanjut ke iterasi berikutnya?",
        "options": ["break", "pass", "skip", "continue"],
        "answer": "continue",
        "pembahasan": "Keyword 'continue' menghentikan iterasi saat ini dan langsung melompat ke iterasi berikutnya.",
        "poin": 10
    },
    {
        "id": 7,
        "question": "Berapakah hasil dari 7 x 8?",
        "options": ["54", "56", "62", "64"],
        "answer": "56",
        "pembahasan": "Hasil perkalian 7 × 8 adalah 56.",
        "poin": 10
    },
    {
        "id": 8,
        "question": "Planet manakah yang paling dekat dengan Matahari?",
        "options": ["Venus", "Mars", "Merkurius", "Bumi"],
        "answer": "Merkurius",
        "pembahasan": "Merkurius adalah planet pertama sekaligus yang terdekat dengan Matahari.",
        "poin": 10
    },
    {
        "id": 9,
        "question": "Planet manakah yang paling besar di tata surya?",
        "options": ["Bumi", "Saturnus", "Jupiter", "Neptunus"],
        "answer": "Jupiter",
        "pembahasan": "Jupiter adalah planet terbesar di tata surya kita.",
        "poin": 10
    },
    {
        "id": 10,
        "question": "Planet manakah yang paling jauh di tata surya?",
        "options": ["Merkurius", "Venus", "Jupiter", "Neptunus"],
        "answer": "Neptunus",
        "pembahasan": "Neptunus adalah planet kedelapan dan terjauh dari Matahari dalam tata surya.",
        "poin": 10
    },
]


# ==========================================
# Fungsi-fungsi Logika (Berparameter & Return)
# ==========================================
def muat_dan_acak_soal():
    """Mengubah list of dict menjadi list of objek SoalBerbobot dan mengacak urutannya."""
    daftar_soal = []
    for item in RAW_QUIZ_DATA:
        obj = SoalBerbobot(
            id_soal=item["id"],
            question=item["question"],
            options=item["options"],
            answer=item["answer"],
            pembahasan=item["pembahasan"],
            poin=item["poin"]
        )
        daftar_soal.append(obj)
    random.shuffle(daftar_soal)
    return daftar_soal


def hitung_total_poin_rekursif(daftar_soal, user_answers, indeks=0):
    """Nilai Tambah: Fungsi rekursif untuk menghitung total poin dari jawaban benar."""
    if indeks >= len(daftar_soal):
        return 0
    soal = daftar_soal[indeks]
    poin_saat_ini = soal.poin if soal.cek_jawaban(user_answers.get(indeks)) else 0
    return poin_saat_ini + hitung_total_poin_rekursif(daftar_soal, user_answers, indeks + 1)


def evaluasi_hasil(daftar_soal, user_answers):
    """Menghitung jumlah benar, persentase, predikat, dan rekap jawaban salah."""
    jumlah_benar = 0
    rekap_salah = []

    for idx, soal in enumerate(daftar_soal):
        jawaban_user = user_answers.get(idx)
        if soal.cek_jawaban(jawaban_user):
            jumlah_benar += 1
        else:
            rekap_salah.append({
                "No": idx + 1,
                "Pertanyaan": soal.question,
                "Jawaban Anda": jawaban_user,
                "Jawaban Benar": soal.answer,
                "Pembahasan": soal.pembahasan
            })

    total_soal = len(daftar_soal)
    persentase = int((jumlah_benar / total_soal) * 100) if total_soal > 0 else 0
    total_poin = hitung_total_poin_rekursif(daftar_soal, user_answers)

    if persentase >= 80:
        predikat = "Sangat Baik"
    elif persentase >= 60:
        predikat = "Cukup Baik (Lulus)"
    else:
        predikat = "Perlu Belajar Lagi"

    return {
        "jumlah_benar": jumlah_benar,
        "total_soal": total_soal,
        "persentase": persentase,
        "total_poin": total_poin,
        "predikat": predikat,
        "rekap_salah": rekap_salah
    }