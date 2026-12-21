"""K-Means algoritmasıyla müşterileri kümelere ayırır.

Bu dosya veriyi yükler, sayısal özellikleri ölçeklendirir, K-Means modelini
çalıştırır ve küme etiketlerini CSV ile grafik olarak kaydeder.
"""

import matplotlib.pyplot as plt
from sklearn.cluster import KMeans

from common import (
    CIKTI_KLASORU,
    KUME_SAYISI,
    OZELLIKLER,
    veriyi_olceklendir,
    veriyi_yukle,
)


def kmeans_modelini_calistir(olcekli_veri):
    """K-Means modelini eğitip her müşteri için küme numarası döndürür.

    random_state sonuçların tekrar üretilebilir olmasını sağlar.
    n_init modelin farklı başlangıç merkezleriyle birkaç kez denenmesini sağlar.
    """
    model = KMeans(
        n_clusters=KUME_SAYISI,  # Oluşturulacak küme sayısı
        random_state=42,
        n_init=10,
    )
    return model.fit_predict(olcekli_veri)


def grafigi_kaydet(sonuc):
    """Gelir ve harcama puanını kullanarak kümeleri grafiğe çizer."""
    plt.figure(figsize=(8, 6))

    # Her küme farklı renkte gösterilir.
    for kume_no, kume_verisi in sonuc.groupby("Cluster"):
        plt.scatter(
            kume_verisi[OZELLIKLER[0]],
            kume_verisi[OZELLIKLER[1]],
            label=f"Küme {kume_no}",
            alpha=0.75,
        )

    plt.title("K-Means Müşteri Kümeleri")
    plt.xlabel("Yıllık gelir (bin $)")
    plt.ylabel("Harcama puanı")
    plt.legend(title="Küme")
    plt.tight_layout()
    plt.savefig(CIKTI_KLASORU / "kmeans_grafigi.png", dpi=150)
    plt.close()


def main():
    """Veri hazırlama, modelleme ve çıktı kaydetme adımlarını yürütür."""
    CIKTI_KLASORU.mkdir(exist_ok=True)

    # Model öncesi veriyi oku ve K-Means için özellikleri ölçeklendir.
    veri = veriyi_yukle()
    olcekli_veri = veriyi_olceklendir(veri)

    # K-Means her müşteri için bir küme etiketi üretir.
    kume_etiketleri = kmeans_modelini_calistir(olcekli_veri)

    # Etiketleri orijinal gelir ve harcama değerlerinin yanına ekle.
    sonuc = veri.copy()
    sonuc["Cluster"] = kume_etiketleri
    sonuc.to_csv(CIKTI_KLASORU / "kmeans_sonuclari.csv", index=False)

    grafigi_kaydet(sonuc)
    print(f"K-Means sonuçları kaydedildi: {CIKTI_KLASORU}")


if __name__ == "__main__":
    main()
