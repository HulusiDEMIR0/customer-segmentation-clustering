# Müşteri Segmentasyonu: K-Means ve Hiyerarşik Kümeleme

## Projenin amacı

Bu projede 200 müşteri, yıllık gelir ve harcama puanı kullanılarak beş kümeye ayrılmıştır. Aynı veri üzerinde K-Means ve hiyerarşik kümeleme uygulanmış; iki yöntemin müşterileri ne ölçüde benzer biçimde grupladığı karşılaştırılmıştır.

## Veri seti

Kullanılan Mall Customer Segmentation veri setinde müşterilerin yaşı, yıllık geliri ve harcama puanı gibi bilgiler yer alır. Bu analizde yalnızca `Annual Income (k$)` (yıllık gelir, bin dolar) ve `Spending Score (1-100)` (harcama puanı) kullanılmıştır. Bu iki değer ölçeklendirilmiştir; böylece farklı ölçü birimlerinin uzaklık hesaplarını orantısız etkilemesi azaltılmıştır.

## Neden bu iki algoritma?

**K-Means**, müşterileri küme merkezlerine olan uzaklıklarına göre gruplar. Hızlı ve anlaşılır olduğu için temel bir segmentasyon yöntemi olarak seçilmiştir. Küme sayısı önceden verilir; bu projede 5 kullanılmıştır.

**Hiyerarşik kümeleme**, başlangıçta her müşteriyi ayrı kabul eder ve benzer grupları adım adım birleştirir. Ward yöntemi, birleştirme sırasında küme içi farklılığın artışını düşük tutmaya çalışır. Bu yöntem, K-Means’ten farklı bir grup oluşturma yaklaşımı sunduğu için karşılaştırma amacıyla seçilmiştir. Burada da sonuçların karşılaştırılabilmesi için 5 küme kullanılmıştır.

## Sonuçlar

Her iki algoritma da aynı 200 müşteri üzerinde çalıştırılmıştır. Karşılaştırmada 19.900 müşteri çifti incelenmiştir:

- **19.456 çift (%97,8):** İki algoritmada da birlikte ya da iki algoritmada da ayrı kümelerde kalmıştır.
- **444 çift (%2,2):** Bir algoritmada birlikteyken diğerinde ayrı kümelere düşmüştür.

Bu değer, iki yöntemin müşteri çiftlerini gruplama kararlarının büyük ölçüde örtüştüğünü gösterir. Yine de kümeler tamamen aynı değildir: sınırda kalan veya birbirine yakın müşteriler yöntemlerin farklı çalışma biçimleri nedeniyle başka gruplara ayrılmış olabilir. Küme numaraları algoritmalarda keyfi olduğundan, karşılaştırma numara eşitliğine göre değil, müşteri çiftlerinin birlikte/ayrı kalmasına göre yapılmıştır.

## Grafik ve çıktı dosyaları

- `outputs/kmeans_grafigi.png`: K-Means kümeleri
- `outputs/hiyerarsik_grafigi.png`: Hiyerarşik kümeleme kümeleri
- `outputs/algoritma_karsilastirma.png`: İki yöntemin yan yana görünümü
- `outputs/kmeans_sonuclari.csv`: K-Means küme etiketleri
- `outputs/hiyerarsik_sonuclari.csv`: Hiyerarşik küme etiketleri
- `outputs/karsilastirma_raporu.md`: Çift bazında sayısal karşılaştırma

Grafiklerde yatay eksen yıllık geliri, dikey eksen harcama puanını gösterir. Renkler algoritmanın atadığı kümeleri temsil eder. Küme numaraları gruplara verilmiş etiketlerdir; tek başına bir sıralama veya başarı derecesi anlamına gelmez.
