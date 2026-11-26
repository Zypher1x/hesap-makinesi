
def parantez_bul(ifade):
    baslangic = -1
    seviye = 0

    for i in range(len(ifade)):
        if ifade[i] == "(":
            if baslangic == -1:
                baslangic = i

            seviye += 1

        elif ifade[i] == ")":
            seviye -= 1

            if seviye == 0:
                return baslangic, i

    return -1, -1


def ifade_hesapla(ifade):

    # Parantezleri hesapla
    while "(" in ifade:
        baslangic, bitis = parantez_bul(ifade)

        if baslangic == -1:
            raise ValueError("Parantez hatası!")

        ic_ifade = ifade[baslangic + 1:bitis]

        sonuc = ifade_hesapla(ic_ifade)

        ifade = ifade[:baslangic] + str(sonuc) + ifade[bitis + 1:]

    sayilar = []
    islemler = []
    sayi = ""

    for i in range(len(ifade)):
        karakter = ifade[i]

        if karakter.isdigit() or karakter == ".":
            sayi += karakter

        elif karakter == "-" and (i == 0 or ifade[i - 1] in "(+-x÷%"):
            sayi += karakter

        else:
            if sayi != "":
                sayilar.append(float(sayi))
                sayi = ""

            islemler.append(karakter)

    if sayi != "":
        sayilar.append(float(sayi))

    if len(sayilar) != len(islemler) + 1:
        raise ValueError("Geçersiz matematiksel ifade!")

    i = 0

    while i < len(islemler):

        if islemler[i] == "x":
            cevap = sayilar[i] * sayilar[i + 1]

            sayilar[i] = cevap
            sayilar.pop(i + 1)
            islemler.pop(i)

        elif islemler[i] == "÷":
            if sayilar[i + 1] == 0:
                raise ZeroDivisionError("Sıfıra bölünemez!")

            cevap = sayilar[i] / sayilar[i + 1]

            sayilar[i] = cevap
            sayilar.pop(i + 1)
            islemler.pop(i)

        elif islemler[i] == "%":
            cevap = sayilar[i] * sayilar[i + 1] / 100

            sayilar[i] = cevap
            sayilar.pop(i + 1)
            islemler.pop(i)

        else:
            i += 1

    sonuc = sayilar[0]

    for i in range(len(islemler)):

        if islemler[i] == "+":
            sonuc += sayilar[i + 1]

        elif islemler[i] == "-":
            sonuc -= sayilar[i + 1]

    return sonuc