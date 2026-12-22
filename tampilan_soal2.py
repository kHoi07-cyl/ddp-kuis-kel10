def tampilkan_header(total_q):
    print("=" * 50)
    print(f"📝 APLIKASI KUIS KONSOL ({total_q} SOAL)")
    print("=" * 50)

def tampilkan_soal(nomor, total_q, item):
    print(f"\nSoal {nomor}/{total_q}: {item['question']}")
    for i, opt in enumerate(item["options"]):
        print(f"  {i + 1}. {opt}")
