def tampilkan_hasil(kuis, user_answers):
    total_q = kuis.get_total_questions()
    final_score = kuis.calculate_score(user_answers)
    percentage = kuis.calculate_percentage(final_score)

    print("\n" + "=" * 50)
    print(f"🎉 KUIS SELESAI! Skor Anda: {final_score} / {total_q} ({percentage}%)")
    print("=" * 50)
    print("\nRincian Jawaban:\n")

    for idx in range(total_q):
        item = kuis.get_question(idx)
        user_ans = user_answers[idx]
        correct_ans = item["answer"]

        if user_ans == correct_ans:
            print(f"{idx + 1}. {item['question']} [BENAR]")
            print(f"   - Jawaban Anda: {user_ans}\n")
        else:
            print(f"{idx + 1}. {item['question']} [SALAH]")
            print(f"   - Jawaban Anda: {user_ans} | Jawaban Benar: {correct_ans}\n")