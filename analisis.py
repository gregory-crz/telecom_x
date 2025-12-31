import pandas as pd
import numpy as np
import requests
import matplotlib.pyplot as plt
import seaborn as sns

# Configuración visual
pd.set_option('display.max_columns', None)
pd.set_option('display.width', 1000)
sns.set(style="whitegrid")

url_api = 'https://raw.githubusercontent.com/ingridcristh/challenge2-data-science-LATAM/main/TelecomX_Data.json'

print("INICIANDO PROCESO ETL (Extracción, Transformación y Carga)...")

try:
    # --- 1. EXTRACCIÓN ---
    print("⏳ Descargando datos desde la API...")
    response = requests.get(url_api)
    data = response.json()

    # Aplanar el JSON
    df_telecom = pd.json_normalize(data)

    # Renombrar columnas dinámicamente (quita prefijos como 'account.')
    df_telecom.columns = [col.split('.')[-1] for col in df_telecom.columns]

except Exception as e:
    print(f"❌ Error crítico en la descarga: {e}")
    exit()

# --- 2. TRANSFORMACIÓN Y LIMPIEZA ---

# Convertir 'Total' a numérico
if 'Total' in df_telecom.columns:
    df_telecom['Total'] = pd.to_numeric(df_telecom['Total'], errors='coerce')

# Eliminar nulos, duplicados e IDs
df_telecom.dropna(inplace=True)
df_telecom.drop_duplicates(inplace=True)
if 'customerID' in df_telecom.columns:
    df_telecom.drop(columns=['customerID'], inplace=True)

# Traducción de columnas
mapa_cols = {
    'gender': 'Genero', 'SeniorCitizen': 'Adulto_Mayor', 'Partner': 'Pareja',
    'Dependents': 'Dependientes', 'tenure': 'Meses_Cliente', 'PhoneService': 'Servicio_Tel',
    'MultipleLines': 'Multi_Lineas', 'InternetService': 'Servicio_Internet',
    'OnlineSecurity': 'Seguridad_Online', 'OnlineBackup': 'Backup_Online',
    'DeviceProtection': 'Proteccion_Disp', 'TechSupport': 'Soporte_Tec',
    'StreamingTV': 'Streaming_TV', 'StreamingMovies': 'Streaming_Pelis',
    'Contract': 'Contrato', 'PaperlessBilling': 'Factura_Digital',
    'PaymentMethod': 'Metodo_Pago', 'Monthly': 'Cargos_Mensuales',
    'Total': 'Cargos_Totales', 'Churn': 'Evasion'
}
df_telecom.rename(columns=mapa_cols, inplace=True)

# Convertir Target (Evasión) a numérico
if 'Evasion' in df_telecom.columns:
    df_telecom['Evasion'] = df_telecom['Evasion'].map({'Yes': 1, 'No': 0})

# --- NUEVO REQUISITO: Columna Cuentas Diarias ---
df_telecom['Cuentas_Diarias'] = df_telecom['Cargos_Mensuales'] / 30
print("✅ Columna 'Cuentas_Diarias' creada.")

print(f"✅ Limpieza completada. Dataset final: {df_telecom.shape}")

# --- 3. ANÁLISIS DESCRIPTIVO ---
print("\n📊 --- ESTADÍSTICAS GENERALES ---")
print(df_telecom.describe().round(2))

# --- 4. VISUALIZACIÓN (EDA) ---
print("\n🎨 Generando gráficos... (Se abrirán en ventanas nuevas)")

# Gráfico 1: Distribución de Evasión (Pie Chart)
plt.figure(figsize=(6, 6))
counts = df_telecom['Evasion'].value_counts()
plt.pie(counts, labels=['Retenido', 'Fuga'],
        autopct='%1.1f%%', colors=['#4CAF50', '#F44336'])
plt.title('Porcentaje de Evasión de Clientes')
plt.show()

# Gráfico 2: Evasión por Tipo de Contrato
plt.figure(figsize=(8, 5))
sns.countplot(x='Contrato', hue='Evasion', data=df_telecom, palette='viridis')
plt.title('Evasión según el Tipo de Contrato')
plt.show()

# Gráfico 3: Distribución de Cargos Mensuales (Histograma)
plt.figure(figsize=(8, 5))
sns.histplot(data=df_telecom, x='Cargos_Mensuales',
             hue='Evasion', multiple="stack", palette='coolwarm')
plt.title('Distribución de Cargos Mensuales vs Evasión')
plt.show()

# --- 5. CARGA (Guardar) ---
df_telecom.to_csv('telecom_final.csv', index=False)
print("\n💾 Archivo 'telecom_final.csv' guardado")
