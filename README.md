# 📊 Estado de Resultados Operativo

Dashboard interactivo para análisis financiero multianual desarrollado con Streamlit.

## 🚀 Características

- **Análisis Financiero Completo**: Visualización de ingresos, costos, gastos e impuestos
- **KPIs Principales**: 
  - Margen Bruto, Operativo y Neto
  - Utilidad Neta
  - CAGR (Tasa de Crecimiento Anual Compuesta)
  - Comparaciones año sobre año
- **Simulador de Escenarios**: Modela el impacto de cambios en ingresos, costos y gastos
- **Visualizaciones Interactivas**: Gráficos de barras, líneas y comparativos
- **Múltiples Vistas**: Global, por categoría y por subcategoría

## 📋 Requisitos

- Python 3.8+
- Streamlit
- Pandas
- NumPy
- Plotly
- openpyxl

## 🛠️ Instalación

1. Clona este repositorio:
```bash
git clone https://github.com/TU_USUARIO/TU_REPO.git
cd TU_REPO
```

2. Instala las dependencias:
```bash
pip install -r requirements.txt
```

## 🎯 Uso

1. Ejecuta la aplicación:
```bash
streamlit run app_edo_res.py
```

2. Carga un archivo Excel con la estructura requerida:
   - **Hoja "Edo_Resultados"**: Año, Categoria, Subcategoria, Monto
   - **Hoja "Metadatos"**: Información descriptiva
   - **Hoja "Parametros"**: Configuraciones

3. Explora los KPIs, gráficos y usa el simulador de escenarios

## 📊 Estructura del Proyecto

```
.
├── app_edo_res.py          # Aplicación principal
├── requirements.txt        # Dependencias
├── .gitignore             # Archivos excluidos de git
└── README.md              # Este archivo
```

## 🎨 Características Destacadas

### Simulador de Escenarios
Ajusta los porcentajes de cambio en:
- Ingresos
- Costos
- Gastos

Y observa el impacto inmediato en la utilidad neta y márgenes.

### Análisis de Tendencias
- Comparación automática año sobre año
- Cálculo de CAGR para medir crecimiento a largo plazo
- Visualización de participación porcentual por categoría

## 👨‍💻 Autor

**SynAppsSys**  
© 2025 - Modelo financiero operativo multianual

## 📄 Licencia

Este proyecto es de uso privado.
