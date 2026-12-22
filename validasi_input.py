def minta_jawaban(options):
    jumlah_opsi = len(options)
    while True:
        pilihan = input(f"Pilih jawaban (1-{jumlah_opsi}): ").strip()

        if not pilihan:
            print("❗ Error: Kolom tidak boleh kosong!")
        elif pilihan.startswith("-") and pilihan[1:].isdigit():
            print("❗ Error: Angka tidak boleh negatif!")
        elif not pilihan.isdigit():
            print("❗ Error: Masukkan angka saja, bukan huruf!")
        else:
            angka = int(pilihan)
            if 1 <= angka <= jumlah_opsi:
                return options[angka - 1]
            else:
                print(f"❗ Error: Pilih angka antara 1 sampai {jumlah_opsi}!")