import streamlit as st
import pandas as pd
import altair as alt
from data_generator import get_mock_sales_data, calculate_inventory_forecast
from stellar_integration import create_stellar_wallet, fund_wallet_with_friendbot, get_wallet_balance, simulate_microcredit_loan

# Configuração da Página
st.set_page_config(page_title="Estoque Inteligente", page_icon="📦", layout="wide")

# CSS Customizado para efeito "Premium"
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap');
    html, body, [class*="css"]  { font-family: 'Inter', sans-serif; }
    div[data-testid="stMetricValue"] { font-size: 2.5rem; font-weight: 800; color: #1E3A8A; }
    div.stButton > button:first-child {
        background: linear-gradient(90deg, #2563EB 0%, #10B981 100%);
        color: white; border: none; border-radius: 8px; padding: 0.75rem 1.5rem; font-weight: 600; transition: all 0.3s ease;
    }
    div.stButton > button:first-child:hover { transform: translateY(-2px); box-shadow: 0 10px 15px -3px rgba(37, 99, 235, 0.4); }
    hr { margin: 2em 0; border: 0; height: 1px; background-image: linear-gradient(to right, rgba(0,0,0,0), rgba(37,99,235,0.75), rgba(0,0,0,0)); }
</style>
""", unsafe_allow_html=True)

# Language Dictionary
translations = {
    "PT": {
        "title": "Estoque Inteligente & Financiamento DeFi",
        "subtitle": "Antecipe rupturas de estoque com **IA** e destrave capital de giro via contratos **RWA na Stellar**.",
        "config_header": "⚙️ Configurações do Negócio",
        "prod_name": "Nome do Produto",
        "prod_default": "Sacos de Café (50kg)",
        "curr_inv": "Estoque Atual (Unidades)",
        "price_unit": "Valor de Custo por Unidade",
        "wallet_header": "💳 Carteira Web3",
        "wallet_info": "Conecte-se para acessar crédito descentralizado.",
        "btn_generate": "Gerar Carteira Stellar",
        "generating": "Gerando chaves na Blockchain...",
        "funding": "Aportando fundos via Testnet...",
        "connected": "Conectado à Testnet",
        "balance": "Saldo Atual (XLM / USDC)",
        "risk_analysis": "📊 Análise de Risco",
        "phys_stock": "Estoque Físico",
        "time_rem": "Tempo Restante",
        "est_date": "Data Estimada do Fim",
        "alert_crit": "🚨 ALERTA DE RUPTURA",
        "alert_stab": "Estável",
        "chart_title": "Data (Últimos 90 dias)",
        "chart_y": "Unidades Vendidas",
        "defi_header": "⛓️ Mercado de Crédito (RWA)",
        "defi_desc": "Ao invés de deixar seu capital congelado na prateleira, você pode **tokenizar** seu estoque de *{prod}* na rede Stellar e usá-lo como garantia para obter liquidez imediata.",
        "collateral": "**Garantia Física (Collateral):** {inv} unidades x {cur} {price} = **{cur} {total}**",
        "ltv": "**LTV (Loan-to-Value) Permitido:** 70%",
        "limit": "💰 **Limite de Crédito Pré-Aprovado:** {cur} {loan} (liquidado em USDC)",
        "warn_connect": "Conecte a carteira para solicitar.",
        "btn_credit": "🚀 Emitir Contrato Soroban & Sacar Crédito",
        "spin_credit": "Travando garantia e liberando {loan} USDC na rede Stellar...",
        "success_credit": "Estoque com giro saudável. Crédito emergencial bloqueado.",
        "currency": "R$"
    },
    "ES": {
        "title": "Inventario Inteligente & Financiación DeFi",
        "subtitle": "Anticipe quiebres de stock con **IA** y libere capital de trabajo vía contratos **RWA en Stellar**.",
        "config_header": "⚙️ Configuración del Negocio",
        "prod_name": "Nombre del Producto",
        "prod_default": "Sacos de Café (50kg)",
        "curr_inv": "Inventario Actual (Unidades)",
        "price_unit": "Valor de Costo por Unidad",
        "wallet_header": "💳 Billetera Web3",
        "wallet_info": "Conéctese para acceder a crédito descentralizado.",
        "btn_generate": "Generar Billetera Stellar",
        "generating": "Generando claves en la Blockchain...",
        "funding": "Aportando fondos vía Testnet...",
        "connected": "Conectado a Testnet",
        "balance": "Saldo Actual (XLM / USDC)",
        "risk_analysis": "📊 Análisis de Riesgo",
        "phys_stock": "Stock Físico",
        "time_rem": "Tiempo Restante",
        "est_date": "Fecha Estimada de Fin",
        "alert_crit": "🚨 ALERTA DE QUIEBRE",
        "alert_stab": "Estable",
        "chart_title": "Fecha (Últimos 90 días)",
        "chart_y": "Unidades Vendidas",
        "defi_header": "⛓️ Mercado de Crédito (RWA)",
        "defi_desc": "En lugar de dejar su capital congelado, puede **tokenizar** su stock de *{prod}* en la red Stellar y usarlo como garantía para obtener liquidez inmediata.",
        "collateral": "**Garantía Física (Collateral):** {inv} unidades x {cur} {price} = **{cur} {total}**",
        "ltv": "**LTV (Loan-to-Value) Permitido:** 70%",
        "limit": "💰 **Límite de Crédito Preaprobado:** {cur} {loan} (liquidado en USDC)",
        "warn_connect": "Conecte la billetera para solicitar.",
        "btn_credit": "🚀 Emitir Contrato Soroban & Retirar Crédito",
        "spin_credit": "Bloqueando garantía y liberando {loan} USDC en la red Stellar...",
        "success_credit": "Inventario con rotación saludable. Crédito de emergencia bloqueado.",
        "currency": "US$"
    },
    "EN": {
        "title": "Smart Inventory & DeFi Financing",
        "subtitle": "Anticipate stockouts with **AI** and unlock working capital via **RWA contracts on Stellar**.",
        "config_header": "⚙️ Business Settings",
        "prod_name": "Product Name",
        "prod_default": "Coffee Bags (50kg)",
        "curr_inv": "Current Inventory (Units)",
        "price_unit": "Cost Value per Unit",
        "wallet_header": "💳 Web3 Wallet",
        "wallet_info": "Connect to access decentralized credit.",
        "btn_generate": "Generate Stellar Wallet",
        "generating": "Generating keys on the Blockchain...",
        "funding": "Funding wallet via Testnet...",
        "connected": "Connected to Testnet",
        "balance": "Current Balance (XLM / USDC)",
        "risk_analysis": "📊 Risk Analysis",
        "phys_stock": "Physical Stock",
        "time_rem": "Time Remaining",
        "est_date": "Estimated End Date",
        "alert_crit": "🚨 STOCKOUT ALERT",
        "alert_stab": "Stable",
        "chart_title": "Date (Last 90 days)",
        "chart_y": "Units Sold",
        "defi_header": "⛓️ Credit Market (RWA)",
        "defi_desc": "Instead of leaving your capital frozen on the shelf, you can **tokenize** your stock of *{prod}* on the Stellar network and use it as collateral for immediate liquidity.",
        "collateral": "**Physical Collateral:** {inv} units x {cur} {price} = **{cur} {total}**",
        "ltv": "**Permitted LTV (Loan-to-Value):** 70%",
        "limit": "💰 **Pre-Approved Credit Limit:** {cur} {loan} (settled in USDC)",
        "warn_connect": "Connect wallet to request credit.",
        "btn_credit": "🚀 Issue Soroban Contract & Withdraw Credit",
        "spin_credit": "Locking collateral and releasing {loan} USDC on the Stellar network...",
        "success_credit": "Inventory has healthy turnover. Emergency credit is locked.",
        "currency": "US$"
    }
}

# Inicializando Variáveis de Sessão
if 'public_key' not in st.session_state: st.session_state.public_key = None
if 'secret_key' not in st.session_state: st.session_state.secret_key = None
if 'balance' not in st.session_state: st.session_state.balance = 0.0

st.sidebar.markdown("### 🌐 Idioma / Language")
lang = st.sidebar.radio("", ["Português (PT)", "Español (ES)", "English (EN)"])
if "PT" in lang:
    t = translations["PT"]
elif "ES" in lang:
    t = translations["ES"]
else:
    t = translations["EN"]

# Cabeçalho Principal
col_logo, col_title = st.columns([1, 15])
with col_logo:
    st.image("https://cryptologos.cc/logos/stellar-xlm-logo.png", width=60)
with col_title:
    st.title(t["title"])
st.markdown(t["subtitle"])

st.divider()

# --- SIDEBAR (Controle) ---
st.sidebar.header(t["config_header"])
product_name = st.sidebar.text_input(t["prod_name"], value=t["prod_default"])
current_inventory = st.sidebar.number_input(t["curr_inv"], min_value=0, value=30, step=1)
price_per_unit = st.sidebar.number_input(f"{t['price_unit']} ({t['currency']})", min_value=1.0, value=150.0 if t["currency"]=="R$" else 30.0, step=10.0)

st.sidebar.divider()
st.sidebar.header(t["wallet_header"])
if st.session_state.public_key is None:
    st.sidebar.info(t["wallet_info"])
    if st.sidebar.button(t["btn_generate"]):
        with st.spinner(t["generating"]):
            pub, sec = create_stellar_wallet()
            st.session_state.public_key = pub
            st.session_state.secret_key = sec
        with st.spinner(t["funding"]):
            if fund_wallet_with_friendbot(pub):
                st.session_state.balance = get_wallet_balance(pub)
                st.rerun()
else:
    st.sidebar.success(t["connected"])
    st.sidebar.code(f"{st.session_state.public_key[:8]}...{st.session_state.public_key[-8:]}")
    st.sidebar.metric(label=t["balance"], value=f"{st.session_state.balance:,.2f}")

# --- MAIN DASHBOARD ---
df_sales = get_mock_sales_data()
days_remaining, predicted_date, avg_sales = calculate_inventory_forecast(current_inventory, df_sales)

st.subheader(f"{t['risk_analysis']}: {product_name}")
col1, col2, col3 = st.columns(3)
with col1:
    st.metric(label=t["phys_stock"], value=f"{current_inventory} un.", delta=f"-{avg_sales:.1f}/dia")
with col2:
    color = "inverse" if days_remaining <= 5 else "normal"
    alert_text = t["alert_crit"] if days_remaining <= 5 else t["alert_stab"]
    st.metric(label=t["time_rem"], value=f"{days_remaining} dias", delta=alert_text, delta_color=color)
with col3:
    st.metric(label=t["est_date"], value=predicted_date.strftime("%d/%m/%Y"))

st.markdown("<br>", unsafe_allow_html=True)
chart = alt.Chart(df_sales).mark_area(
    line={'color':'#2563EB'},
    color=alt.Gradient(gradient='linear', stops=[alt.GradientStop(color='#2563EB', offset=0), alt.GradientStop(color='rgba(255,255,255,0)', offset=1)], x1=1, x2=1, y1=1, y2=0)
).encode(
    x=alt.X('Data_Str', title=t["chart_title"], sort=None),
    y=alt.Y('Vendas', title=t["chart_y"]),
    tooltip=['Data_Str', 'Vendas']
).properties(height=300)
st.altair_chart(chart, use_container_width=True)

st.divider()

# --- LÓGICA DEFI (LTV) ---
st.subheader(t["defi_header"])
total_value = current_inventory * price_per_unit
ltv_percentage = 0.70
max_loan = total_value * ltv_percentage

col_defi1, col_defi2 = st.columns([2, 1])
with col_defi1:
    st.markdown(t["defi_desc"].format(prod=product_name))
    st.markdown(t["collateral"].format(inv=current_inventory, cur=t["currency"], price=f"{price_per_unit:.2f}", total=f"{total_value:,.2f}"))
    st.markdown(t["ltv"])
    st.info(t["limit"].format(cur=t["currency"], loan=f"{max_loan:,.2f}"))

with col_defi2:
    st.markdown("<br><br>", unsafe_allow_html=True)
    if st.session_state.public_key is None:
        st.warning(t["warn_connect"])
    else:
        if days_remaining <= 10:
            if st.button(t["btn_credit"], use_container_width=True):
                with st.spinner(t["spin_credit"].format(loan=f"{max_loan:,.2f}")):
                    success = simulate_microcredit_loan(st.session_state.public_key, max_loan)
                    if success:
                        st.balloons()
                        st.session_state.balance += max_loan
                        st.rerun()
        else:
            st.success(t["success_credit"])



