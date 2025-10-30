import streamlit as st
import os
from utils.preprocess import extract_features
from utils.predict import predict_voice

# 🎨 Konfigurasi halaman
st.set_page_config(
    page_title="🎤 Voice Identification App",
    page_icon="🎧",
    layout="centered"
)

# 🌈 Custom CSS
st.markdown("""
    <style>
        .main {
            background: linear-gradient(135deg, #f7f9fc 0%, #e3f2fd 100%);
            color: #2c3e50;
        }
        .stButton>button {
            background-color: #4a90e2;
            color: white;
            border-radius: 12px;
            padding: 0.6em 1.2em;
            font-size: 16px;
            font-weight: bold;
            transition: 0.3s;
        }
        .stButton>button:hover {
            background-color: #357ABD;
            transform: scale(1.05);
        }
        .title {
            text-align: center;
            font-size: 2.2em;
            font-weight: bold;
            color: #1f4e79;
        }
        .subtext {
            text-align: center;
            color: #555;
            font-size: 1.1em;
            margin-bottom: 1.5em;
        }
        .result-card {
            background-color: #ffffffaa;
            border-radius: 15px;
            padding: 20px;
            box-shadow: 0 4px 20px rgba(0,0,0,0.1);
            text-align: center;
            margin-top: 25px;
        }
    </style>
""", unsafe_allow_html=True)

# 🧠 Header
st.markdown('<div class="title">🎤 Voice Identification App</div>', unsafe_allow_html=True)
st.markdown('<div class="subtext">Unggah file audio (.wav) dan biarkan sistem mengenali suara Anda</div>', unsafe_allow_html=True)

# 📁 Upload file
uploaded_file = st.file_uploader("🎵 Pilih file audio (.wav):", type=["wav"], label_visibility="collapsed")

if uploaded_file is not None:
    with open("temp.wav", "wb") as f:
        f.write(uploaded_file.getbuffer())

    st.audio(uploaded_file, format="audio/wav")

    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("🔍 Identifikasi Suara", use_container_width=True):
            with st.spinner("Sedang menganalisis suara... 🎧"):
                features = extract_features("temp.wav")

                if features is not None:
                    pred_class, confidence = predict_voice(features)
                    if pred_class:
                        st.markdown("""
                        <div class="result-card">
                            <h3>✅ Hasil Prediksi</h3>
                            <h2 style="color:#2c3e50;">🎙️ {}</h2>
                            <p style="font-size:1.2em;">Tingkat Kepercayaan: <b>{:.2f}%</b></p>
                        </div>
                        """.format(pred_class, confidence), unsafe_allow_html=True)
                    else:
                        st.error("⚠️ Gagal melakukan prediksi.")
                else:
                    st.error("🚫 Gagal mengekstraksi fitur dari audio.")
else:
    st.info("💡 Silakan unggah file audio terlebih dahulu untuk memulai identifikasi.")
