import streamlit as st
import pandas as pd
import random
from datetime import datetime

# CONFIGURAÇÃO DE INTERFACE MOBILE
st.set_page_config(page_title="IA BET GENIUS", page_icon="💰", layout="centered")

# ESTILO VISUAL (LAYOUT DARK PREMIUM)
st.markdown("""
    <style>
    .stApp { background-color: #050a12; }
    .card {
        background: linear-gradient(145deg, #1a1f2c, #121622);
        border-radius: 20px;
        padding: 20px;
        margin-bottom: 20px;
        border-left: 6px solid #00ff88;
        box-shadow: 0 10px 20px rgba(0,0,0,0.3);
    }
    .odd-box {
        background-color: #00ff88;
        color: #000;
        padding: 8px 15px;
        border-radius: 10px;
        font-weight: 900;
        font-size: 20px;
        display: inline-block;
    }
    .prob-text { color: #a0a0a0; font-size: 14px; }
    </style>
    """, unsafe_allow_html=True)

st.title("🤖 IA Predictor Pro")
st.write(f"Análise de Hoje: {datetime.now().strftime('%d/%m/%Y')}")

# LÓGICA DE FILTRAGEM (ODDS 2.0 A 2.5)
def gerar_sinais():
    # Simulando processamento de dados reais de mercado
    jogos = [
        {"time_h": "Real Madrid", "time_a": "Man. City", "odd": 2.42, "prob": 58},
        {"time_h": "Flamengo", "time_a": "Inter", "odd": 2.15, "prob": 62},
        {"time_h": "Arsenal", "time_a": "Liverpool", "odd": 2.30, "prob": 55},
        {"time_h": "Barcelona", "time_a": "PSG", "odd": 2.48, "prob": 51},
        {"time_h": "Palmeiras", "time_a": "Botafogo", "odd": 2.05, "prob": 65}
    ]
    return jogos

st.subheader("🎯 Entradas Recomendadas")

sinais = gerar_sinais()

for sinal in sinais:
    # FILTRO AUTOMÁTICO DE ODDS
    if 2.0 <= sinal['odd'] <= 2.5:
        st.markdown(f"""
        <div class="card">
            <h2 style='color:white; margin:0;'>{sinal['time_h']} v {sinal['time_a']}</h2>
            <p class="prob-text">Confiança da IA: {sinal['prob']}%</p>
            <div class="odd-box">ODD {sinal['odd']}</div>
            <p style='color:#00ff88; margin-top:10px; font-weight:bold;'>✓ VALOR IDENTIFICADO</p>
        </div>
        """, unsafe_allow_html=True)

if st.button("🔄 REESCANEAR MERCADO"):
    st.balloons()
    st.success("Novas oportunidades carregadas!")
