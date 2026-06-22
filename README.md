# 📦 Estoque Inteligente & Financiamento Web3

O **Estoque Inteligente** é uma solução Web3 focada em empoderar microempreendedores e pequenos lojistas da América Latina. Nós unimos o poder preditivo da **Ciência de Dados** com a eficiência financeira da **Rede Stellar** para resolver um dos maiores gargalos do pequeno varejo: o fluxo de caixa para reposição de estoque.

Projeto desenvolvido para o **PULSO Hackathon** (NearX & Stellar Development Foundation).

---

## 📸 Screenshots do MVP

*(Adicione suas screenshots aqui depois de tirar o print da tela do Streamlit)*

| Dashboard de Previsão de Estoque | Simulação de Financiamento DeFi |
|:---:|:---:|
| `<img src="caminho/para/imagem1.png" width="400"/>` | `<img src="caminho/para/imagem2.png" width="400"/>` |

---

## 🚨 O Problema
Pequenos comerciantes frequentemente enfrentam dois problemas mortais:
1. **Falta de Previsibilidade:** Não sabem o momento exato em que um produto vai esgotar.
2. **Falta de Liquidez:** Quando precisam repor a mercadoria, estão descapitalizados e não têm acesso fácil a crédito. 

## 💡 A Solução (RWA + AI)
1. **Previsão de Ruptura (Data Science):** Análise do histórico de vendas para calcular em quantos dias o estoque vai zerar, emitindo alertas visuais de risco.
2. **Microcrédito Colateralizado (Stellar Blockchain):** O lojista pode "tokenizar" o restante do seu inventário físico como garantia (*collateral* / RWA) e receber instantaneamente um microcrédito. O sistema utiliza um cálculo dinâmico de **LTV (Loan-to-Value) de 70%** do valor da garantia travada para liberar fundos seguros em USDC.

---

## 🚀 Tecnologias Utilizadas
* **Frontend/Analytics:** Python, Streamlit, Pandas, Altair (Gráficos)
* **Blockchain:** `stellar-sdk` (Integração com Testnet e simulação de contratos Soroban)

## 💻 Como Rodar o Projeto Localmente

1. Clone o repositório:
```bash
git clone https://github.com/LeonardoGMendoza/estoque-inteligente-mvp.git
cd estoque-inteligente-mvp
```

2. Instale as dependências:
```bash
pip install -r requirements.txt
```

3. Execute o painel Streamlit:
```bash
streamlit run app.py
```

4. Acesse `http://localhost:8501` no seu navegador.
