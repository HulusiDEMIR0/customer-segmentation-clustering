"""K-Means ve hiyerarşik kümeleme sonuçlarını karşılaştırır."""

import matplotlib.pyplot as plt
import pandas as pd
from sklearn.metrics import adjusted_rand_score

from common import CIKTI_KLASORU, OZELLIKLER, veriyi_yukle


def sonuclari_yukle():
    """İki algoritmanın kaydettiği küme etiketlerini okur."""
    kmeans_dosyasi = CIKTI_KLASORU / "kmeans_sonuclari.csv"
    hiyerarsik_dosyasi = CIKTI_KLASORU / "hiyerarsik_sonuclari.csv"

    if not kmeans_dosyasi.exists() or not hiyerarsik_dosyasi.exists():
        raise FileNotFoundError(
            "Karşılaştırmadan önce src/kmeans.py ve src/hiyerarsik.py dosyalarını çalıştırın."
        )

    kmeans_etiketleri = pd.read_csv(kmeans_dosyasi)["Cluster"]
    hiyerarsik_etiketleri = pd.read_csv(hiyerarsik_dosyasi)["Cluster"]
    return kmeans_etiketleri, hiyerarsik_etiketleri


def ciftleri_say(kmeans_etiketleri, hiyerarsik_etiketleri):
    """İki yöntemde birlikte/ayrı kalan müşteri çiftlerini sayar.

    Aynı çift iki sırada da bulunduğundan sayımın sonunda sonuçlar ikiye bölünür.
    """
    toplam_cift = 0
    birlikte_cift = 0
    ayri_cift = 0
    musteri_sayisi = len(kmeans_etiketleri)

    for ilk in range(musteri_sayisi):
        for ikinci in range(ilk + 1, musteri_sayisi):
            toplam_cift += 1
            kmeans_birlikte = kmeans_etiketleri.iloc[ilk] == kmeans_etiketleri.iloc[ikinci]
            hiyerarsik_birlikte = (
                hiyerarsik_etiketleri.iloc[ilk] == hiyerarsik_etiketleri.iloc[ikinci]
            )

            if kmeans_birlikte == hiyerarsik_birlikte:
                birlikte_cift += 1
            else:
                ayri_cift += 1

    uyum_yuzdesi = birlikte_cift / toplam_cift * 100 if toplam_cift else 0
    return toplam_cift, birlikte_cift, ayri_cift, uyum_yuzdesi


def karsilastirma_grafigini_kaydet(veri, kmeans_etiketleri, hiyerarsik_etiketleri, uyum):
    """İki algoritmanın grafiklerini aynı görselde yan yana kaydeder."""
    fig, eksenler = plt.subplots(1, 2, figsize=(13, 5), sharex=True, sharey=True)
    algoritmalar = [
        (eksenler[0], kmeans_etiketleri, "K-Means"),
        (eksenler[1], hiyerarsik_etiketleri, "Hiyerarşik Kümeleme"),
    ]

    for eksen, etiketler, baslik in algoritmalar:
        # Her algoritmanın her kümesini ayrı renkte çiz.
        for kume_no in sorted(etiketler.unique()):
            kume_satirlari = etiketler == kume_no
            eksen.scatter(
                veri.loc[kume_satirlari, OZELLIKLER[0]],
                veri.loc[kume_satirlari, OZELLIKLER[1]],
                label=f"Küme {kume_no}",
                alpha=0.75,
            )

        eksen.set_title(baslik)
        eksen.set_xlabel("Yıllık gelir (bin $)")
        eksen.grid(alpha=0.2)
        eksen.legend()

    eksenler[0].set_ylabel("Harcama puanı")
    fig.suptitle(f"Algoritma karşılaştırması — müşteri çiftleri uyumu: %{uyum:.1f}")
    fig.tight_layout()
    fig.savefig(CIKTI_KLASORU / "algoritma_karsilastirma.png", dpi=160)
    plt.close(fig)


def raporu_kaydet(musteri_sayisi, toplam, uyumlu, uyumsuz, uyum_yuzdesi):
    """Karşılaştırma sayılarını Markdown raporuna yazar."""
    rapor_metni = f"""# Kümeleme Algoritmaları Karşılaştırma Raporu

- Müşteri sayısı: **{musteri_sayisi}**
- İncelenen müşteri çifti: **{toplam}**
- İki yöntemde aynı şekilde gruplanan çift: **{uyumlu}**
- İki yöntemde farklı şekilde gruplanan çift: **{uyumsuz}**
- Çift bazında uyum: **%{uyum_yuzdesi:.1f}**

Uyumlu çiftler, iki yöntemde de birlikte veya iki yöntemde de ayrı kümelere konmuştur.
Uyumsuz çiftler, bir yöntemde birlikteyken diğer yöntemde ayrı kümelere konmuştur.
Küme numaraları algoritmalar arasında keyfi olduğundan doğrudan numaralar kıyaslanmamıştır.
"""
    (CIKTI_KLASORU / "karsilastirma_raporu.md").write_text(rapor_metni, encoding="utf-8")


def main():
    """Sonuçları karşılaştırır, rapor ve yan yana grafik üretir."""
    CIKTI_KLASORU.mkdir(exist_ok=True)
    veri = veriyi_yukle()
    kmeans_etiketleri, hiyerarsik_etiketleri = sonuclari_yukle()

    toplam, uyumlu, uyumsuz, uyum_yuzdesi = ciftleri_say(
        kmeans_etiketleri, hiyerarsik_etiketleri
    )
    karsilastirma_grafigini_kaydet(
        veri, kmeans_etiketleri, hiyerarsik_etiketleri, uyum_yuzdesi
    )
    raporu_kaydet(len(veri), toplam, uyumlu, uyumsuz, uyum_yuzdesi)

    print(f"Karşılaştırma raporu: {CIKTI_KLASORU / 'karsilastirma_raporu.md'}")
    print(f"Yan yana grafik: {CIKTI_KLASORU / 'algoritma_karsilastirma.png'}")


if __name__ == "__main__":
    main()
