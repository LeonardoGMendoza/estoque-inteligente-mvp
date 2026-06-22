import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def get_mock_sales_data():
    """Gera dados fictícios de vendas para os últimos 90 dias."""
    today = datetime.now()
    dates = [today - timedelta(days=x) for x in range(90)]
    dates.reverse()

    # Criar uma tendência de vendas com um pouco de ruído e sazonalidade
    np.random.seed(42)
    base_sales = 5 # Média de 5 unidades vendidas por dia
    trend = np.linspace(0, 2, 90) # Tendência leve de alta nas vendas
    seasonality = np.sin(np.linspace(0, 3 * np.pi, 90)) * 2 # Flutuação
    noise = np.random.normal(0, 1.5, 90) # Ruído aleatório (dias muito bons ou ruins)

    # Vendas não podem ser negativas, arredondamos para inteiros
    sales = np.maximum(0, np.round(base_sales + trend + seasonality + noise))
    
    df = pd.DataFrame({
        'Data': dates,
        'Vendas': sales
    })
    # Formata a data apenas com dia e mês para o gráfico ficar mais limpo
    df['Data_Str'] = df['Data'].dt.strftime('%d/%m') 
    return df

def calculate_inventory_forecast(current_inventory, df):
    """Calcula quantos dias o estoque vai durar baseado na média recente."""
    # Pega a média de vendas dos últimos 7 dias
    avg_sales_last_7_days = df['Vendas'].tail(7).mean()
    if avg_sales_last_7_days <= 0:
        avg_sales_last_7_days = 1 # Previne divisão por zero
    
    # Previsão: Estoque / Velocidade de Vendas
    days_remaining = int(current_inventory / avg_sales_last_7_days)
    predicted_depletion_date = datetime.now() + timedelta(days=days_remaining)
    
    return days_remaining, predicted_depletion_date, avg_sales_last_7_days
