# region IMPORTACIONES_Y_CONFIGURACION
# Motor web que transforma este script en una app interactiva
import streamlit as st

# Librerías estándar de Python (no requieren pip install)
import math
import sqlite3
import io
import unicodedata

# Librerías Core (Sílabo PO-IC-02 y Proyecto)
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import plotly.graph_objects as go
from scipy.spatial import ConvexHull
import sympy as sp
import openpyxl
from fpdf import FPDF

# Librerías Radar de Futuro (Especialidad en Ingeniería Civil)
import ezdxf
from shapely.geometry import Polygon
from anastruct import SystemElements
from sklearn.linear_model import LinearRegression

st.set_page_config(
    page_title="Arsenal Python Cotidiano (15 Librerías Editables)",
    layout="wide"
)
# endregion


# region FUNCIONES_AUXILIARES
def mostrar_motor(que_hace: str, procedimiento: str, codigo: str, latex: str = None):
    """Abre la 'caja negra' mostrando explicación, fórmula y código real ejecutado."""
    st.divider()
    with st.expander("🔍 ¿Qué está haciendo Python internamente? (Ver proceso y código)", expanded=True):
        st.markdown(f"**Rol de la librería:** {que_hace}")
        if latex:
            st.latex(latex)
        st.info(f"**Proceso paso a paso:** {procedimiento}")
        st.markdown("**Código ejecutado:**")
        st.code(codigo, language="python")


def texto_pdf_seguro(texto: str) -> str:
    """Evita errores de codificación en fuentes base latin-1 de fpdf2."""
    normalizado = unicodedata.normalize("NFKD", texto)
    return normalizado.encode("latin-1", errors="replace").decode("latin-1")
# endregion


# region MENU_LATERAL
st.sidebar.title("Arsenal Cotidiano de Obra")
st.sidebar.markdown("15 librerías aplicadas a problemas diarios de construcción:")

modulo = st.sidebar.selectbox(
    "Módulo activo:",
    [
        "1. math (Bloques en pared)",
        "2. numpy (Fundas de cemento)",
        "3. pandas (Lista de ferretería)",
        "4. matplotlib (Plano de cerámica)",
        "5. plotly (Cuarto o cisterna 3D)",
        "6. scipy (Volumen de lote irregular)",
        "7. sympy (Tanque más económico)",
        "8. openpyxl (Presupuesto Excel)",
        "9. sqlite3 (Gastos de obra .db)",
        "10. fpdf2 (Proforma en PDF)",
        "11. ezdxf (Plano cuarto .dxf)",
        "12. shapely (Patio con jardinera)",
        "13. anastruct (Viga de pérgola)",
        "14. scikit-learn (Costo por m²)",
        "15. streamlit (Galones de pintura)"
    ]
)
# endregion


# region MODULO_1_MATH
if modulo == "1. math (Bloques en pared)":
    st.header("1. `math`: ¿Cuántos bloques entran en una pared?")
    c1, c2, c3 = st.columns(3)
    largo = c1.number_input("Largo de pared (m):", min_value=0.5, value=5.0, step=0.5)
    alto = c2.number_input("Alto de pared (m):", min_value=0.5, value=2.8, step=0.2)
    huecos = c3.number_input("Área de puertas/ventanas (m²):", min_value=0.0, value=2.1, step=0.3)

    c4, c5 = st.columns(2)
    bloque_m2 = c4.number_input("Rendimiento por bloque (m²/ud, ej. 0.40x0.20=0.08):", min_value=0.02, value=0.08, step=0.01)
    desperdicio = c5.slider("Desperdicio (%):", 0, 20, 5)

    area_neta = max(0.0, largo * alto - huecos)
    bloques_exactos = area_neta / bloque_m2
    bloques_comprar = math.ceil(bloques_exactos * (1 + desperdicio / 100.0))

    m1, m2, m3 = st.columns(3)
    m1.metric("Área neta a levantar", f"{area_neta:.2f} m²")
    m2.metric("Bloques teóricos", f"{bloques_exactos:.1f}")
    m3.metric("Comprar (redondeo arriba)", f"{bloques_comprar} uds")

    mostrar_motor(
        que_hace="Redondea siempre hacia arriba con math.ceil() para no quedarse corto de bloques en obra.",
        latex=rf"N_{{\text{{compra}}}} = \lceil \frac{{{area_neta:.2f}}}{{{bloque_m2:.2f}}} \cdot (1 + {desperdicio/100:.2f}) \rceil = {bloques_comprar}",
        procedimiento=f"1) Resta {huecos} m² de aberturas. 2) Divide entre {bloque_m2} m². 3) Aplica {desperdicio}% de desperdicio y redondea arriba.",
        codigo=f"""import math
area_neta = max(0.0, {largo} * {alto} - {huecos})
bloques_comprar = math.ceil((area_neta / {bloque_m2}) * (1 + {desperdicio} / 100))"""
    )
# endregion


# region MODULO_2_NUMPY
elif modulo == "2. numpy (Fundas de cemento)":
    st.header("2. `numpy`: Fundas de Cemento, Arena y Ripio (Dosificación 1:2:3)")
    c1, c2 = st.columns(2)
    vol_m3 = c1.number_input("Volumen de hormigón a vaciar (m³):", min_value=0.1, value=3.5, step=0.25)
    factor_fundas = c2.number_input("Fundas de cemento por m³ (referencia):", min_value=5.0, value=7.5, step=0.5)

    # Vector de cantidades estimadas por m³: [fundas cemento, m3 arena, m3 ripio]
    insumos_m3 = np.array([factor_fundas, 0.56, 0.84], dtype=float)
    total_insumos = insumos_m3 * vol_m3

    fundas_ceil = int(np.ceil(total_insumos[0]))
    arena_m3 = total_insumos[1]
    ripio_m3 = total_insumos[2]

    m1, m2, m3 = st.columns(3)
    m1.metric("Fundas de cemento (50 kg)", f"{fundas_ceil} fundas")
    m2.metric("Arena estimada", f"{arena_m3:.2f} m³")
    m3.metric("Ripio estimado", f"{ripio_m3:.2f} m³")

    mostrar_motor(
        que_hace="Multiplica un vector de dosificación por el volumen total de vaciado en una sola operación.",
        procedimiento=f"Escala los rendimientos de 1 m³ por {vol_m3} m³ y redondea las fundas a entero superior.",
        codigo=f"""import numpy as np
insumos_m3 = np.array([{factor_fundas}, 0.56, 0.84])
total = insumos_m3 * {vol_m3}
fundas = int(np.ceil(total[0]))"""
    )
# endregion


# region MODULO_3_PANDAS
elif modulo == "3. pandas (Lista de ferretería)":
    st.header("3. `pandas`: Lista Editable de Compras de Ferretería")
    iva_pct = st.slider("IVA (%):", 0, 20, 15)

    df_base = pd.DataFrame({
        "Material": ["Funda cemento", "Bloque 15 cm", "Varilla 12 mm", "Alambre amarre (kg)"],
        "Cantidad": [25.0, 450.0, 12.0, 3.0],
        "Precio_Unit": [8.20, 0.45, 9.50, 2.40]
    })
    df_edit = st.data_editor(df_base, num_rows="dynamic", use_container_width=True).dropna()

    df_edit["Subtotal"] = df_edit["Cantidad"] * df_edit["Precio_Unit"]
    subtotal = float(df_edit["Subtotal"].sum())
    iva = subtotal * (iva_pct / 100.0)
    total = subtotal + iva

    st.dataframe(df_edit, use_container_width=True)

    c1, c2, c3 = st.columns(3)
    c1.metric("Subtotal", f"${subtotal:,.2f}")
    c2.metric(f"IVA ({iva_pct}%)", f"${iva:,.2f}")
    c3.metric("Total a pagar", f"${total:,.2f}")

    mostrar_motor(
        que_hace="Calcula subtotales por fila y totales consolidados sobre una tabla editable.",
        procedimiento=f"Suma {len(df_edit)} ítems, aplica {iva_pct}% de impuesto y entrega el total final.",
        codigo='df["Subtotal"] = df["Cantidad"] * df["Precio_Unit"]\ntotal = df["Subtotal"].sum() * (1 + iva_pct / 100)'
    )
# endregion


# region MODULO_4_MATPLOTLIB
elif modulo == "4. matplotlib (Plano de cerámica)":
    st.header("4. `matplotlib`: Distribución de Cerámica en un Piso")
    c1, c2, c3 = st.columns(3)
    largo_p = c1.number_input("Largo del cuarto (m):", min_value=1.0, value=4.2, step=0.2)
    ancho_p = c2.number_input("Ancho del cuarto (m):", min_value=1.0, value=3.3, step=0.2)
    baldosa = c3.number_input("Lado de baldosa (m, ej. 0.60):", min_value=0.2, value=0.60, step=0.05)

    nx = int(np.ceil(largo_p / baldosa))
    ny = int(np.ceil(ancho_p / baldosa))
    total_baldosas = nx * ny

    fig, ax = plt.subplots(figsize=(7.5, 4.2))
    for i in range(nx):
        for j in range(ny):
            x0, y0 = i * baldosa, j * baldosa
            es_recorte = (x0 + baldosa > largo_p + 1e-6) or (y0 + baldosa > ancho_p + 1e-6)
            color = "#f6bd60" if es_recorte else "#a8dadc"
            rect = patches.Rectangle((x0, y0), baldosa, baldosa, facecolor=color, edgecolor="#1d3557", linewidth=0.9)
            ax.add_patch(rect)

    ax.set_xlim(0, max(largo_p, nx * baldosa))
    ax.set_ylim(0, max(ancho_p, ny * baldosa))
    ax.set_aspect("equal")
    ax.set_xlabel("Largo (m)"); ax.set_ylabel("Ancho (m)")
    ax.set_title(f"Grilla {nx}x{ny} = {total_baldosas} baldosas (amarillo = recorte)")
    st.pyplot(fig)

    mostrar_motor(
        que_hace="Dibuja la cuadrícula real de enchape para visualizar dónde habrá recortes antes de comprar.",
        procedimiento=f"Calcula {nx} filas y {ny} columnas ({total_baldosas} piezas nominales).",
        codigo="rect = patches.Rectangle((x0, y0), baldosa, baldosa, facecolor=color, edgecolor='#1d3557')"
    )
# endregion


# region MODULO_5_PLOTLY
elif modulo == "5. plotly (Cuarto o cisterna 3D)":
    st.header("5. `plotly`: Volumen y Área de Enlucido en 3D")
    c1, c2, c3 = st.columns(3)
    L = c1.slider("Largo (m):", 2.0, 10.0, 5.0, 0.5)
    A = c2.slider("Ancho (m):", 2.0, 10.0, 4.0, 0.5)
    H = c3.slider("Alto (m):", 1.5, 4.5, 2.8, 0.2)

    volumen_m3 = L * A * H
    litros = volumen_m3 * 1000
    area_muros = 2 * (L + A) * H

    # Caja 3D con Mesh3d
    vx = [0, L, L, 0, 0, L, L, 0]
    vy = [0, 0, A, A, 0, 0, A, A]
    vz = [0, 0, 0, 0, H, H, H, H]
    i_idx = [0, 0, 0, 1, 1, 2, 4, 4, 5, 6, 3, 2]
    j_idx = [1, 2, 4, 5, 2, 3, 5, 7, 6, 7, 7, 6]
    k_idx = [2, 3, 5, 6, 6, 7, 6, 6, 7, 4, 4, 3]

    fig = go.Figure(data=[go.Mesh3d(x=vx, y=vy, z=vz, i=i_idx, j=j_idx, k=k_idx, opacity=0.45, color="royalblue")])
    fig.update_layout(height=420, scene=dict(xaxis_title="Largo", yaxis_title="Ancho", zaxis_title="Alto"))
    st.plotly_chart(fig, use_container_width=True)

    m1, m2, m3 = st.columns(3)
    m1.metric("Volumen interior", f"{volumen_m3:.2f} m³")
    m2.metric("Capacidad si fuera agua", f"{litros:,.0f} L")
    m3.metric("Área de paredes", f"{area_muros:.2f} m²")

    mostrar_motor(
        que_hace="Renderiza un volumen 3D interactivo para inspeccionar proporciones de cuarto o cisterna.",
        procedimiento=f"Calcula V={volumen_m3:.2f} m³ y perímetro de muros={area_muros:.2f} m².",
        codigo="fig = go.Figure(data=[go.Mesh3d(x=vx, y=vy, z=vz, i=i_idx, j=j_idx, k=k_idx, opacity=0.45)])"
    )
# endregion


# region MODULO_6_SCIPY
elif modulo == "6. scipy (Volumen de lote irregular)":
    st.header("6. `scipy`: Metros Cúbicos de Relleno en Terreno Irregular")
    df_pts = pd.DataFrame({
        "X": [0.0, 12.0, 14.0, 2.0, 6.0],
        "Y": [0.0, 1.0, 9.0, 8.0, 4.5]
    })
    df_edit = st.data_editor(df_pts, num_rows="dynamic", use_container_width=True).dropna()
    espesor = st.slider("Espesor de relleno / carpeta (m):", 0.05, 1.5, 0.25, 0.05)

    if len(df_edit) >= 3:
        hull = ConvexHull(df_edit.to_numpy(dtype=float))
        area_m2 = float(hull.volume)
        vol_m3 = area_m2 * espesor
        c1, c2 = st.columns(2)
        c1.metric("Área del lindero", f"{area_m2:.2f} m²")
        c2.metric("Volumen a pedir", f"{vol_m3:.2f} m³")

        mostrar_motor(
            que_hace="Obtiene el área envolvente de hitos medidos y la multiplica por el espesor de obra.",
            procedimiento=f"Usa ConvexHull con {len(df_edit)} puntos ({area_m2:.2f} m²) x {espesor} m.",
            codigo="hull = ConvexHull(pts)\nvol_m3 = hull.volume * espesor"
        )
    else:
        st.warning("Ingrese al menos 3 puntos.")
# endregion


# region MODULO_7_SYMPY
elif modulo == "7. sympy (Tanque más económico)":
    st.header("7. `sympy`: Dimensiones Óptimas para un Tanque Rectangular")
    vol_obj = st.number_input("Volumen requerido del tanque (m³):", min_value=1.0, value=8.0, step=1.0)

    # Base cuadrada (x, x) y altura h: V = x^2 * h => h = V / x^2
    # Área de paredes + fondo (sin tapa): A(x) = x^2 + 4 * x * (V / x^2) = x^2 + 4V/x
    x, V = sp.symbols("x V", positive=True)
    area_expr = x**2 + 4 * V / x
    x_opt = float(sp.solve(sp.diff(area_expr, x), x)[0].subs(V, vol_obj))
    h_opt = vol_obj / (x_opt**2)

    st.latex(r"A(x) = x^2 + \frac{4V}{x} \Rightarrow x_{\text{ópt}} = \sqrt[3]{2V}")
    c1, c2 = st.columns(2)
    c1.metric("Lado de base ideal (x)", f"{x_opt:.2f} m")
    c2.metric("Altura ideal (h)", f"{h_opt:.2f} m")

    mostrar_motor(
        que_hace="Deriva simbólicamente el área de encofrado/mampostería para minimizar material.",
        procedimiento=f"Resuelve dA/dx = 0 para V={vol_obj} m³.",
        codigo="x_opt = sp.solve(sp.diff(x**2 + 4*V/x, x), x)[0]"
    )
# endregion


# region MODULO_8_OPENPYXL
elif modulo == "8. openpyxl (Presupuesto Excel)":
    st.header("8. `openpyxl`: Descargar Presupuesto con Fórmulas (.xlsx)")
    df_pres = pd.DataFrame({
        "Partida": ["Mampostería de bloque", "Enlucido interior", "Pintura acrílica"],
        "Cantidad_m2": [35.0, 70.0, 70.0],
        "Precio_m2": [14.0, 7.5, 4.2]
    })
    df_edit = st.data_editor(df_pres, num_rows="dynamic", use_container_width=True).dropna()

    wb = openpyxl.Workbook()
    ws = wb.active; ws.title = "Presupuesto"
    ws.append(["Partida", "Cantidad (m2)", "Precio Unit ($)", "Subtotal ($)"])

    for i, r in enumerate(df_edit.itertuples(index=False), start=2):
        ws.append([str(r[0]), float(r[1]), float(r[2]), f"=B{i}*C{i}"])
    ultima = len(df_edit) + 1
    ws.append(["TOTAL", "", "", f"=SUM(D2:D{ultima})"])

    buf = io.BytesIO(); wb.save(buf); buf.seek(0)
    st.download_button("Descargar presupuesto_casa.xlsx", data=buf, file_name="presupuesto_casa.xlsx")

    mostrar_motor(
        que_hace="Genera un Excel con fórmulas reales (=B*C y =SUM) para editar en oficina.",
        procedimiento=f"Exporta {len(df_edit)} partidas con suma automática.",
        codigo='ws.append(["TOTAL", "", "", f"=SUM(D2:D{ultima})"])'
    )
# endregion


# region MODULO_9_SQLITE3
elif modulo == "9. sqlite3 (Gastos de obra .db)":
    st.header("9. `sqlite3`: Libro de Gastos Persistente de la Obra")
    conn = sqlite3.connect("gastos_casa.db")
    cur = conn.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS gastos (id INTEGER PRIMARY KEY AUTOINCREMENT, concepto TEXT, monto REAL)")

    with st.form("form_gasto"):
        c1, c2 = st.columns(2)
        concepto = c1.text_input("Concepto:", "Compra de arena y ripio")
        monto = c2.number_input("Monto (USD):", min_value=0.1, value=120.0, step=5.0)
        if st.form_submit_button("Registrar gasto"):
            cur.execute("INSERT INTO gastos (concepto, monto) VALUES (?, ?)", (concepto, monto))
            conn.commit()

    df_g = pd.read_sql_query("SELECT * FROM gastos", conn)
    if st.button("Borrar historial de gastos"):
        cur.execute("DELETE FROM gastos")
        conn.commit()
        st.rerun()
    conn.close()

    st.metric("Gasto acumulado", f"${df_g['monto'].sum() if not df_g.empty else 0.0:,.2f}")
    st.dataframe(df_g, use_container_width=True)

    mostrar_motor(
        que_hace="Guarda cada compra en un archivo SQLite local para no perder el control financiero.",
        procedimiento="Inserta y consulta registros en gastos_casa.db.",
        codigo='cur.execute("INSERT INTO gastos (concepto, monto) VALUES (?, ?)", (concepto, monto))'
    )
# endregion


# region MODULO_10_FPDF2
elif modulo == "10. fpdf2 (Proforma en PDF)":
    st.header("10. `fpdf2`: Proforma Rápida para Cliente (.pdf)")
    cliente = st.text_input("Cliente:", "Familia Sanmartín")
    trabajo = st.text_input("Trabajo:", "Construcción de cuarto de bodega (4x3 m)")
    monto_est = st.number_input("Monto cotizado (USD):", min_value=10.0, value=2450.0, step=50.0)

    pdf = FPDF(); pdf.add_page()
    pdf.set_font("Helvetica", "B", 14)
    pdf.cell(0, 10, "PROFORMA DE CONSTRUCCION", new_x="LMARGIN", new_y="NEXT", align="C")
    pdf.set_font("Helvetica", "", 11)
    pdf.cell(0, 8, texto_pdf_seguro(f"Cliente: {cliente}"), new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 8, texto_pdf_seguro(f"Trabajo: {trabajo}"), new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 8, texto_pdf_seguro(f"Total estimado: USD {monto_est:,.2f}"), new_x="LMARGIN", new_y="NEXT")

    st.download_button("Descargar proforma.pdf", data=bytes(pdf.output()), file_name="proforma.pdf", mime="application/pdf")

    mostrar_motor(
        que_hace="Compila una cotización limpia en PDF con sanitización de caracteres.",
        procedimiento=f"Genera proforma por USD {monto_est:,.2f}.",
        codigo='pdf.cell(0, 8, texto_pdf_seguro(f"Total estimado: USD {monto_est:,.2f}"))'
    )
# endregion


# region MODULO_11_EZDXF
elif modulo == "11. ezdxf (Plano cuarto .dxf)":
    st.header("11. `ezdxf`: Plano de Cuarto en AutoCAD (.dxf)")
    c1, c2, c3 = st.columns(3)
    L_c = c1.number_input("Largo interior (m):", min_value=1.5, value=4.0, step=0.5)
    A_c = c2.number_input("Ancho interior (m):", min_value=1.5, value=3.0, step=0.5)
    e_m = c3.number_input("Espesor de muro (m):", min_value=0.10, value=0.15, step=0.05)

    doc = ezdxf.new("R2010")
    msp = doc.modelspace()
    msp.add_lwpolyline([(0, 0), (L_c, 0), (L_c, A_c), (0, A_c)], close=True)
    msp.add_lwpolyline([(-e_m, -e_m), (L_c + e_m, -e_m), (L_c + e_m, A_c + e_m), (-e_m, A_c + e_m)], close=True)

    buf = io.StringIO(); doc.write(buf)
    st.download_button("Descargar cuarto.dxf", data=buf.getvalue().encode("utf-8"), file_name="cuarto.dxf", mime="application/dxf")

    mostrar_motor(
        que_hace="Dibuja contorno interior y exterior de muros en formato DXF listo para AutoCAD.",
        procedimiento=f"Crea dos rectángulos concéntricos con espesor {e_m} m.",
        codigo="msp.add_lwpolyline([(0, 0), (L_c, 0), (L_c, A_c), (0, A_c)], close=True)"
    )
# endregion


# region MODULO_12_SHAPELY
elif modulo == "12. shapely (Patio con jardinera)":
    st.header("12. `shapely`: Área de Patio Descontando Jardinera")
    largo_pat = st.number_input("Largo del patio (m):", min_value=2.0, value=8.0, step=0.5)
    ancho_pat = st.number_input("Ancho del patio (m):", min_value=2.0, value=5.0, step=0.5)
    lado_jard = st.number_input("Lado de jardinera cuadrada (m):", min_value=0.5, value=1.5, step=0.25)

    patio = Polygon([(0, 0), (largo_pat, 0), (largo_pat, ancho_pat), (0, ancho_pat)])
    jardinera = Polygon([(0.5, 0.5), (0.5 + lado_jard, 0.5), (0.5 + lado_jard, 0.5 + lado_jard), (0.5, 0.5 + lado_jard)])
    area_adoquin = patio.difference(jardinera)

    c1, c2 = st.columns(2)
    c1.metric("Área total del patio", f"{patio.area:.2f} m²")
    c2.metric("Área a adoquinar", f"{area_adoquin.area:.2f} m²")

    mostrar_motor(
        que_hace="Resta geométricamente una jardinera del patio para evitar comprar adoquines de más.",
        procedimiento="Calcula patio.difference(jardinera).",
        codigo="area_adoquin = patio.difference(jardinera)"
    )
# endregion


# region MODULO_13_ANASTRUCT
elif modulo == "13. anastruct (Viga de pérgola)":
    st.header("13. `anastruct`: Viga de Pérgola o Cobertizo")
    luz = st.slider("Separación entre postes (m):", 2.0, 7.0, 4.0, 0.5)
    carga_techo = st.slider("Peso del techo (kN/m):", 1.0, 20.0, 6.0, 1.0)

    ss = SystemElements()
    ss.add_element(location=[[0, 0], [luz, 0]])
    ss.add_support_hinged(node_id=1)
    ss.add_support_roll(node_id=2)
    ss.q_load(q=-carga_techo, element_id=1)
    ss.solve()

    st.pyplot(ss.show_displacement(show=False))

    mostrar_motor(
        que_hace="Simula la deformación de una viga de cubierta antes de definir su peralte.",
        procedimiento=f"Evalúa deflexión en viga de {luz} m con carga {carga_techo} kN/m.",
        codigo="ss.q_load(q=-carga_techo, element_id=1)\nss.solve()"
    )
# endregion


# region MODULO_14_SCIKIT_LEARN
elif modulo == "14. scikit-learn (Costo por m²)":
    st.header("14. `scikit-learn`: Estimador Rápido de Costo por m²")
    df_obras = pd.DataFrame({
        "Area_m2": [40.0, 65.0, 90.0, 120.0, 160.0],
        "Costo_total_USD": [16000.0, 25500.0, 35000.0, 46000.0, 60500.0]
    })
    df_edit = st.data_editor(df_obras, num_rows="dynamic", use_container_width=True).dropna()

    if len(df_edit) >= 2:
        modelo = LinearRegression().fit(df_edit[["Area_m2"]], df_edit["Costo_total_USD"])
        area_obj = st.slider("Área de casa a cotizar (m²):", 20.0, 250.0, 100.0, 5.0)
        pred = float(modelo.predict([[area_obj]])[0])
        st.metric("Presupuesto estimado", f"${pred:,.2f}")

        mostrar_motor(
            que_hace="Aprende una tendencia de costo/área a partir de obras anteriores.",
            procedimiento=f"Predice ${pred:,.2f} para {area_obj} m².",
            codigo="modelo = LinearRegression().fit(X, y)\npred = modelo.predict([[area_obj]])[0]"
        )
# endregion


# region MODULO_15_STREAMLIT
elif modulo == "15. streamlit (Galones de pintura)":
    st.header("15. `streamlit`: Calculadora de Galones de Pintura")
    area_pintar = st.number_input("Área de paredes/cielo raso (m²):", min_value=5.0, value=95.0, step=5.0)
    manos = st.selectbox("Número de manos:", [1, 2, 3], index=1)
    rend_galon = st.number_input("Rendimiento por galón (m²/mano):", min_value=10.0, value=32.0, step=2.0)

    galones_necesarios = math.ceil((area_pintar * manos) / rend_galon)
    st.metric("Galones a comprar", f"{galones_necesarios} gal")

    if galones_necesarios >= 10:
        st.info("Sugerencia: por el volumen, consulta precio de balde de 5 galones.")
    else:
        st.success("Compra directa en galones cubierta.")

    mostrar_motor(
        que_hace="Combina controles interactivos, redondeo y reglas de compra en tiempo real.",
        procedimiento=f"Calcula ({area_pintar} x {manos}) / {rend_galon} redondeado arriba.",
        codigo="galones = math.ceil((area_pintar * manos) / rend_galon)"
    )
# endregion