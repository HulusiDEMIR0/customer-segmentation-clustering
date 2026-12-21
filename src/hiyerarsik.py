"""Agglomerative (birleştirici) hiyerarşik kümeleme uygular.

Başlangıçta her müşteri ayrı bir gruptur. Algoritma, grupları adım adım
birleştirerek istenen küme sayısına ulaşır.
"""

import matplotlib.pyplot as plt
from sklearn.cluster import AgglomerativeClustering

from common import (
    CIKTI_KLASORU,
    KUME_SAYISI,
    OZELLIKLER,
    veriyi_olceklendir,
    veriyi_yukle,
)


def hiyerarsik_modeli_calistir(olcekli_veri):
    """Ward yöntemiyle hiyerarşik modeli eğitir ve küme etiketlerini döndürür.

    Ward bağlantısı, birleştirme sırasında küme içi farklılığın artışını
    mümkün olduğunca düşük tutmaya çalışır. Bu ayar Öklid uzaklığıyla kullanılır.
    """
    model = AgglomerativeClustering(
        n_clusters=KUME_SAYISI,  # Birleştirme sonunda kalacak küme sayısı
        linkage="ward",
    )
    return model.fit_predict(olcekli_veri)


def grafigi_kaydet(sonuc):
    """Hiyerarşik algoritmanın kümelerini saçılım grafiğine kaydeder."""
    plt.figure(figsize=(8, 6))

    # Her kümenin müşterilerini gelir ve harcama değerleriyle göster.
    for kume_no, kume_verisi in sonuc.groupby("Cluster"):
        plt.scatter(
            kume_verisi[OZELLIKLER[0]],
            kume_verisi[OZELLIKLER[1]],
            label=f"Küme {kume_no}",
            alpha=0.75,
        )

    plt.title("Hiyerarşik Kümeleme Sonuçları")
    plt.xlabel("Yıllık gelir (bin $)")
    plt.ylabel("Harcama puanı")
    plt.legend(title="Küme")
    plt.tight_layout()
    plt.savefig(CIKTI_KLASORU / "hiyerarsik_grafigi.png", dpi=150)
    plt.close()


def main():
    """Veriyi hazırlar, hiyerarşik kümelemeyi çalıştırır ve sonuçları kaydeder."""
    CIKTI_KLASORU.mkdir(exist_ok=True)

    # İki algoritmanın karşılaştırılabilmesi için ortak veri hazırlığını kullan.
    veri = veriyi_yukle()
    olcekli_veri = veriyi_olceklendir(veri)

    # Model etiketleri, veri satırlarının sırasıyla eşleşir.
    kume_etiketleri = hiyerarsik_modeli_calistir(olcekli_veri)
    sonuc = veri.copy()
    sonuc["Cluster"] = kume_etiketleri

    sonuc.to_csv(CIKTI_KLASORU / "hiyerarsik_sonuclari.csv", index=False)
    grafigi_kaydet(sonuc)
    print(f"Hiyerarşik kümeleme sonuçları kaydedildi: {CIKTI_KLASORU}")


if __name__ == "__main__":
    main()
