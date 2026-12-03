import pandas as pd
import matplotlib.pyplot as plt

# 1. Cargar datos limpios
df = pd.read_csv(
    "data/online_retail_clean.csv",
    parse_dates=["invoice_date"],
    dtype={"invoice_no": str, "stock_code": str, "customer_id": str}
)

# 2. Filtrar fuera los clientes ANONIMO (no se pueden segmentar clientes sin ID)
df_clientes = df[df["customer_id"] != "ANONIMO"].copy()

# 3. Definir fecha de referencia (1 día después de la última compra registrada)
fecha_referencia = df_clientes["invoice_date"].max() + pd.Timedelta(days=1)

print(f"Filas con cliente identificado: {len(df_clientes)}")
print(f"Clientes únicos a segmentar: {df_clientes['customer_id'].nunique()}")
print(f"Fecha de referencia (corte): {fecha_referencia}")

# 4. Calcular métricas RFM de forma explícita
rfm = df_clientes.groupby("customer_id").agg(
    ultima_compra=("invoice_date", "max"),
    frequency=("invoice_no", "nunique"),
    monetary=("total_amount", "sum")
).reset_index()

# Calcular días transcurridos desde la última compra
rfm["recency"] = (fecha_referencia - rfm["ultima_compra"]).dt.days
rfm["monetary"] = rfm["monetary"].round(2)

# Reordenar columnas dejando solo las métricas RFM
rfm = rfm[["customer_id", "recency", "frequency", "monetary"]]

print("\n=== PRIMEROS 5 CLIENTES (RFM) ===")
print(rfm.head())
print("\n=== RESUMEN ESTADÍSTICO RFM ===")
print(rfm.describe())

# 5. Función reutilizable para puntuar del 1 al 5
def puntuar(serie, inverso=False):
    etiquetas = [5, 4, 3, 2, 1] if inverso else [1, 2, 3, 4, 5]
    return pd.qcut(serie.rank(method="first"), q=5, labels=etiquetas).astype(int)

rfm["r_score"] = puntuar(rfm["recency"], inverso=True)
rfm["f_score"] = puntuar(rfm["frequency"])
rfm["m_score"] = puntuar(rfm["monetary"])

# 6. Segmentación usando Early Return
def asignar_segmento(fila):
    r, f, m = fila["r_score"], fila["f_score"], fila["m_score"]
    if r >= 4 and f >= 4 and m >= 4: return "Champions"
    if r >= 3 and f >= 3:             return "Clientes Leales"
    if r >= 4 and f <= 2:             return "Nuevos / Prometedores"
    if r <= 2 and f >= 3:             return "En Riesgo (No perder)"
    if r <= 2 and f <= 2:             return "Hibernando / Perdidos"
    return "Necesitan Atención"

rfm["segmento"] = rfm.apply(asignar_segmento, axis=1)

print("\n=== DISTRIBUCIÓN DE CLIENTES POR SEGMENTO ===")
print(rfm["segmento"].value_counts())

# 7. Resumen financiero por segmento
resumen = rfm.groupby("segmento").agg(
    clientes=("customer_id", "count"),
    recency_prom=("recency", "mean"),
    freq_prom=("frequency", "mean"),
    ingresos_totales=("monetary", "sum")
).round(1).sort_values("ingresos_totales", ascending=False)

resumen["pct_ingresos"] = (resumen["ingresos_totales"] / resumen["ingresos_totales"].sum() * 100).round(1)
print("\n=== IMPACTO FINANCIERO POR SEGMENTO ===")
print(resumen)

# 8. Exportar tabla segmentada
rfm.to_csv("output/rfm_clientes_segmentados.csv", index=False)

# 9. Gráfico limpio para el README
fig, ax = plt.subplots(figsize=(9, 5))
resumen_plot = resumen.sort_values("ingresos_totales", ascending=True)
colores = ["#94A3B8" if s != "Champions" else "#2563EB" for s in resumen_plot.index]

ax.barh(resumen_plot.index, resumen_plot["ingresos_totales"], color=colores)
ax.set_title("Ingresos Totales por Segmento RFM (£)", fontsize=13, fontweight="bold", pad=12)
ax.set_xlabel("Ingresos Totales")
ax.spines[["top", "right"]].set_visible(False)
plt.tight_layout()
plt.savefig("output/segmentos_rfm.png", dpi=150)
print("\n[OK] Exportados: output/rfm_clientes_segmentados.csv y output/segmentos_rfm.png")