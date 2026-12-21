"""Projede ortak kullanılan dosya yolları ve veri hazırlama işlemleri."""
from pathlib import Path
import pandas as pd
from sklearn.preprocessing import StandardScaler

# Proje klasörleri ve analiz ayarları
PROJE_KLASORU = Path(__file__).resolve().parents[1]
VERI_DOSYASI = PROJE_KLASORU / "data" / "Mall_Customers.csv"
CIKTI_KLASORU = PROJE_KLASORU / "outputs"
OZELLIKLER = ["Annual Income (k$)", "Spending Score (1-100)"]
KUME_SAYISI = 5

def veriyi_yukle():
    """CSV'yi okur, gerekli sütunları seçer ve eksik satırları çıkarır."""
    if not VERI_DOSYASI.exists():
        raise FileNotFoundError(f"CSV bulunamadı: {VERI_DOSYASI}")
    veri = pd.read_csv(VERI_DOSYASI)
    eksik = [sutun for sutun in OZELLIKLER if sutun not in veri.columns]
    if eksik:
        raise ValueError(f"CSV'de gerekli sütunlar eksik: {eksik}")
    return veri[OZELLIKLER].dropna().reset_index(drop=True)

def veriyi_olceklendir(veri):
    """Kümeleme öncesi özellikleri aynı ölçeğe getirir."""
    return StandardScaler().fit_transform(veri[OZELLIKLER])
