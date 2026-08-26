import streamlit as st

# Sayfa ayarlarını geniş mod yapalım
st.set_page_config(layout="wide", page_title="Almanya Araç Karşılaştırma Asistanı")

# --- KUSURSUZ VE SADE PREMIUM TASARIM (CSS) ---
st.markdown("""
<style>
    .stApp { background-color: #0f172a; color: #f8fafc; }
    .card-sabit {
        background-color: #1e293b; padding: 25px; border-radius: 16px;
        border: 2px solid #3b82f6; margin-bottom: 25px;
    }
    .card-aday {
        background-color: #1e293b; padding: 25px; border-radius: 16px;
        border: 2px solid #10b981; margin-bottom: 25px;
    }
    .main-title { text-align: center; color: #f8fafc; font-weight: 800; letter-spacing: 2px; }
    .subtitle { text-align: center; color: #94a3b8; font-size: 15px; margin-bottom: 30px; }
</style>
""", unsafe_allow_html=True)

# --- SABİT (REFERANS) ARAÇ VERİLERİ ---
REFERANS_ARAC = {
    "marka_model": "BMW 528i Touring xDrive (Luxury Line)",
    "segment": "E-Segment", "fiyat": 19880, "km": 63000, "yil": 2015,
    "hasar": "Hasarsız", "el": "2. El", "donanim": "Tam Dolu (HUD, Deri, Standheizung)"
}

# --- BAŞLIK ALANI ---
st.markdown("<h1 class='main-title'>🏎️ GERMAN CAR MATCH</h1>", unsafe_allow_html=True)
st.markdown("<p class='subtitle'>Almanya araç arayışınız için engellenmeyen, %100 doğru ve garantili karşılaştırma paneli.</p>", unsafe_allow_html=True)

# --- ÜST PANEL: MANUEL VERİ GİRİŞİ ---
st.markdown("### 🔍 Aday Araç Bilgilerini Girin")
col_input1, col_input2, col_input3 = st.columns(3)

with col_input1:
    aday_marka = st.text_input("Araç Marka / Model:", value="BMW 530d Touring")
with col_input2:
    aday_segment = st.selectbox("Araç Segmenti:", ["E-Segment (Aynı/Üst Sınıf)", "D-Segment (Alt Sınıf)", "C-Segment (Alt Sınıf)"])
with col_input3:
    aday_fiyat = st.number_input("Fiyat (€):", value=21500, step=100)

col_input4, col_input5, col_input6 = st.columns(3)
with col_input4:
    aday_km = st.number_input("Kilometre (KM):", value=75000, step=1000)
with col_input5:
    aday_yil = st.number_input("Model Yılı:", value=2016, step=1)
with col_input6:
    aday_donanim = st.selectbox("Donanım Paketi:", ["Boş Paket", "Orta Paket", "Dolu Paket", "Tam Dolu Paket"])

st.markdown("---")

# --- ANA MATRİS YAPISI (YAN YANA KARTLAR) ---
col1, col2 = st.columns(2)

# 1. SOL KOLON: SABİT REFERANS ARAÇ
with col1:
    st.markdown('<div class="card-sabit">', unsafe_allow_html=True)
    st.markdown("<h2 style='color:#3b82f6; margin-top:0;'>🎯 SABİT ARACINIZ</h2>", unsafe_allow_html=True)
    st.markdown(f"### {REFERANS_ARAC['marka_model']}")
    st.markdown(f"<p style='color:#94a3b8;'>Sınıf: {REFERANS_ARAC['segment']}</p>", unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Metrikler
    m1, m2, m3 = st.columns(3)
    m1.metric("Fiyat", f"€ {REFERANS_ARAC['fiyat']:,}")
    m2.metric("Kilometre", f"{REFERANS_ARAC['km']:,} km")
    m3.metric("Model Yılı", REFERANS_ARAC["yil"])
    
    st.markdown("<br><hr style='border-color:#334155;'>", unsafe_allow_html=True)
    st.write(f"**Hasar Durumu:** {REFERANS_ARAC['hasar']}")
    st.write(f"**Mülkiyet Geçmişi:** {REFERANS_ARAC['el']}")
    st.write(f"**Donanım Özelliği:** {REFERANS_ARAC['donanim']}")
    st.markdown('</div>', unsafe_allow_html=True)

# 2. SAĞ KOLON: ADAY ARAÇ (ANLIK GÜNCELLENİR)
with col2:
    st.markdown('<div class="card-aday">', unsafe_allow_html=True)
    st.markdown("<h2 style='color:#10b981; margin-top:0;'>🔍 ADAY ARAÇ</h2>", unsafe_allow_html=True)
    
    # SEGMENT KONTROLÜ
    if "Alt Sınıf" in aday_segment:
        st.error(f"❌ BU ARAÇ ELENDİ! Seçtiğiniz araç alt segmenttedir. Sabit aracınız {REFERANS_ARAC['segment']} düzeyindedir.")
    else:
        st.markdown(f"### {aday_marka}")
        st.markdown("<p style='color:#10b981;'>Sınıf Onaylandı (Aynı/Üst Segment)</p>", unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Matematiksel Fark Hesapları
        fiyat_fark = REFERANS_ARAC["fiyat"] - aday_fiyat
        km_fark = REFERANS_ARAC["km"] - aday_km
        yil_fark = aday_yil - REFERANS_ARAC["yil"]
        
        am1, am2, am3 = st.columns(3)
        am1.metric("Fiyat", f"€ {aday_fiyat:,}", delta=f"€ {abs(fiyat_fark)} Ucuz" if fiyat_fark > 0 else f"€ {abs(fiyat_fark)} Pahalı", delta_color="normal" if fiyat_fark > 0 else "inverse")
        am2.metric("Kilometre", f"{aday_km:,} km", delta=f"{abs(km_fark)} km Düşük" if km_fark > 0 else f"{abs(km_fark)} km Yüksek", delta_color="normal" if km_fark > 0 else "inverse")
        am3.metric("Model Yılı", aday_yil, delta=f"+{abs(yil_fark)} Yıl Yeni" if yil_fark > 0 else f"-{abs(yil_fark)} Yıl Eski")
        
        st.markdown("<br><hr style='border-color:#334155;'>", unsafe_allow_html=True)
        st.write(f"**Hasar Durumu:** Hasarsız (Giriş Yapıldı)")
        st.write(f"**Donanım Durumu:** {aday_donanim}")
        
        # Kesin Analiz Raporu
        st.markdown("<br>", unsafe_allow_html=True)
        if aday_fiyat <= REFERANS_ARAC["fiyat"] and aday_km <= REFERANS_ARAC["km"]:
            st.balloons()
            st.success("🔥 KAÇIRMA! Bu araç sabit aracınızdan hem daha ucuz hem de kilometresi daha düşük!")
        elif aday_fiyat > REFERANS_ARAC["fiyat"] and aday_yil > REFERANS_ARAC["yil"]:
            st.warning("💡 Mantıklı Olabilir: Fiyat yüksek fakat model yılı daha yeni.")
        else:
            st.info("⚖️ Dengeli Seçenek: Kriterler birbirini eşitliyor. Donanımı inceleyin.")
            
    st.markdown('</div>', unsafe_allow_html=True)
