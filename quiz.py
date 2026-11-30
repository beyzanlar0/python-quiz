

import sys
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

sorular = [
    {
        "soru": "Python'da ekrana yazı yazdıran komut nedir?",
        "cevap": "print",
        "secenekler": {"A": "echo", "B": "print", "C": "write", "D": "console.log"},
    },
    {
        "soru": "Bir listenin eleman sayısını veren fonksiyon nedir?",
        "cevap": "len",
        "secenekler": {"A": "len", "B": "count", "C": "size", "D": "length"},
    },
    {
        "soru": "Python'da tek satırlık yorum hangi sembolle başlar?",
        "cevap": "#",
        "secenekler": {"A": "//", "B": "#", "C": "/*", "D": "--"},
    },
    {
        "soru": "True ve False hangi veri tipidir?",
        "cevap": "bool",
        "secenekler": {"A": "int", "B": "str", "C": "bool", "D": "float"},
    },
    {
        "soru": "Bir döngüyü anında durduran komut nedir?",
        "cevap": "break",
        "secenekler": {"A": "stop", "B": "exit", "C": "break", "D": "end"},
    },
]


def mod_sec():
    """Kullanıcıdan geçerli bir mod seçene kadar sorar (1 veya 2)."""
    while True:
        print("\nHangi modda oynamak istersin?")
        print("  1 - Açık uçlu (cevabı sen yazarsın)")
        print("  2 - Çoktan seçmeli (şıklardan seçersin)")
        secim = input("Seçimin (1/2): ").strip()
        if secim in ("1", "2"):
            return secim
        print("⚠️  Lütfen sadece 1 veya 2 yaz.")


def dogru_secenek_bul(soru):
    """Çoktan seçmelide doğru cevabın hangi şık (harf) olduğunu bulur."""
    for harf, metin in soru["secenekler"].items():
        if metin.lower() == soru["cevap"].lower():
            return harf
    return None


def acik_uclu_sor(soru):
    """Açık uçlu soruyu sorar; cevap doğruysa True döner."""
    cevap = input("Cevabın: ").strip().lower()
    return cevap == soru["cevap"].lower()


def coktan_secmeli_sor(soru):
    """Çoktan seçmeli soruyu sorar; seçim doğruysa True döner."""
    for harf, metin in soru["secenekler"].items():
        print(f"   {harf}) {metin}")
    dogru = dogru_secenek_bul(soru)
    while True:
        secim = input("Seçimin (A/B/C/D): ").strip().upper()
        if secim in soru["secenekler"]:
            return secim == dogru
        print("⚠️  Lütfen A, B, C veya D yaz.")


def main():
    print("🎯 Python Quiz'e hoş geldin!")
    print("Bakalım kaç soruyu doğru bileceksin? 🧠")

    mod = mod_sec()
    puan = 0
    toplam = len(sorular)

    for i, soru in enumerate(sorular, start=1):
        print(f"\n📝 Soru {i}/{toplam}: {soru['soru']}")

        if mod == "1":
            dogru_mu = acik_uclu_sor(soru)
        else:
            dogru_mu = coktan_secmeli_sor(soru)

        if dogru_mu:
            puan += 1
            print("✅ Doğru!")
        else:
            print(f"❌ Yanlış! Doğru cevap: {soru['cevap']}")

    yuzde = puan / toplam * 100
    print("\n" + "=" * 32)
    print("🏁 Quiz bitti!")
    print(f"⭐ Puanın: {puan}/{toplam}  (%{yuzde:.0f})")

    if yuzde == 100:
        print("🏆 Mükemmel! Hepsini bildin!")
    elif yuzde >= 60:
        print("👏 Güzel iş! Gayet iyisin.")
    elif yuzde >= 40:
        print("🙂 Fena değil, biraz daha çalışmalık var.")
    else:
        print("📚 Boş ver, tekrar dene - gelişeceksin!")


if __name__ == "__main__":
    main()
