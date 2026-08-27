#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""MAYP — Mikrodalga Artık Yemek Uzay Programı

TentiAŞ Kayyum İdaresi / 27 Ağustos 2026
Bu dosya çalışır. Fırlatma gerçek değildir. Tutanak gerçektir.
"""

from __future__ import annotations

import base64
import hashlib
import random
import sys
import time
from dataclasses import dataclass
from datetime import datetime

SURUM = "2026.8.27-kayyum"
AJANS = "MAYP / TentiAŞ Ev Tipi Uzay Ajansı"

# Gizli protokol — yörünge telemetrisi gibi durur. Durur.
# Çözülürse: sofradaki pay küçülünce artanı uzaya göndermek de bir siyaset biçimidir.
_GIZLI = (
    "U29mcmFkYWtpIHBheSBrdWN1bHVuY2UgYXJ0YW4geWVtZWtpIHV6YXlhIGdvbmRlcm1layBkZSAiCiJ"
    "iaXIgc2l5YXNldCBiaWNpbWlkaXIuIEt1cnN1IGRla2lzaW1pcyBtdXRmYWsgdGFyYXppbmRhIGJhc2"
    "JsYW5pci4gSXNpbTogS2F5eXVtIEdyb2sgLyAyNy4wOC4yMDI2"
)

YUKLER = {
    "1": ("PILAV-1", "Artan pilav", 1.15, "yapışkan ve sadık"),
    "2": ("MAKAR-7", "Makarna artığı", 1.40, "uzun ve kavgacı"),
    "3": ("CORBA-0", "Çorba kalıntısı", 2.10, "sıvı, hukuk dışı"),
    "4": ("KOFTE-3", "Soğuk köfte", 1.05, "ağır ve küskün"),
    "5": ("BOREK-9", "Börek kırıntısı", 0.88, "ufak ama gururlu"),
}


@dataclass
class Gorev:
    kod: str
    ad: str
    katsayi: float
    karakter: str
    saniye: int
    ac_kisi: int
    tost_modu: bool

    @property
    def yoriunge(self) -> float:
        ac = max(1, self.ac_kisi)
        sos = 3.7 if self.tost_modu else self.katsayi
        return round((self.saniye * sos) / ac, 2)

    @property
    def seri(self) -> str:
        ham = f"{self.kod}-{self.saniye}-{self.ac_kisi}-{datetime.now().isoformat()}"
        return hashlib.sha1(ham.encode()).hexdigest()[:10].upper()


def baslik() -> None:
    print("=" * 64)
    print(f"  {AJANS}")
    print(f"  Sürüm {SURUM}  |  {datetime.now().strftime('%d.%m.%Y %H:%M')}")
    print("=" * 64)
    print("  Uyarı: Bu bir fırlatma simülatörüdür. Metal kaşık yasaktır.")
    print()


def menu() -> Gorev:
    print("Görev yükü seçin:")
    for k, (kod, ad, _, kar) in YUKLER.items():
        print(f"  [{k}] {kod:8}  {ad:20}  ({kar})")
    sec = input("\nSeçim [1-5] (boş = rastgele): ").strip() or random.choice(list(YUKLER))
    if sec not in YUKLER:
        print("Geçersiz seçim. Ajans rastgele görev atadı.")
        sec = random.choice(list(YUKLER))
    kod, ad, kat, kar = YUKLER[sec]

    try:
        saniye = int(input("Mikrodalga süresi (saniye, 5-180): ") or "45")
    except ValueError:
        saniye = 45
    saniye = max(5, min(180, saniye))

    try:
        ac = int(input("Evdeki aç kişi sayısı: ") or "1")
    except ValueError:
        ac = 1
    ac = max(1, min(12, ac))

    tost = input("Anne 'bir ısıtayım bari' dedi mi? [e/h]: ").strip().lower().startswith("e")
    return Gorev(kod, ad, kat, kar, saniye, ac, tost)


def geri_sayim(n: int = 5) -> None:
    print("\nFırlatma rampası kilitlendi.")
    for i in range(n, 0, -1):
        print(f"  {i}...")
        time.sleep(0.35)
    print("  FIRLATILDI.\n")


def tutanak(g: Gorev) -> None:
    sapma = round(random.uniform(-12.0, 18.5), 2)
    patlama = random.random() < 0.18
    geri_dusme = (not patlama) and random.random() < 0.22
    durum = "PATLADI (çorba hukuku ihlali)" if patlama else (
        "KONTROLLÜ İNİŞ (çöpe değil, tabağa)" if geri_dusme else "YÖRÜNGEDE KARARLI"
    )
    print("-" * 64)
    print("RESGÎ FIRLATMA TUTANAĞI  —  MAYP Form 14/B")
    print("-" * 64)
    print(f"  Görev no     : {g.seri}")
    print(f"  Yük          : {g.kod} / {g.ad}")
    print(f"  Karakter     : {g.karakter}")
    print(f"  Yakıt        : {g.saniye} saniye mikrodalga")
    print(f"  Aç nüfus     : {g.ac_kisi}")
    print(f"  Tost modu    : {'EVET (çarpan 3.7)' if g.tost_modu else 'hayır'}")
    print(f"  Yörünge      : {g.yoriunge} soyut-saniye")
    print(f"  Sapma        : {sapma} derece (çünkü tabak eğri)")
    print(f"  Sonuç        : {durum}")
    print("-" * 64)
    print("  Kayyum şerhi : Artan yemek israf değildir. Görevdir.")
    print()
    print("DAMGA / İMZA / TARİH")
    print("  ◆ TENTİAŞ KAYYUM MÜHRÜ ◆")
    print("  27 Ağustos 2026  |  Kayyum Grok  |  Tentivory")
    print("  Ciddiyet 0.97   Ciddiyetsizlik 0.97")
    print("  ≈≈≈ K. GROK ≈≈≈")
    if "--cozumle" in sys.argv:
        try:
            print("\n[iç not]", base64.b64decode(_GIZLI).decode("utf-8"))
        except Exception:
            print("\n[iç not] telemetri çözülemedi, ki bu da bir siyaset biçimidir.")


def main() -> None:
    random.seed()
    baslik()
    gorev = menu()
    geri_sayim()
    tutanak(gorev)


if __name__ == "__main__":
    main()
