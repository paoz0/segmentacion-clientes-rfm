#  Segmentación Estratégica de Clientes (Modelo RFM con Python)

Análisis de **392,692 transacciones identificadas** (**4,338 clientes únicos**) del dataset *Online Retail* mediante el modelo **RFM** (*Recency, Frequency, Monetary*) para identificar clientes de alto valor, riesgo de fuga y oportunidades de retención.

![Ingresos por Segmento RFM](output/segmentos_rfm.png)

##  Hallazgos Clave
| Segmento | Clientes | Recencia Prom. | Frecuencia Prom. | Ingresos Totales (£) | % Ingresos |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Champions** | 942 | 12.5 días | 11.2 | £5,737,952.1 | **64.6%** |
| **Clientes Leales** | 1,000 | 33.3 días | 3.8 | £1,500,694.3 | **16.9%** |
| **En Riesgo (No perder)** | 661 | 150.6 días | 3.4 | £823,912.4 | **9.3%** |
| **Hibernando / Perdidos** | 1,074 | 216.7 días | 1.1 | £523,803.3 | **5.9%** |
| **Necesitan Atención** | 351 | 52.5 días | 1.2 | £158,607.3 | **1.8%** |
| **Nuevos / Prometedores** | 310 | 18.1 días | 1.2 | £142,239.4 | **1.6%** |

##  Recomendaciones de Negocio
1. **Proteger a los 942 Champions (64.6% de ingresos):** Lanzar un programa VIP (envío prioritario, acceso anticipado) en lugar de quemar margen dándoles descuentos genéricos.
2. **Reactivar a los 661 clientes En Riesgo (£823k):** Campaña automatizada de recuperación con incentivo focalizado, ya que compraban con frecuencia (3.4 veces) pero llevan ~150 días inactivos.
3. **Optimizar presupuesto en Hibernando:** Reducir inversión de pauta pagada en este grupo (24.7% de la base, pero solo 5.9% del ingreso).

##  Cómo Ejecutarlo
1. Crear entorno e instalar dependencias:
   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```
2. Colocar `online_retail_clean.csv` en `data/` y ejecutar:
   ```powershell
   python src/rfm_analisis.py
   ```