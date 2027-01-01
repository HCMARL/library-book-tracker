# Kütüphane Kitap Takip Programı
# Kitaplar şu yapıda tutulur: [kitap_adı, yazar_adı, sayfa_sayısı]

kitaplar = []  # Tüm kitapların tutulduğu liste

# Program sonsuz döngü içinde çalışır
while True:
    # Menü
    print("\n=== KÜTÜPHANE KİTAP TAKİP PROGRAMI ===")
    print("1 - Kitap Ekle")
    print("2 - Kitapları Listele")
    print("3 - Kitap Ara")
    print("4 - Kitap Sil")
    print("5 - Çıkış")
    
    secim = input("Seçiminizi giriniz: ")

    # 1) Kitap Ekleleyen kod
    if secim == "1":
        print("\n--- Kitap Ekleme ---")
        ad = input("Kitap adı: ")
        yazar = input("Yazar adı: ")
        sayfa = input("Sayfa sayısı: ")

        # Sayfa sayısının pozitif olması kontrol eden kod
        if sayfa.isdigit():
            if int(sayfa) > 0:
                kitap = [ad, yazar, int(sayfa)]
                kitaplar.append(kitap)
                print("Kitap başarıyla eklendi!")
            else:
                print("HATA: Sayfa sayısı 0'dan büyük olmalıdır!")
        else:
            print("HATA: Sayfa sayısı bir sayı olmalıdır!")

    # 2) Kitapları Listeleme kodu
    elif secim == "2":
        print("\n--- Kayıtlı Kitaplar ---")

        if len(kitaplar) == 0:
            print("Kütüphanede hiç kitap yok!")
        else:
            # for döngüsü ile listeleme kodu
            for i in range(len(kitaplar)):
                kitap = kitaplar[i]
                print(f"{i+1}. Kitap | Ad: {kitap[0]} | Yazar: {kitap[1]} | Sayfa: {kitap[2]}")

    # 3) Kitap arama kodu
    elif secim == "3":
        print("\n--- Kitap Arama ---")
        aranan = input("Aranan kitap adı: ")

        bulundu = False

        for kitap in kitaplar:
            if kitap[0].lower() == aranan.lower():
                print(f"Kitap bulundu! Yazar: {kitap[1]}, Sayfa: {kitap[2]}")
                bulundu = True

        if not bulundu:
            print("Bu isimde bir kitap bulunamadı.")

    # 4) Kitap Sil kodu
    elif secim == "4":
        print("\n--- Kitap Silme ---")
        silinecek = input("Silinecek kitap adı: ")

        silindi = False

        for kitap in kitaplar:
            if kitap[0].lower() == silinecek.lower():
                kitaplar.remove(kitap)
                print("Kitap başarıyla silindi.")
                silindi = True
                break  # Bir kitap silindikten sonra döngüden çıkaran kod

        if not silindi:
            print("Bu isimde bir kitap bulunamadı.")

    # 5) Çıkış kodu
    elif secim == "5":
        print("\nProgram kapatılıyor...")
        print("Toplam kitap sayısı:", len(kitaplar))
        break

    # Hatalı seçim kodu
    else:
        print("Hatalı bir seçim yaptınız! Lütfen 1-5 arasında bir değer giriniz.")
