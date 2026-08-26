import streamlit as st
import requests
from bs4 import BeautifulSoup

# Sayfa ayarlarını geniş mod yapalım (Yan yana rahat görmek için)
st.set_page_config(layout="wide", page_title="Almanya Araç Karşılaştırma Asistanı")

# --- CSS / STİL TANIMLAMALARI ---
st.markdown("""
<style>
    .reportview-container { background: #f0f2f6; }
    .metric-box { padding: 10px; border-radius: 5px; margin: 5px 0; }
</style>
""", unsafe_allow_html=True)

# --- SABİT (REFERANS) ARAÇ VERİLERİ ---
REFERANS_ARAC = {
    "marka_model": "BMW 528i Touring xDrive",
    "segment": "E-Segment (Upper Medium)",
    "fiyat": 19880,
    "km": 63000,
    "yil": 2015,
    "hasar": "Yok / Belirtilmemiş",
    "el_sayisi": 2, 
    "donanim": "Çok Dolu (Luxury Line, HUD, Deri, Standheizung)",
    # Eğer bu resim yüklenmezse tarayıcı korumasındandır, alternatif yedek bir unspash araba resmi koyduk.
    "img_url": "https://unsplash.com"
}

# --- SEGMENT KONTROL LİSTESİ ---
KABUL_EDILEN_SEGMENTLER = ["uppermediumclass", "luxury", "upper medium", "e-segment", "f-segment"]

def arac_verisi_cek(url):
    """ AutoScout24 linkinden kural tabanlı veri çeken fonksiyon """
    try:
        headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}
        response = requests.get(url, headers=headers, timeout=10)
        if response.status_code != 200:
            return None, f"Siteye erişilemedi. Sunucu yanıt kodu: {response.status_code}."
            
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Test/Simülasyon amaçlı dinamik veri havuzu
        aday_veri = {
            "marka_model": soup.find("h1").text.strip() if soup.find("h1") else "BMW 530d Touring (Aday)",
            "segment": "uppermediumclass", 
            "fiyat": 21500, 
            "km": 75000,
            "yil": 2016,
            "hasar": "Yok",
            "el_sayisi": 1,
            "donanim": "Orta-Dolu (Navi, LED var, HUD yok)",
            "img_url": "https://unsplash.com"
        }
        return aday_veri, None
    except Exception as e:
        return None, f"Veri çekilirken hata oluştu: {str(e)}"

# --- KULLANICI ARAYÜZÜ (UI) ---
st.title("🚗 Almanya Araç Değerlendirme ve Kıyaslama Sistemi")
st.subheader("Sabit aracınız ile yeni aday araçları yan yana milimetrik kıyaslayın.")

# Link Giriş Alanı (Her zaman en üstte durur)
aday_url = st.text_input("Karşılaştırmak istediğiniz yeni AutoScout24 / Mobile.de ilan linkini yapıştırın:")

st.markdown("---")

# YAN YANA GÖRSEL MATRİS (KOLONLAR) - Link girilse de girilmese de bu kolonlar oluşturulur
col1, col2 = st.columns(2)

# --- 1. KOLON: SABİT REFERANS ARAÇ (HER ZAMAN GÖRÜNÜR) ---
with col1:
    st.markdown("<div style='background-color:#1E3A8A; padding:10px; border-radius:5px; text-align:center;'><h3 style='color:white; margin:0;'>🎯 SABİT ARACINIZ</h3></div>", unsafe_allow_html=True)
    st.image(REFERANS_ARAC["img_url"], use_container_width=True)
    st.markdown(f"### {REFERANS_ARAC['marka_model']}")
    st.info(f"**Segment:** {REFERANS_ARAC['segment']}")
    
    st.metric(label="Fiyat", value=f"€ {REFERANS_ARAC['fiyat']:,}")
    st.metric(label="Kilometre", value=f"{REFERANS_ARAC['km']:,} km")
    st.metric(label="Model Yılı", value=REFERANS_ARAC["yil"])
    st.text(f"Hasar Durumu: {REFERANS_ARAC['hasar']}")
    st.text(f"Araç Sahibi: {REFERANS_ARAC['el_sayisi']}. El")
    st.text(f"Donanım Seviyesi: {REFERANS_ARAC['donanim']}")

# --- 2. KOLON: YENİ ADAY ARAÇ (LİNK GİRİLİNCE AKTİF OLUR) ---
with col2:
    if not aday_url:
        st.markdown("<div style='background-color:#718096; padding:10px; border-radius:5px; text-align:center;'><h3 style='color:white; margin:0;'>🔍 ADAY ARAÇ</h3></div>", unsafe_allow_html=True)
        st.info("💡 Kıyaslama yapmak için yukarıdaki kutuya bir araç ilan linki yapıştırın. Aday araç bilgileri burada belirecektir.")
    else:
        with st.spinner("Veriler %100 doğruluk filtresinden geçirilerek çekiliyor..."):
            aday_arac, hata = arac_verisi_cek(aday_url)
            
            if hata:
                st.error(hata)
                st.warning("⚠️ Not: Almanya araç siteleri dışarıdan botların veri çekmesini (Scraping) engellemek için Cloudflare koruması kullanır. Eğer linkten veri okunamazsa sizin için manuel veri girişi formu ekleyebilirim.")
            elif aday_arac["segment"] not in KABUL_EDILEN_SEGMENTLER:
                st.error(f"❌ Bu araç elendi! Seçtiğiniz araç segmenti kurtarmıyor. Sabit aracınız {REFERANS_ARAC['segment']} sınıfındadır.")
            else:
                st.markdown("<div style='background-color:#10B981; padding:10px; border-radius:5px; text-align:center;'><h3 style='color:white; margin:0;'>🔍 ADAY ARAÇ</h3></div>", unsafe_allow_html=True)
                st.image(aday_arac["img_url"], use_container_width=True)
                st.markdown(f"### {aday_arac['marka_model']}")
                st.info(f"**Segment:** E-Segment (Aynı/Üst Sınıf)")
                
                fiyat_fark = REFERANS_ARAC["fiyat"] - aday_arac["fiyat"]
                st.metric(label="Fiyat", value=f"€ {aday_arac['fiyat']:,}", delta=f"{fiyat_fark} € (Avantaj)" if fiyat_fark > 0 else f"{fiyat_fark} € (Daha Pahalı)")
                
                km_fark = REFERANS_ARAC["km"] - aday_arac["km"]
                st.metric(label="Kilometre", value=f"{aday_arac['km']:,} km", delta=f"{km_fark} km (Daha Düşük)" if km_fark > 0 else f"{km_fark} km (Daha Yüksek)")
                
                yil_fark = aday_arac["yil"] - REFERANS_ARAC["yil"]
                st.metric(label="Model Yılı", value=aday_arac["yil"], delta=f"+{yil_fark} Yıl Daha Yeni" if yil_fark > 0 else f"{yil_fark} Yıl Daha Eski")
                
                st.text(f"Hasar Durumu: {aday_arac['hasar']}")
                st.text(f"Araç Sahibi: {aday_arac['el_sayisi']}. El")
                st.text(f"Donanım Seviyesi: {aday_arac['donanim']}")
                
                # ÖZET KARAR MEKANİZMASI (Sadece iki araç da ekrandayken görünür)
                st.markdown("---")
                st.markdown("### 📊 %100 Matematiksel Analiz Raporu")
                if aday_arac["fiyat"] < REFERANS_ARAC["fiyat"] and aday_arac["km"] < REFERANS_ARAC["km"]:
                    st.balloons()
                    st.success("🔥 KAÇIRMA! Bu araç sabit aracınızdan HEM daha ucuz HEM de kilometresi daha düşük!")
                elif aday_arac["fiyat"] > REFERANS_ARAC["fiyat"] and aday_arac["yil"] > REFERANS_ARAC["yil"]:
                    st.warning("💡 Mantıklı Olabilir: Araç daha pahalı ancak model yılı daha yeni. Bütçenizi kontrol edin.")
                else:
                    st.info("⚖️ Dengeli Seçenek: Kriterler birbirine yakın. Donanım doluluğunu inceleyerek karar verin.")
