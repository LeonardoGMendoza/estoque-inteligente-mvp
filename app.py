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
    /* Importando Fonte Google */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap');
    
    html, body, [class*="css"]  {
        font-family: 'Inter', sans-serif;
    }
    
    /* Customização de Métricas (Cards) */
    div[data-testid="stMetricValue"] {
        font-size: 2.5rem;
        font-weight: 800;
        color: #1E3A8A; /* Azul Escuro Elegante */
    }
    
    /* Botões Primários com Gradiente */
    div.stButton > button:first-child {
        background: linear-gradient(90deg, #2563EB 0%, #10B981 100%);
        color: white;
        border: none;
        border-radius: 8px;
        padding: 0.75rem 1.5rem;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    
    div.stButton > button:first-child:hover {
        transform: translateY(-2px);
        box-shadow: 0 10px 15px -3px rgba(37, 99, 235, 0.4);
    }
    
    /* Divisores customizados */
    hr {
        margin: 2em 0;
        border: 0;
        height: 1px;
        background-image: linear-gradient(to right, rgba(0, 0, 0, 0), rgba(37, 99, 235, 0.75), rgba(0, 0, 0, 0));
    }
</style>
""", unsafe_allow_html=True)

# Inicializando Variáveis de Sessão
if 'public_key' not in st.session_state:
    st.session_state.public_key = None
if 'secret_key' not in st.session_state:
    st.session_state.secret_key = None
if 'balance' not in st.session_state:
    st.session_state.balance = 0.0

# Cabeçalho Principal
col_logo, col_title = st.columns([1, 15])
with col_logo:
    st.image("https://cryptologos.cc/logos/stellar-xlm-logo.png", width=60) # Placeholder logo
with col_title:
    st.title("Estoque Inteligente & Financiamento DeFi")
st.markdown("Antecipe rupturas de estoque com **IA** e destrave capital de giro via contratos **RWA na Stellar**.")

st.divider()

# --- SIDEBAR (Controle) ---
st.sidebar.header("⚙️ Configurações do Negócio")
product_name = st.sidebar.text_input("Nome do Produto", value="Sacos de Café (50kg)")
current_inventory = st.sidebar.number_input("Estoque Atual (Unidades)", min_value=0, value=30, step=1)
price_per_unit = st.sidebar.number_input("Valor de Custo por Unidade (R$)", min_value=1.0, value=150.0, step=10.0)

st.sidebar.divider()
st.sidebar.header("💳 Carteira Web3")
if st.session_state.public_key is None:
    st.sidebar.info("Conecte-se para acessar crédito descentralizado.")
    if st.sidebar.button("Gerar Carteira Stellar"):
        with st.spinner("Gerando chaves na Blockchain..."):
            pub, sec = create_stellar_wallet()
            st.session_state.public_key = pub
            st.session_state.secret_key = sec
        with st.spinner("Aportando fundos via Testnet..."):
            if fund_wallet_with_friendbot(pub):
                st.session_state.balance = get_wallet_balance(pub)
                st.sidebar.success("Carteira conectada!")
                st.rerun()
else:
    st.sidebar.success("Conectado à Testnet")
    st.sidebar.code(f"{st.session_state.public_key[:8]}...{st.session_state.public_key[-8:]}")
    st.sidebar.metric(label="Saldo Atual (XLM / USDC)", value=f"{st.session_state.balance:,.2f}")

# --- MAIN DASHBOARD ---
df_sales = get_mock_sales_data()
days_remaining, predicted_date, avg_sales = calculate_inventory_forecast(current_inventory, df_sales)

# Métricas de Risco
st.subheader(f"📊 Análise de Risco: {product_name}")
col1, col2, col3 = st.columns(3)
with col1:
    st.metric(label="Estoque Físico", value=f"{current_inventory} un.", delta=f"-{avg_sales:.1f}/dia")
with col2:
    color = "inverse" if days_remaining <= 5 else "normal"
    alert_text = "🚨 ALERTA DE RUPTURA" if days_remaining <= 5 else "Estável"
    st.metric(label="Tempo Restante", value=f"{days_remaining} dias", delta=alert_text, delta_color=color)
with col3:
    st.metric(label="Data Estimada do Fim", value=predicted_date.strftime("%d/%m/%Y"))

# Gráfico Premium
st.markdown("<br>", unsafe_allow_html=True)
chart = alt.Chart(df_sales).mark_area(
    line={'color':'#2563EB'},
    color=alt.Gradient(
        gradient='linear',
        stops=[alt.GradientStop(color='#2563EB', offset=0),
               alt.GradientStop(color='rgba(255,255,255,0)', offset=1)],
        x1=1, x2=1, y1=1, y2=0
    )
).encode(
    x=alt.X('Data_Str', title="Data (Últimos 90 dias)", sort=None),
    y=alt.Y('Vendas', title="Unidades Vendidas"),
    tooltip=['Data_Str', 'Vendas']
).properties(height=300)
st.altair_chart(chart, use_container_width=True)

st.divider()

# --- LÓGICA DEFI (LTV) ---
st.subheader("⛓️ Mercado de Crédito (RWA)")
total_value = current_inventory * price_per_unit
ltv_percentage = 0.70  # O sistema empresta até 70% do valor do estoque
max_loan = total_value * ltv_percentage

col_defi1, col_defi2 = st.columns([2, 1])

with col_defi1:
    st.markdown(f"Ao invés de deixar seu capital congelado na prateleira, você pode **tokenizar** seu estoque de *{product_name}* na rede Stellar e usá-lo como garantia para obter liquidez imediata.")
    st.markdown(f"**Garantia Física (Collateral):** {current_inventory} unidades x R$ {price_per_unit:.2f} = **R$ {total_value:,.2f}**")
    st.markdown(f"**LTV (Loan-to-Value) Permitido:** 70%")
    st.info(f"💰 **Limite de Crédito Pré-Aprovado:** R$ {max_loan:,.2f} (liquidado em USDC)")

with col_defi2:
    st.markdown("<br><br>", unsafe_allow_html=True)
    if st.session_state.public_key is None:
        st.warning("Conecte a carteira para solicitar.")
    else:
        if days_remaining <= 10:
            if st.button("🚀 Emitir Contrato Soroban & Sacar Crédito", use_container_width=True):
                with st.spinner(f"Travando garantia e liberando {max_loan} USDC na rede Stellar..."):
                    success = simulate_microcredit_loan(st.session_state.public_key, max_loan)
                    if success:
                        st.balloons()
                        st.session_state.balance += max_loan
                        st.rerun()
        else:
            st.success("Estoque com giro saudável. Crédito emergencial bloqueado.")


