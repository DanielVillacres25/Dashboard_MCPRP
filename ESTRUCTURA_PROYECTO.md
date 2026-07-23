# Organización de los archivos adicionales

Estos archivos están preparados para copiarse dentro de la raíz del repositorio
`Dashboard_MCPRP`.

```text
Dashboard_MCPRP/
├── app.py
├── requirements.txt
├── README.md
├── Imagenes/
├── notebooks/
│   ├── 01_preparacion_datos_MCPRP_Guayaquil_2023.ipynb
│   ├── 02_modelo_MCPRP_10_hotspots_2_patrullas.ipynb
│   └── 03_modelo_MCPRP_18_hotspots_5_patrullas.ipynb
├── datos/
│   ├── geoespaciales/
│   │   ├── Circuitos_final.gpkg
│   │   └── limites_guayaquil/
│   │       ├── DP_Guayaquil.cpg
│   │       ├── DP_Guayaquil.dbf
│   │       ├── DP_Guayaquil.prj
│   │       ├── DP_Guayaquil.qmd
│   │       ├── DP_Guayaquil.shp
│   │       └── DP_Guayaquil.shx
│   └── red_vial/
│       └── red_vial_guasmo.graphml
├── modelo/
│   └── MCPRP_modelo.lp
├── resultados/
│   └── rutas_optimas_sobre_calles.gpkg
├── documentacion/
│   └── Informe_MCPRP_Guasmo.pdf
├── referencias/
│   └── README.md
└── referencias_locales/
    └── Keskin_et_al_2012_IMCPRP.pdf
```

## Descripción

- `notebooks/`: preparación de datos y resolución de las instancias.
- `datos/geoespaciales/`: límites, circuitos y capas espaciales.
- `datos/red_vial/`: grafo vial empleado para los desplazamientos.
- `modelo/`: exportación del modelo matemático en formato LP.
- `resultados/`: capas espaciales generadas por la optimización.
- `documentacion/`: informe académico del proyecto.
- `referencias/`: cita bibliográfica de la fuente metodológica.
- `referencias_locales/`: documentos de consulta personal no publicados en GitHub.

## Nota

El archivo del artículo de Keskin et al. se incluye en la descarga para consulta
personal, pero `.gitignore` evita que sea agregado al repositorio público.
