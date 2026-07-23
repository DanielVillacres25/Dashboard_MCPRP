from pathlib import Path

import pandas as pd
import streamlit as st


# ============================================================
# CONFIGURACIÓN GENERAL
# ============================================================

st.set_page_config(
    page_title="Maximum Covering Patrol Routing Problem | Guasmo",
    page_icon="🚓",
    layout="wide",
    initial_sidebar_state="expanded",
)

BASE_DIR = Path(__file__).resolve().parent
IMAGENES_DIR = BASE_DIR / "Imagenes"


# ============================================================
# ESTILO
# ============================================================

st.markdown(
    """
    <style>
        .block-container {
            max-width: 100%;
            padding-left: 2rem;
            padding-right: 2rem;
        }

        .main-title {
            font-size: clamp(2rem, 4vw, 3.15rem);
            font-weight: 760;
            line-height: 1.15;
            margin-bottom: 0.25rem;
        }

        .subtitle {
            color: #5f6368;
            font-size: 1.05rem;
            margin-bottom: 1.15rem;
        }

        .metric-card {
            border: 1px solid rgba(128, 128, 128, 0.22);
            border-radius: 0.75rem;
            padding: 0.95rem 1rem;
            min-height: 105px;
            background: rgba(255, 255, 255, 0.025);
            box-shadow: 0 1px 3px rgba(0, 0, 0, 0.04);
        }

        .metric-label {
            color: #5f6368;
            font-size: 0.92rem;
            margin-bottom: 0.35rem;
        }

        .metric-value {
            font-size: clamp(1.55rem, 2.2vw, 2.25rem);
            font-weight: 650;
            line-height: 1.15;
            white-space: nowrap;
        }

        .section-box {
            border-left: 4px solid #2E75B6;
            background: rgba(46, 117, 182, 0.08);
            border-radius: 0.35rem;
            padding: 0.85rem 1rem;
            margin-bottom: 1rem;
        }

        .info-card {
            height: 100%;
            min-height: 190px;
            padding: 1rem 1.05rem;
            border: 1px solid rgba(128, 128, 128, 0.18);
            border-radius: 0.7rem;
            background: rgba(255, 255, 255, 0.025);
            box-shadow: 0 1px 3px rgba(0, 0, 0, 0.04);
        }

        .info-card-title {
            margin-bottom: 0.55rem;
            font-size: 1.02rem;
            font-weight: 700;
        }

        .info-card-text {
            line-height: 1.55;
        }

        .small-note {
            color: #656565;
            font-size: 0.90rem;
        }

        div[data-testid="stDataFrame"] {
            border: 1px solid rgba(128, 128, 128, 0.15);
            border-radius: 0.55rem;
        }

        /* Las imágenes conservan su proporción y se ajustan al alto visible. */
        div[data-testid="stImage"] {
            width: 100%;
            text-align: center;
        }

        div[data-testid="stImage"] img {
            display: block;
            width: auto !important;
            max-width: 100% !important;
            max-height: 78vh !important;
            object-fit: contain !important;
            margin: 0 auto;
            border-radius: 0.35rem;
        }

        /* Tabla estática para notación matemática con subíndices reales. */
        .model-table {
            width: 100%;
            border-collapse: separate;
            border-spacing: 0;
            overflow: hidden;
            border: 1px solid rgba(128, 128, 128, 0.20);
            border-radius: 0.65rem;
            font-size: 0.96rem;
            margin: 0.25rem 0 0.75rem 0;
        }

        .model-table thead th {
            padding: 0.78rem 0.85rem;
            text-align: left;
            font-weight: 700;
            background: rgba(46, 117, 182, 0.12);
            border-bottom: 1px solid rgba(128, 128, 128, 0.20);
        }

        .model-table tbody td {
            padding: 0.72rem 0.85rem;
            vertical-align: middle;
            border-bottom: 1px solid rgba(128, 128, 128, 0.13);
        }

        .model-table tbody tr:last-child td {
            border-bottom: none;
        }

        .model-table tbody tr:nth-child(even) {
            background: rgba(128, 128, 128, 0.045);
        }

        .model-table th:first-child,
        .model-table td:first-child {
            width: 16%;
            text-align: center;
        }

        .math-symbol {
            display: inline-block;
            min-width: 3.2rem;
            font-family: "Times New Roman", Cambria, serif;
            font-size: 1.18rem;
            white-space: nowrap;
        }

        .math-symbol sub {
            font-size: 0.72em;
            vertical-align: -0.28em;
        }
    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# DATOS DE LA INSTANCIA
# ============================================================

resultados = pd.DataFrame(
    {
        "Nodo": list(range(1, 11)),
        "Punto crítico": [
            "Guasmo Norte 01",
            "Guasmo Norte 02",
            "Guasmo Norte 04",
            "Guasmo Centro-Norte 01",
            "Guasmo Centro-Norte 03",
            "Guasmo Central 01",
            "Guasmo Central 02",
            "Guasmo Central 04",
            "Guasmo Sur 04",
            "Guasmo Extremo Sur 02",
        ],
        "Apertura (min)": [20, 35, 65, 85, 120, 165, 185, 225, 310, 355],
        "Cierre (min)": [105, 125, 160, 185, 225, 275, 295, 335, 425, 470],
        "Ventana (min)": [85, 90, 95, 100, 105, 110, 110, 110, 115, 115],
        "Cobertura (min)": [
            85.00,
            48.67,
            60.91,
            57.44,
            57.44,
            89.29,
            57.45,
            110.00,
            115.00,
            115.00,
        ],
        "Cobertura (%)": [
            100.00,
            54.08,
            64.12,
            57.44,
            54.70,
            81.17,
            52.23,
            100.00,
            100.00,
            100.00,
        ],
    }
)

ruta_numerica = (
    "0 → 1 → 2 → 3 → 5 → 4 → 6 → 7 → 8 → 9 → 10 → 11"
)

ruta_nombres = (
    "Puesto policial → Guasmo Norte 01 → Guasmo Norte 02 → "
    "Guasmo Norte 04 → Guasmo Centro-Norte 03 → "
    "Guasmo Centro-Norte 01 → Guasmo Central 01 → "
    "Guasmo Central 02 → Guasmo Central 04 → "
    "Guasmo Sur 04 → Guasmo Extremo Sur 02 → Puesto policial"
)


# ============================================================
# FUNCIONES AUXILIARES
# ============================================================

def mostrar_imagen(nombre: str, descripcion: str) -> None:
    archivo = IMAGENES_DIR / nombre

    if archivo.exists():
        st.image(
            str(archivo),
            caption=descripcion,
            use_container_width=True,
        )
    else:
        st.warning(
            f"No se encontró `{nombre}` dentro de la carpeta `Imagenes`."
        )


def tarjeta_metrica(etiqueta: str, valor: str) -> None:
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">{etiqueta}</div>
            <div class="metric-value">{valor}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def mostrar_tabla_modelo(tabla: pd.DataFrame) -> None:
    """Muestra una tabla estática con notación matemática HTML segura."""
    html_tabla = tabla.to_html(
        index=False,
        escape=False,
        border=0,
        classes="model-table",
        justify="left",
    )
    st.markdown(html_tabla, unsafe_allow_html=True)


# ============================================================
# ENCABEZADO
# ============================================================

st.markdown(
    '<div class="main-title">Maximum Covering Patrol Routing Problem</div>',
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="subtitle">
        Optimización de cobertura y rutas de patrullaje en el sector del Guasmo
    </div>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# NAVEGACIÓN
# ============================================================

secciones = [
    "Motivación",
    "Análisis de datos",
    "Modelo de intensidad",
    "Modelo de optimización",
    "Resumen y resultados",
    "Conclusiones",
]

with st.sidebar:
    st.header("Navegación")

    seccion = st.radio(
        "Seleccione una sección:",
        secciones,
        index=0,
    )

    st.divider()

    st.subheader("Instancia")
    st.write("**Sector:** Guasmo, Guayaquil")
    st.write("**Naturaleza:** datos modelados espacio-temporalmente")
    st.write("**Turno:** 18:00–02:00")
    st.write("**Duración:** 480 minutos")
    st.write("**Velocidad:** 60 km/h")
    st.write("**Hot spots:** 10")
    st.write("**Patrullas:** 2")

# ============================================================
# 1. MOTIVACIÓN
# ============================================================

if seccion == "Motivación":
    st.header("1. Motivación")

    st.markdown(
        """
        <div class="section-box">
            <strong>Guayaquil enfrenta una grave concentración de violencia
            criminal.</strong> La planificación del patrullaje debe considerar
            tanto la ubicación de los hechos como los periodos en los que el
            riesgo presenta una mayor intensidad.
        </div>
        """,
        unsafe_allow_html=True,
    )

    # --------------------------------------------------------
    # Cifras principales
    # --------------------------------------------------------

    st.subheader("Contexto de violencia")

    cifra_1, cifra_2, cifra_3, cifra_4 = st.columns(4)

    with cifra_1:
        tarjeta_metrica(
            "Ecuador",
            "3.513",
        )
        st.caption(
            "Asesinatos registrados entre enero y junio de 2023."
        )

    with cifra_2:
        tarjeta_metrica(
            "Variación nacional",
            "+58 %",
        )
        st.caption(
            "Incremento respecto al mismo periodo de 2022."
        )

    with cifra_3:
        tarjeta_metrica(
            "Guayaquil",
            "1.207",
        )
        st.caption(
            "Homicidios intencionales registrados en su área urbana durante el primer semestre de 2023."
        )

    with cifra_4:
        tarjeta_metrica(
            "Participación",
            "≈ 33 %",
        )
        st.caption(
            "Proporción aproximada respecto al total nacional."
        )

    st.caption(
        "Fuente: PNUD Ecuador, con información de la Policía Nacional "
        "para el primer semestre de 2023."
    )

    st.write("")

    # --------------------------------------------------------
    # Problema, datos y respuesta
    # --------------------------------------------------------

    impacto, identificacion, respuesta = st.columns(3)

    with impacto:
        st.markdown(
            """
            <div class="info-card">
                <div class="info-card-title">
                    👨‍👩‍👧‍👦 Impacto familiar
                </div>
                <div class="info-card-text">
                    Cada muerte violenta puede generar duelo, trauma,
                    pérdida de ingresos y alteraciones en la educación,
                    movilidad y vida cotidiana de las familias.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with identificacion:
        st.markdown(
            """
            <div class="info-card">
                <div class="info-card-title">
                    📍 Identificación de hot spots
                </div>
                <div class="info-card-text">
                    Los diez puntos críticos fueron obtenidos mediante un
                    modelo espacio-temporal de Hawkes aplicado a los registros
                    de muertes violentas de 2023.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with respuesta:
        st.markdown(
            """
            <div class="info-card">
                <div class="info-card-title">
                    🚓 Respuesta operativa
                </div>
                <div class="info-card-text">
                    El modelo organiza las rutas y los tiempos de permanencia
                    de las patrullas, considerando ventanas temporales,
                    desplazamientos y retorno al puesto base.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.write("")

    # --------------------------------------------------------
    # Propósito
    # --------------------------------------------------------

    st.subheader("Propósito del proyecto")

    st.write(
        """
        El Maximum Covering Patrol Routing Problem (MCPRP) organiza el recorrido de dos patrullas durante un
        turno nocturno de ocho horas y maximiza los minutos de presencia
        policial en los diez puntos críticos identificados en el Guasmo.
        """
    )

    st.info(
        """
        La optimización constituye una herramienta de apoyo para asignar
        eficientemente recursos policiales limitados y debe complementarse
        con prevención social, investigación criminal y atención a las víctimas.
        """
    )

# ============================================================
# 2. ANÁLISIS DE DATOS
# ============================================================

elif seccion == "Análisis de datos":
    st.header("2. Análisis de datos")

    st.markdown(
        """
        <div class="section-box">
            El análisis utiliza registros georreferenciados de muertes violentas
            ocurridas entre el 1 de enero y el 31 de diciembre de 2023. En el
            área de Guayaquil se registraron <strong>2.318 eventos</strong>, de
            los cuales <strong>170</strong> se localizaron en el circuito
            <strong>GUASMO</strong>, zona seleccionada para construir la instancia
            de patrullaje.
        </div>
        """,
        unsafe_allow_html=True,
    )

    datos_1, datos_2, datos_3 = st.columns(3)
    with datos_1:
        tarjeta_metrica("Muertes violentas en Guayaquil", "2.318")
    with datos_2:
        tarjeta_metrica("Eventos en el circuito GUASMO", "170")
    with datos_3:
        tarjeta_metrica("Participación del GUASMO", "≈ 7,33 %")

    st.caption(
        "La participación se calculó como 170/2.318. Los valores corresponden "
        "al periodo comprendido entre enero y diciembre de 2023."
    )

    st.subheader("1. Distribución general en Guayaquil")
    st.write(
        "El mapa presenta la ubicación de las muertes violentas dentro del "
        "límite urbano de Guayaquil y permite observar sus principales zonas "
        "de concentración espacial."
    )
    mostrar_imagen(
        "muertes_violentas_guayaquil_2023.png",
        "Distribución de 2.318 muertes violentas registradas en Guayaquil durante 2023.",
    )

    st.subheader("2. Localización del circuito GUASMO")
    st.write(
        "Dentro del conjunto de eventos de la ciudad, el circuito GUASMO "
        "concentra 170 registros. La figura permite ubicar esta zona de estudio "
        "en relación con el territorio de Guayaquil."
    )
    mostrar_imagen(
        "muertes_violentas_GUASMO_2023.png",
        "Ubicación de las muertes violentas registradas en el circuito GUASMO.",
    )

    st.subheader("3. Distribución espacial dentro del GUASMO")
    st.write(
        "El acercamiento muestra que los eventos no se distribuyen de manera "
        "uniforme dentro del circuito. La mayor concentración se observa hacia "
        "los sectores central y oriental, información utilizada para identificar "
        "los puntos críticos considerados por el modelo de patrullaje."
    )
    mostrar_imagen(
        "acercamiento_GUASMO_2023.png",
        "Detalle espacial de los 170 eventos localizados dentro del circuito GUASMO.",
    )

    st.info(
        "La exploración espacial constituye la base para seleccionar los diez "
        "hot spots y definir posteriormente sus ventanas temporales de atención."
    )


# ============================================================
# 3. MODELO DE INTENSIDAD
# ============================================================

elif seccion == "Modelo de intensidad":
    st.header("3. Modelo de intensidad")

    st.markdown(
        """
        <div class="section-box">
            Para representar la evolución espacial y temporal de las muertes
            violentas se utiliza un <strong>proceso espacio-temporal de Hawkes</strong>.
            Este modelo combina una intensidad base con el efecto de eventos
            anteriores cercanos en el tiempo y en el espacio.
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.subheader("Intensidad condicional")

    st.write(
        "La intensidad condicional mide el riesgo instantáneo de que ocurra un "
        "nuevo evento en la ubicación $\\mathbf{x}$ y en el instante $t$, dada la "
        "historia observada hasta ese momento. En la aplicación se considera:"
    )

    st.latex(
        r"""
        \lambda(\mathbf{x},t)
        =\mu+
        \sum_{t_i<t}
        \eta\,\beta_t e^{-\beta_t(t-t_i)}
        \beta_s e^{-\beta_s\lVert\mathbf{x}-\mathbf{x}_i\rVert}
        """
    )

    st.subheader("Parámetros estimados")

    st.write(
        "Los parámetros fueron estimados a partir de la historia espacio-temporal "
        "de las muertes violentas. Sus valores determinan la intensidad de fondo, "
        "la magnitud de la autoexcitación y la rapidez con la que la influencia de "
        "un evento disminuye en el tiempo y en el espacio."
    )

    parametros_hawkes = pd.DataFrame(
        {
            "Parámetro": [
                '<span class="math-symbol"><i>μ</i></span>',
                '<span class="math-symbol"><i>η</i></span>',
                '<span class="math-symbol"><i>β</i><sub>t</sub></span>',
                '<span class="math-symbol"><i>β</i><sub>s</sub></span>',
            ],
            "Estimación": [
                "3,454003 × 10<sup>−12</sup>",
                "9,989546 × 10<sup>−1</sup>",
                "2,079480 × 10<sup>−3</sup>",
                "3,920929 × 10<sup>−3</sup>",
            ],
            "Unidad": [
                "eventos/(m²·hora)",
                "Adimensional",
                "hora<sup>−1</sup>",
                "metro<sup>−1</sup>",
            ],
            "Interpretación": [
                "Intensidad de fondo del proceso: representa la tasa esperada de "
                "eventos cuando la contribución de la historia previa es despreciable.",
                "Coeficiente de autoexcitación. Su valor cercano a 1 indica que los "
                "eventos anteriores tienen una influencia elevada sobre la intensidad futura.",
                "Tasa de decaimiento temporal. Un valor pequeño implica que la influencia "
                "de un evento disminuye lentamente con el paso de las horas.",
                "Tasa de decaimiento espacial. Determina la rapidez con la que la influencia "
                "de un evento se reduce al aumentar la distancia.",
            ],
        }
    )

    mostrar_tabla_modelo(parametros_hawkes)

    st.subheader("Magnitudes derivadas")

    st.write(
        "A partir de las tasas de decaimiento se obtienen medidas más directas "
        "para interpretar la duración y el alcance espacial de la influencia."
    )

    magnitudes_hawkes = pd.DataFrame(
        {
            "Magnitud": [
                '<span class="math-symbol"><i>t</i><sub>1/2</sub></span>',
                '<span class="math-symbol"><i>t</i><sub>1 %</sub></span>',
                '<span class="math-symbol">1/<i>β</i><sub>s</sub></span>',
                '<span class="math-symbol">2/<i>β</i><sub>s</sub></span>',
                '<span class="math-symbol"><i>r</i><sub>95 %</sub></span>',
            ],
            "Valor": [
                "333,3272",
                "2.214,578",
                "255,0416",
                "510,0832",
                "1.209,883",
            ],
            "Unidad": [
                "horas",
                "horas",
                "metros",
                "metros",
                "metros",
            ],
            "Interpretación": [
                "Semivida temporal: después de aproximadamente 333,33 horas "
                "(13,89 días), la contribución temporal de un evento se reduce a la mitad.",
                "Memoria temporal al 1 %: después de aproximadamente 2.214,58 horas "
                "(92,27 días), la contribución temporal cae al 1 % de su valor inicial.",
                "Escala espacial característica: a unos 255,04 metros, el efecto espacial "
                "se reduce a aproximadamente el 36,8 % de su nivel inicial.",
                "Distancia media asociada al decaimiento espacial estimado: aproximadamente "
                "510,08 metros.",
                "Radio espacial del 95 %: aproximadamente el 95 % de la influencia espacial "
                "se concentra dentro de un radio de 1,21 km.",
            ],
        }
    )

    mostrar_tabla_modelo(magnitudes_hawkes)

    st.info(
        "La estimación muestra una intensidad base muy baja y una autoexcitación "
        "elevada. En términos operativos, los eventos recientes y cercanos son los "
        "que más incrementan la intensidad condicional y permiten identificar los "
        "diez hot spots utilizados posteriormente en el modelo de patrullaje."
    )

    st.subheader("1. Historia previa y hot spots del modelo")

    st.write(
        "La primera figura muestra las muertes violentas anteriores al turno de "
        "evaluación del 5 de junio de 2023 a las 18:00. Sobre esta historia se "
        "representan los diez puntos críticos seleccionados para la instancia."
    )

    mostrar_imagen(
        "historia_modelo_hotspots_acercamiento(2).png",
        "Muertes anteriores al turno y diez hot spots identificados en la zona del Guasmo.",
    )

    st.subheader("2. Ubicación de los diez puntos críticos")

    st.write(
        "La segunda figura presenta la posición de los hot spots dentro del entorno "
        "territorial del Guasmo. Estas ubicaciones constituyen los nodos que deben "
        "ser visitados por las patrullas dentro de sus respectivas ventanas temporales."
    )

    mostrar_imagen(
        "hotspots_modelo_mapa_guayaquil(1).png",
        "Ubicación de los diez hot spots considerados por el modelo de patrullaje.",
    )


# ============================================================
# 4. MODELO DE OPTIMIZACIÓN
# ============================================================

elif seccion == "Modelo de optimización":
    st.header("4. Modelo de optimización")

    st.write(
        """
        Se utiliza un modelo de programación lineal entera mixta inspirado en
        el problema integrado de máxima cobertura y rutas de patrullaje de
        Keskin et al. (2012).
        """
    )

    with st.expander("Conjuntos e índices", expanded=True):
        st.latex(r"N=\{1,\ldots,10\}")
        st.latex(r"K=\{0,1\}")
        st.latex(r"V=\{0\}\cup N\cup\{11\}")
        st.latex(r"A=\{(i,j):j\in M^{+}(i)\}")

        st.markdown(
            r"""
            - $N$: puntos críticos.
            - $K$: patrullas.
            - $V$: depósito inicial, puntos críticos y depósito final.
            - $A$: arcos temporalmente factibles.
            """
        )

    with st.expander("Parámetros", expanded=True):
        parametros = pd.DataFrame(
            {
                "Símbolo": [
                    '<span class="math-symbol"><i>e</i><sub>i</sub></span>',
                    '<span class="math-symbol"><i>l</i><sub>i</sub></span>',
                    '<span class="math-symbol"><i>t</i><sub>ij</sub></span>',
                    '<span class="math-symbol"><i>d</i><sub>ij</sub></span>',
                    '<span class="math-symbol"><i>T</i></span>',
                    '<span class="math-symbol"><i>M</i><sub>ij</sub></span>',
                    '<span class="math-symbol"><i>M</i></span>',
                ],
                "Descripción": [
                    "Apertura de la ventana temporal del punto crítico <i>i</i>",
                    "Cierre de la ventana temporal del punto crítico <i>i</i>",
                    "Tiempo de viaje desde el nodo <i>i</i> hasta el nodo <i>j</i>",
                    "Distancia entre los nodos <i>i</i> y <i>j</i>",
                    "Duración total del turno de patrullaje",
                    "Constante big-<i>M</i> asociada al arco (<i>i</i>, <i>j</i>)",
                    "Constante big-<i>M</i> para las restricciones de no solapamiento",
                ],
                "Valor / unidad": [
                    "min",
                    "min",
                    "min",
                    "km",
                    "480 min",
                    "Depende del arco (<i>i</i>, <i>j</i>)",
                    "480 min",
                ],
            }
        )

        mostrar_tabla_modelo(parametros)

    with st.expander("Variables de decisión", expanded=True):
        variables = pd.DataFrame(
            {
                "Variable": [
                    '<span class="math-symbol"><i>x</i><sub>ijk</sub></span>',
                    '<span class="math-symbol"><i>y</i><sub>ik</sub></span>',
                    '<span class="math-symbol"><i>s</i><sub>ik</sub></span>',
                    '<span class="math-symbol"><i>f</i><sub>ik</sub></span>',
                    '<span class="math-symbol"><i>u</i><sub>ikg</sub></span>',
                ],
                "Dominio": [
                    "Binaria",
                    "Binaria",
                    "Continua no negativa",
                    "Continua no negativa",
                    "Binaria",
                ],
                "Interpretación": [
                    "Vale 1 si la patrulla <i>k</i> recorre el arco (<i>i</i>, <i>j</i>); 0 en otro caso",
                    "Vale 1 si la patrulla <i>k</i> visita el punto crítico <i>i</i>; 0 en otro caso",
                    "Instante de inicio del servicio de la patrulla <i>k</i> en el punto <i>i</i>",
                    "Instante de finalización del servicio de la patrulla <i>k</i> en el punto <i>i</i>",
                    "Vale 1 si la patrulla <i>k</i> atiende el punto <i>i</i> antes que la patrulla <i>g</i>",
                ],
            }
        )

        mostrar_tabla_modelo(variables)

    st.subheader("Función objetivo")

    st.latex(
        r"""
        \max Z=
        \sum_{i\in N}\sum_{k\in K}
        \left(f_{ik}-s_{ik}\right)
        """
    )

    st.write(
        "La función objetivo maximiza el tiempo total de cobertura policial."
    )

    with st.expander("Restricciones de factibilidad temporal", expanded=False):
        st.latex(r"s_{0k}=f_{0k}=0,\qquad \forall k\in K")
        st.latex(r"s_{11,k}=f_{11,k}=T,\qquad \forall k\in K")
        st.latex(
            r"""
            f_{ik}+t_{ij}-s_{jk}
            \leq
            (1-x_{ijk})M_{ij},
            \qquad \forall (i,j)\in A,\;k\in K
            """
        )
        st.latex(
            r"""
            e_i\sum_{j\in M^{+}(i)}x_{ijk}
            \leq s_{ik}\leq f_{ik}
            \leq
            l_i\sum_{j\in M^{+}(i)}x_{ijk},
            \qquad \forall i\in N,\;k\in K
            """
        )

    with st.expander("Restricciones de construcción de rutas", expanded=False):
        st.latex(
            r"""
            \sum_{j\in M^{+}(0)}x_{0jk}=1,
            \qquad \forall k\in K
            """
        )
        st.latex(
            r"""
            \sum_{i\in M^{-}(j)}x_{ijk}
            =
            \sum_{h\in M^{+}(j)}x_{jhk},
            \qquad \forall j\in N,\;k\in K
            """
        )
        st.latex(
            r"""
            \sum_{i\in M^{-}(11)}x_{i,11,k}=1,
            \qquad \forall k\in K
            """
        )
        st.latex(
            r"""
            \sum_{j\in M^{+}(i)}x_{ijk}=y_{ik},
            \qquad \forall i\in N,\;k\in K
            """
        )

    with st.expander("Restricciones de no solapamiento", expanded=False):
        st.latex(
            r"""
            u_{ikg}+u_{igk}
            \geq y_{ik}+y_{ig}-1,
            \qquad \forall i\in N,\;k,g\in K,\;k<g
            """
        )
        st.latex(
            r"""
            f_{ik}-s_{ig}\leq M(1-u_{ikg}),
            \qquad \forall i\in N,\;k,g\in K,\;k<g
            """
        )
        st.latex(
            r"""
            f_{ig}-s_{ik}\leq M(1-u_{igk}),
            \qquad \forall i\in N,\;k,g\in K,\;k<g
            """
        )

        st.write(
            """
            Estas restricciones ordenan el servicio cuando dos patrullas
            visitan el mismo punto e impiden que sus intervalos se superpongan.
            """
        )

    with st.expander("Dominio de las variables", expanded=False):
        st.latex(r"x_{ijk},y_{ik}\in\{0,1\},\qquad u_{ikg}\in\{0,1\}\;(k\neq g)")
        st.latex(r"0\leq s_{ik}\leq f_{ik}\leq T")

    st.warning(
        "El modelo puede asignar visitas de duración cero porque no se impone "
        "un tiempo mínimo de servicio estrictamente positivo."
    )

    st.divider()
    st.subheader("Medidas de desempeño")

    st.write(
        "Además de la función objetivo, la calidad operativa de la solución se "
        "evalúa mediante el porcentaje de hot spots cubiertos y el porcentaje "
        "de la longitud total de las ventanas temporales que recibe servicio."
    )

    with st.expander(
        "Porcentaje de hot spots cubiertos (HS%)",
        expanded=True,
    ):
        st.latex(
            r"""
            \mathrm{HS}\%=
            \frac{
                \displaystyle
                \sum_{i\in N}\sum_{k\in K}y_{ik}
                -
                \displaystyle
                \sum_{i\in N}
                \sum_{\substack{k,g\in K\\k<g}}
                \left(u_{ikg}+u_{igk}\right)
            }{|N|}
            \times 100
            """
        )

        st.write(
            "El numerador representa el número de hot spots distintos que fueron "
            "visitados. El primer término contabiliza las visitas realizadas por "
            "las patrullas y el segundo corrige la doble contabilización cuando "
            "más de una patrulla atiende el mismo punto. El denominador "
            "$|N|$ es el número total de hot spots."
        )

        st.info(
            "En esta instancia se visitaron los 10 hot spots considerados, por "
            "lo que el indicador alcanzó HS = 100,00 %."
        )

    with st.expander(
        "Porcentaje de cobertura temporal (TW%)",
        expanded=True,
    ):
        st.latex(
            r"""
            \mathrm{TW}\%=
            \frac{
                \displaystyle
                \sum_{i\in N}\sum_{k\in K}
                \left(f_{ik}-s_{ik}\right)
            }{
                \displaystyle
                \sum_{i\in N}\left(l_i-e_i\right)
            }
            \times 100
            """
        )

        st.write(
            "El numerador corresponde al tiempo total de servicio asignado por "
            "el MCPRP, mientras que el denominador es la longitud agregada de "
            "todas las ventanas temporales disponibles."
        )

        st.info(
            "La solución asignó 796,20 minutos de servicio sobre 1.035 minutos "
            "disponibles, por lo que TW = 76,93 %."
        )


# ============================================================
# 5. RESUMEN Y RESULTADOS
# ============================================================

elif seccion == "Resumen y resultados":
    st.header("5. Resumen y resultados")

    st.markdown(
        """
        <div class="section-box">
            La instancia considera <strong>10 puntos críticos</strong>,
            <strong>2 patrullas</strong> y un turno nocturno de
            <strong>480 minutos</strong>. El modelo visitó todos los hot spots y
            asignó <strong>796,20 minutos</strong> de presencia policial, lo que
            representa una cobertura temporal de <strong>76,93 %</strong>.
        </div>
        """,
        unsafe_allow_html=True,
    )

    fila_1 = st.columns(3)
    with fila_1[0]:
        tarjeta_metrica("Hot spots", "10")
    with fila_1[1]:
        tarjeta_metrica("Patrullas", "2")
    with fila_1[2]:
        tarjeta_metrica("Cobertura total", "796,20 min")

    st.write("")

    fila_2 = st.columns(3)
    with fila_2[0]:
        tarjeta_metrica("Cobertura de hot spots (HS)", "100,00 %")
    with fila_2[1]:
        tarjeta_metrica("Cobertura temporal (TW)", "76,93 %")
    with fila_2[2]:
        tarjeta_metrica("Brecha de optimalidad", "0,979 %")

    st.subheader("Ruta óptima de patrullaje")

    st.code(ruta_numerica, language=None)
    st.info(ruta_nombres)

    st.write(
        "Las dos patrullas visitan los diez puntos críticos y siguen la misma "
        "secuencia espacial, pero distribuyen sus intervalos de servicio dentro "
        "de las ventanas temporales. La distancia total recorrida es de 26,761 km."
    )

    mostrar_imagen(
        "rutas_optimas_guasmo_corregidas(2)(1).png",
        "Rutas óptimas de las dos patrullas, hot spots visitados y puesto base.",
    )

    st.subheader("Síntesis de la cobertura")

    st.write(
        "Las ventanas de atención tienen duraciones entre 85 y 115 minutos. "
        "Cuatro puntos críticos alcanzaron una cobertura del 100 %, mientras "
        "que las coberturas más bajas se registraron en Guasmo Central 02 "
        "(52,23 %), Guasmo Norte 02 (54,08 %) y Guasmo Centro-Norte 03 "
        "(54,70 %)."
    )

    c1, c2 = st.columns(2)

    with c1:
        st.subheader("Duración de las ventanas")
        st.bar_chart(
            resultados.set_index("Punto crítico")[["Ventana (min)"]],
            horizontal=True,
            height=430,
        )

    with c2:
        st.subheader("Cobertura obtenida")
        st.bar_chart(
            resultados.set_index("Punto crítico")[["Cobertura (%)"]],
            horizontal=True,
            height=430,
        )

    st.subheader("Resultados por punto crítico")

    seleccionados = st.multiselect(
        "Puntos incluidos en la tabla:",
        options=resultados["Punto crítico"].tolist(),
        default=resultados["Punto crítico"].tolist(),
        key="resumen_puntos_criticos",
    )

    tabla_filtrada = resultados[
        resultados["Punto crítico"].isin(seleccionados)
    ].copy()

    tabla_filtrada["Cobertura (min)"] = tabla_filtrada["Cobertura (min)"].map(
        lambda x: f"{x:.2f}"
    )
    tabla_filtrada["Cobertura (%)"] = tabla_filtrada["Cobertura (%)"].map(
        lambda x: f"{x:.2f} %"
    )

    st.dataframe(
        tabla_filtrada,
        hide_index=True,
        use_container_width=True,
    )

    st.subheader("Dimensión computacional")

    resumen = pd.DataFrame(
        {
            "Indicador": [
                "Arcos factibles",
                "Variables",
                "Restricciones",
                "Mejor cota",
                "Tiempo de ejecución",
            ],
            "Resultado": [
                "83",
                "262",
                "343",
                "803,99 min",
                "580,65 s",
            ],
        }
    )

    st.dataframe(
        resumen,
        hide_index=True,
        use_container_width=True,
    )

    st.subheader("Lectura general")

    st.write(
        "Las dos patrullas visitaron los diez puntos críticos, por lo que el "
        "indicador HS alcanzó el 100 %. La cobertura temporal no llegó al total "
        "disponible debido a los tiempos de desplazamiento y a la coincidencia "
        "entre distintas ventanas de atención. La brecha final de 0,979 % se "
        "mantuvo por debajo de la tolerancia establecida del 1 %."
    )


# ============================================================
# 6. CONCLUSIONES
# ============================================================



elif seccion == "Conclusiones":
    st.header("6. Conclusiones")

    st.success(
        "Con dos patrullas fue posible visitar los diez puntos críticos y "
        "alcanzar una cobertura temporal total de 796,20 minutos."
    )

    st.markdown(
        r"""
        1. El modelo integró correctamente las decisiones de ruta y permanencia.
        2. El indicador de puntos visitados fue $\mathrm{HS}=100\%$.
        3. La cobertura temporal fue $\mathrm{TW}=76{,}93\%$.
        4. No se detectaron solapamientos operativamente significativos.
        5. La brecha final de $0{,}979\%$ quedó por debajo de la tolerancia del
           $1\%$.
        6. La coincidencia de las rutas se debe a que el objetivo no penaliza
           la distancia ni exige diversificación territorial.
        """
    )

    st.subheader("Extensiones propuestas")

    st.markdown(
        """
        - Sustituir los puntos sintéticos por hot spots obtenidos de la base de
          muertes violentas de 2023.
        - Incorporar tiempos de viaje sobre la red vial real.
        - Exigir una duración mínima de servicio.
        - Añadir un segundo objetivo para minimizar la distancia recorrida.
        - Incluir gráficos históricos y territoriales en la sección de análisis
          de datos.
        """
    )
