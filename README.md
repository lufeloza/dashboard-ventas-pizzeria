# Dashboard de Ventas Inteligente - Pizzería 🍕

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.20+-red.svg)
![Pandas](https://img.shields.io/badge/Pandas-2.0+-green.svg)
![Plotly](https://img.shields.io/badge/Plotly-5.0+-orange.svg)

Un dashboard analítico profesional de nivel "Portfolio Elite" diseñado para analizar y visualizar ventas de una pizzería. Este proyecto demuestra buenas prácticas de arquitectura de software, uso de bibliotecas de análisis de datos y creación de interfaces modernas.

## 🌟 Características Destacadas

1. **Arquitectura Modular**: Separación clara entre la lógica de procesamiento de datos (`data_manager.py`) y la interfaz de usuario (`main.py`).
2. **Carga Dinámica de Datos**: Posibilidad de utilizar datos simulados generados al vuelo o cargar tus propios archivos (CSV o Excel).
3. **Smart Analytics**: Motor de *"Insights Automáticos"* que detecta el producto estrella, la categoría más rentable y el día de mayor demanda sin necesidad de intervención manual.
4. **UI Premium (Estilo Glassmorphism)**: Diseño pulido con fuentes personalizadas, fondos en gradiente oscuro y elementos de cristal esmerilado translúcido para las métricas clave.
5. **Calidad de Datos**: Sistema de validación de esquemas antes de procesar archivos externos.

## 🛠️ Tecnologías Empleadas

- **Python**: Lenguaje base.
- **Pandas**: Procesamiento pesado y agregación de datos (ETL).
- **Plotly Express**: Representación visual interactiva.
- **Streamlit**: Framework ágil para transformar scripts de datos en aplicaciones web.
- **Pytest**: Entorno para pruebas unitarias enfocadas en los TDD sobre la generación de datos.

## 🚀 Instalación y Uso Local

Sigue los siguientes pasos para correr el proyecto en tu máquina local.

**1. Clonar el repositorio y acceder a la carpeta:**
```bash
# Navegar a la carpeta del proyecto
cd proyecto_facturas
```

**2. Instalar las dependencias (se recomienda un entorno virtual):**
```bash
pip install -r requirements.txt
```

**3. Lanzar la aplicación:**
```bash
streamlit run main.py
```

El navegador debería abrirse automáticamente apuntando a `http://localhost:8501`.

## 🧪 Testing

Para asegurar la calidad del módulo de datos, ejecuta la suite de pruebas:
```bash
pytest test_main.py -v
```

## 📂 Archivos del Proyecto

*   `main.py`: Punto de entrada de la app web de Streamlit, define el layout, controles y gráficas principales.
*   `data_manager.py`: Controlador de lógica de negocio, generador de dummy data, validación y extracción de insights.
*   `test_main.py`: Batería de tests unitarios garantizando la exactitud de generación y cálculo.
*   `requirements.txt`: Lista de paquetes empaquetada lista para instalarse.

## 🖼️ Muestra del Dashboard en Acción

A continuación puedes ver cómo luce el dashboard con datos reales y su diseño Dark/Glassmorphism.

### Interfaz Principal
![Panel General](captura_dashboard.png)

### Navegación y Filtros (Demo)
![Animación del Dashboard](demo_dashboard.gif)

---
**Elaborado como un proyecto de Portfolio de alto nivel técnico.**
