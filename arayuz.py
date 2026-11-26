import tkinter as tk
import math

from hesaplamalar import ifade_hesapla
from bilimsel import ussu_alma, kare_kok, yuzde
from geometri import daire_alan, dikdortgen_alan, ucgen_alan
from trigonometri import acilari_kontrol, kenarlari_kontrol

islem = ""


def arayuz_baslat():
    global islem

    pencere = tk.Tk()
    pencere.title("Hesap Makinesi")
    pencere.geometry("400x650")
    pencere.resizable(False, False)
    pencere.configure(bg="#F3F4F6")

    ekran = tk.Label(
        pencere,
        text="",
        font=("Arial", 25),
        bg="#FFFFFF",
        fg="#111827",
        anchor="e",
        padx=15
    )
    ekran.pack(fill="x", padx=15, pady=(20, 5), ipady=20)

    sonuc_etiketi = tk.Label(
        pencere,
        text="",
        font=("Arial", 15),
        bg="#F3F4F6",
        fg="#6B7280",
        anchor="e",
        padx=20
    )
    sonuc_etiketi.pack(fill="x", padx=15)

    def ekrani_guncelle():
        ekran.config(text=islem)
        sonucu_guncelle()

    def sonucu_guncelle():
        try:
            if islem:
                sonuc = ifade_hesapla(islem)
                sonuc_etiketi.config(text=f"= {sonuc}")
            else:
                sonuc_etiketi.config(text="")

        except (ValueError, ZeroDivisionError, IndexError):
            sonuc_etiketi.config(text="")

    def ekrana_yaz(yazi):
        global islem
        islem += yazi
        ekrani_guncelle()

    def temizle():
        global islem
        islem = ""
        ekrani_guncelle()

    def sil():
        global islem
        islem = islem[:-1]
        ekrani_guncelle()

    def hesapla():
        global islem

        try:
            sonuc = ifade_hesapla(islem)
            islem = str(sonuc)
            ekrani_guncelle()

        except ZeroDivisionError:
            sonuc_etiketi.config(text="Sıfıra bölünemez!")

        except (ValueError, IndexError):
            sonuc_etiketi.config(text="Geçersiz işlem!")

    def bilimsel_islem(tus):
        global islem

        if tus == "%":
            ekrana_yaz("%")
            return
        
        try:
            sayi = float(islem)

            if tus == "x²":
                sonuc = ussu_alma(sayi, 2)

            elif tus == "√":
                sonuc = kare_kok(sayi)

            else:
                return

            islem = str(sonuc)
            ekrani_guncelle()

        except ValueError:
            sonuc_etiketi.config(text="Geçersiz işlem!")

        except Exception:
            sonuc_etiketi.config(text="İşlem gerçekleştirilemedi!")

    def trigonometrik_islem():
        trig_pencere = tk.Toplevel(pencere)
        trig_pencere.title("Trigonometri")
        trig_pencere.geometry("600x950")
        trig_pencere.resizable(False, False)
        trig_pencere.configure(bg="#F3F4F6")

        tk.Label(
            trig_pencere,
            text="Dik Üçgen Trigonometri",
            font=("Arial", 17, "bold"),
            bg="#F3F4F6",
            fg="#111827"
        ).pack(pady=15)

        icerik = tk.Frame(trig_pencere, bg="#F3F4F6")
        icerik.pack(fill="both", expand=True, padx=20)

        tk.Label(
            icerik,
            text="Açılar",
            font=("Arial", 13, "bold"),
            bg="#F3F4F6"
        ).pack(pady=5)

        acilar = []

        for i in range(3):
            tk.Label(
                icerik,
                text=f"{chr(65 + i)} açısı:",
                font=("Arial", 10),
                bg="#F3F4F6"
            ).pack()

            giris = tk.Entry(
                icerik,
                font=("Arial", 11),
                justify="center"
            )
            giris.pack(pady=3)
            acilar.append(giris)

        tk.Label(
            icerik,
            text="Kenarlar",
            font=("Arial", 13, "bold"),
            bg="#F3F4F6"
        ).pack(pady=(12, 5))

        kenarlar = []

        kenar_isimleri = [
            "Karşı kenar:",
            "Komşu kenar:",
            "Hipotenüs:"
        ]

        for isim in kenar_isimleri:
            tk.Label(
                icerik,
                text=isim,
                font=("Arial", 10),
                bg="#F3F4F6"
            ).pack()

            giris = tk.Entry(
                icerik,
                font=("Arial", 11),
                justify="center"
            )
            giris.pack(pady=3)
            kenarlar.append(giris)

        tk.Label(
            icerik,
            text="Referans açıyı seçin:",
            font=("Arial", 10),
            bg="#F3F4F6"
        ).pack(pady=(10, 3))

        referans = tk.StringVar(value="A")

        secim = tk.OptionMenu(
            icerik,
            referans,
            "A",
            "B",
            "C"
        )
        secim.config(font=("Arial", 10), width=8)
        secim.pack()

        sonuc_yazisi = tk.Label(
            icerik,
            text="",
            font=("Arial", 11, "bold"),
            bg="#F3F4F6",
            fg="#2563EB",
            justify="left"
        )
        sonuc_yazisi.pack(pady=10)

        tuval = tk.Canvas(
            icerik,
            width=350,
            height=230,
            bg="white",
            highlightthickness=1,
            highlightbackground="#D1D5DB"
        )
        tuval.pack(pady=10)

        def ucgen_ciz(aci1, aci2, aci3):
            tuval.delete("all")

            taban = 200

            aci_radyan = math.radians(aci1)

            kenar = taban * math.sin(math.radians(aci2)) / math.sin(math.radians(aci3))

            x = kenar * math.cos(aci_radyan)
            y = -kenar * math.sin(aci_radyan)

            noktalar = [
                0, 0,
                taban, 0,
                x, y
            ]

            x_degerleri = [0, taban, x]
            y_degerleri = [0, 0, y]

            min_x = min(x_degerleri)
            max_x = max(x_degerleri)
            min_y = min(y_degerleri)
            max_y = max(y_degerleri)

            genislik = max_x - min_x
            yukseklik = max_y - min_y

            olcek = min(
                280 / genislik,
                170 / yukseklik
            )

            noktalar = []

            for i in range(0, 6, 2):
                yeni_x = (0 if i == 0 else taban if i == 2 else x)
                yeni_y = (0 if i == 0 or i == 2 else y)

                yeni_x = (yeni_x - min_x) * olcek + 35
                yeni_y = (yeni_y - min_y) * olcek + 25

                noktalar.extend([yeni_x, yeni_y])

            tuval.create_polygon(
                noktalar,
                outline="#2563EB",
                fill="#DBEAFE",
                width=3
            )

            tuval.create_text(
                noktalar[0] - 15, noktalar[1] + 15,
                text=f"A: {aci1}°",
                font=("Arial", 10, "bold")
            )

            tuval.create_text(
                noktalar[2] + 15, noktalar[3] + 15,
                text=f"B: {aci2}°",
                font=("Arial", 10, "bold")
            )

            tuval.create_text(
                noktalar[4], noktalar[5] - 15,
                text=f"C: {aci3}°",
                font=("Arial", 10, "bold")
            )

        def hesapla_trig():
            try:
                aci1 = float(acilar[0].get())
                aci2 = float(acilar[1].get())
                aci3 = float(acilar[2].get())

                karsi = float(kenarlar[0].get())
                komsu = float(kenarlar[1].get())
                hipotenus = float(kenarlar[2].get())

                if not acilari_kontrol(aci1, aci2, aci3):
                    sonuc_yazisi.config(
                        text="Açılar geçersiz!\n"
                             "Toplamları 180° olmalı ve biri 90° olmalı."
                    )
                    tuval.delete("all")
                    return

                if not kenarlari_kontrol(karsi, komsu, hipotenus):
                    sonuc_yazisi.config(
                        text="Kenarlar geçersiz!\n"
                             "Pozitif olmalı ve Pisagor kuralına uymalı."
                    )
                    tuval.delete("all")
                    return

                secilen = referans.get()
                secilen_aci = [aci1, aci2, aci3]["ABC".index(secilen)]

                if secilen_aci == 90:
                    sonuc_yazisi.config(
                        text="Referans açı 90° olamaz!"
                    )
                    return

                sinus = karsi / hipotenus
                kosinus = komsu / hipotenus
                tanjant = karsi / komsu
                kotanjant = komsu / karsi

                sonuc_yazisi.config(
                    text=f"{secilen} açısı için:\n"
                         f"Sinüs: {sinus:.4f}\n"
                         f"Kosinüs: {kosinus:.4f}\n"
                         f"Tanjant: {tanjant:.4f}\n"
                         f"Kotanjant: {kotanjant:.4f}"
                )

                ucgen_ciz(aci1, aci2, aci3)

            except ValueError:
                sonuc_yazisi.config(
                    text="Lütfen bütün alanlara geçerli sayılar girin!"
                )
                tuval.delete("all")

            except ZeroDivisionError:
                sonuc_yazisi.config(
                    text="Bu işlem için sıfıra bölme yapılamaz!"
                )

        tk.Button(
            icerik,
            text="Hesapla ve Çiz",
            font=("Arial", 12, "bold"),
            bg="#2563EB",
            fg="white",
            relief="flat",
            command=hesapla_trig
        ).pack(pady=10)

    def geometri_penceresi():
        geometri = tk.Toplevel(pencere)
        geometri.title("Geometri İşlemleri")
        geometri.geometry("350x430")
        geometri.resizable(False, False)
        geometri.configure(bg="#F3F4F6")

        tk.Label(
            geometri,
            text="Geometri Hesaplamaları",
            font=("Arial", 17, "bold"),
            bg="#F3F4F6",
            fg="#111827"
        ).pack(pady=(25, 20))

        icerik = tk.Frame(geometri, bg="#F3F4F6")
        icerik.pack(fill="both", expand=True, padx=30)

        icerik.columnconfigure(0, weight=1)

        secim_var = tk.StringVar(value="Daire")

        tk.Label(
            icerik,
            text="Şekil seçin:",
            font=("Arial", 11),
            bg="#F3F4F6",
            fg="#111827"
        ).grid(row=0, column=0, pady=(0, 5))

        secim = tk.OptionMenu(
            icerik,
            secim_var,
            "Daire",
            "Dikdörtgen",
            "Üçgen"
        )
        secim.config(font=("Arial", 11), width=15)
        secim.grid(row=1, column=0, pady=(0, 15))

        birinci_etiket = tk.Label(
            icerik,
            text="Yarıçap:",
            font=("Arial", 11),
            bg="#F3F4F6",
            fg="#111827"
        )
        birinci_etiket.grid(row=2, column=0, pady=(5, 5))

        birinci_giris = tk.Entry(
            icerik,
            font=("Arial", 13),
            justify="center"
        )
        birinci_giris.grid(row=3, column=0, sticky="ew", ipady=4)

        ikinci_etiket = tk.Label(
            icerik,
            text="",
            font=("Arial", 11),
            bg="#F3F4F6",
            fg="#111827"
        )

        ikinci_giris = tk.Entry(
            icerik,
            font=("Arial", 13),
            justify="center"
        )

        sonuc_yazisi = tk.Label(
            icerik,
            text="",
            font=("Arial", 13, "bold"),
            bg="#F3F4F6",
            fg="#2563EB"
        )
        sonuc_yazisi.grid(row=6, column=0, pady=15)

        def alanlari_guncelle(*args):
            sekil = secim_var.get()

            ikinci_etiket.grid_remove()
            ikinci_giris.grid_remove()

            if sekil == "Daire":
                birinci_etiket.config(text="Yarıçap:")

            elif sekil == "Dikdörtgen":
                birinci_etiket.config(text="Kısa kenar:")
                ikinci_etiket.config(text="Uzun kenar:")
                ikinci_etiket.grid(row=4, column=0, pady=(15, 5))
                ikinci_giris.grid(row=5, column=0, sticky="ew", ipady=4)

            elif sekil == "Üçgen":
                birinci_etiket.config(text="Taban:")
                ikinci_etiket.config(text="Yükseklik:")
                ikinci_etiket.grid(row=4, column=0, pady=(15, 5))
                ikinci_giris.grid(row=5, column=0, sticky="ew", ipady=4)

        def alan_hesapla():
            try:
                birinci = float(birinci_giris.get())
                sekil = secim_var.get()

                if birinci <= 0:
                    sonuc_yazisi.config(text="Ölçüler pozitif olmalı!")
                    return

                if sekil == "Daire":
                    sonuc = daire_alan(birinci)

                else:
                    ikinci = float(ikinci_giris.get())

                    if ikinci <= 0:
                        sonuc_yazisi.config(text="Ölçüler pozitif olmalı!")
                        return

                    if sekil == "Dikdörtgen":
                        sonuc = dikdortgen_alan(birinci, ikinci)

                    elif sekil == "Üçgen":
                        sonuc = ucgen_alan(birinci, ikinci)

                sonuc_yazisi.config(text=f"Alan: {sonuc:.2f}")

            except ValueError:
                sonuc_yazisi.config(text="Geçerli bir sayı girin!")

        secim_var.trace_add("write", alanlari_guncelle)

        tk.Button(
            icerik,
            text="Hesapla",
            font=("Arial", 12, "bold"),
            bg="#2563EB",
            fg="white",
            relief="flat",
            command=alan_hesapla
        ).grid(row=7, column=0, pady=10)

    tuslar = [
        ["7", "8", "9", "÷"],
        ["4", "5", "6", "x"],
        ["1", "2", "3", "-"],
        ["C", "0", ".", "+"],
        ["√", "x²", "%", "(", ")"],
        ["Trigonometri"],
        ["="],
        ["Geometri"]
    ]

    tus_alani = tk.Frame(pencere, bg="#F3F4F6")
    tus_alani.pack(expand=True, fill="both", padx=10, pady=15)

    for satir in tuslar:
        satir_alani = tk.Frame(tus_alani, bg="#F3F4F6")
        satir_alani.pack(expand=True, fill="both")

        for tus in satir:

            if tus == "C":
                komut = temizle

            elif tus == "=":
                komut = hesapla

            elif tus == "Geometri":
                komut = geometri_penceresi

            elif tus == "Trigonometri":
                komut = trigonometrik_islem

            elif tus in ["√", "x²", "%"]:
                komut = lambda s=tus: bilimsel_islem(s)

            elif tus == ")":
                komut = lambda: ekrana_yaz(")")

            elif tus == "(":
                komut = lambda: ekrana_yaz("(")

            elif tus == "⌫":
                komut = sil

            else:
                komut = lambda s=tus: ekrana_yaz(s)

            renk = "#2563EB" if tus in ["=", "Geometri", "Trigonometri"] else "#FFFFFF"

            buton = tk.Button(
                satir_alani,
                text=tus,
                font=("Arial", 13, "bold"),
                bg=renk,
                fg="white" if tus in ["=", "Geometri", "Trigonometri"] else "#111827",
                activebackground="#DBEAFE",
                relief="flat",
                command=komut
            )

            buton.pack(
                side="left",
                expand=True,
                fill="both",
                padx=4,
                pady=4
            )

    def klavye_kontrol(event):
        tus = event.keysym

        if event.char in "0123456789":
            ekrana_yaz(event.char)

        elif event.char in ["+", "-"]:
            ekrana_yaz(event.char)

        elif event.char == "*":
            ekrana_yaz("x")

        elif event.char == "/":
            ekrana_yaz("÷")

        elif event.char == "." or event.char == ",":
            ekrana_yaz(".")

        elif event.char in ["(", ")"]:
            ekrana_yaz(event.char)

        elif tus in ["Return", "KP_Enter"]:
            hesapla()

        elif tus == "BackSpace":
            sil()

        elif tus == "Escape":
            temizle()

    pencere.bind("<Key>", klavye_kontrol)

    pencere.mainloop()