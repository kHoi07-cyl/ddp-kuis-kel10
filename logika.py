class KuisManager:
    def __init__(self):
        self.quiz_data = [
            {
                "question": "Apa ibu kota negara Indonesia saat ini?",
                "options": ["Bandung", "Jakarta", "Surabaya", "Medan"],
                "answer": "Jakarta"
            },
            {
                "question": "Siapa presiden indonesia saat ini?",
                "options": ["Prabowo", "Gufron", "Gibran", "Jokowi"],
                "answer": "Prabowo"
            },
            {
                "question": "pulau Indonesia manakah yang disebut paru-paru dunia?",
                "options": ["Jawa", "Sumatra", "Sulawesi", "Kalimantan"],
                "answer": "Kalimantan"
            },
            {
                "question": "Bahasa pemrograman manakah yang sering digunakan untuk ilmu data (Data Science)?",
                "options": ["HTML", "CSS", "Python", "PHP"],
                "answer": "Python"
            },
            {
                "question": "Tipe data manakah di python yang bersifat immutable(tidak dapat diubah setelah dibuat)?",
                "options": ["List", "Tuple", "Dictionary", "Set"],
                "answer": "Tuple"
            },
            {
                "question": "Kata kunci apa yang digunakan di dalam perulangan python untuk melompati iterasi dan lanjut ke iterasi berikutnya?",
                "options": ["break", "pass", "skip", "continue"],
                "answer": "continue"
            },
            {
                "question": "Berapakah hasil dari 7 x 8?",
                "options": ["54", "56", "62", "64"],
                "answer": "56"
            },
            {
                "question": "Planet manakah yang paling dekat dengan Matahari?",
                "options": ["Venus", "Mars", "Merkurius", "Bumi"],
                "answer": "Merkurius"
            },
            {
                "question": "Planet manakah yang paling besar di tata surya?",
                "options": ["Bumi", "Saturnus", "Jupiter", "Neptunus"],
                "answer": "Jupiter"
            },
            {
                "question": "Planet manakah yang paling jauh di tata surya?",
                "options": ["Merkurius", "Venus", "Jupiter", "Neptunus"],
                "answer": "Neptunus"
            },
        ]

    def get_total_questions(self):
        return len(self.quiz_data)

    def get_question(self, index):
        if 0 <= index < len(self.quiz_data):
            return self.quiz_data[index]
        return None

    def calculate_score(self, user_answers, idx=0):
        if idx >= len(self.quiz_data):
            return 0
        skor_sekarang = 1 if user_answers.get(idx) == self.quiz_data[idx]["answer"] else 0
        return skor_sekarang + self.calculate_score(user_answers, idx + 1)

    def calculate_percentage(self, score):
        total = self.get_total_questions()
        if total == 0:
            return 0
        return int((score / total) * 100)