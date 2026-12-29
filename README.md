# Amazon E-commerce Analytics

Este repositorio presenta un análisis integral de comercio electronico [Amazon E-commerce](https://www.kaggle.com/datasets/sharmajicoder/amazon-e-commerce) simulando un rol de analista de datos independiente, equipo de BI o consultoria externa. El proyecto aborda desafios reales del comercio electronico como la exploración de grandes volúmenes de información, análisis de comportamiento de compra, identificación de patrones de consumo y generación de insights orientados a la toma de decisiones.

A través de Python, Pandas, SQL y Power BI, se desarrolla un flujo de trabajo completo que abarca desde la exploración y transformación de datos hasta la visualización y comunicación de resultados. 

---

#### Objetivo general

Analizar el rendimiento comercial y operativo de una plataforma de comercio electrónico mediante técnicas de limpieza, transformación y análisis de datos, con el propósito de identificar patrones de ventas, comportamiento de clientes, desempeño de productos, eficiencia logística y factores asociados a las devoluciones.

#### Resultado esperado

Un conjunto de indicadores, consultas SQL, análisis exploratorio en Python y un dashboard interactivo en Power BI que permita apoyar la toma de decisiones empresariales.

---
### Arquitectura del proyecto

```text
ecommerce_analytics/
│
├── data/
│   ├── raw/
│   │   ├── amazon_ecommerce_1M.csv
│   │   ├── costos_variables.csv
│   │   └── costos_fijos_mensuales.csv
│   │
│   ├── processed/
│   │ 
│   └── final/
│
├── notebooks/
│   ├── analisis_inicial.ipynb
│   ├── exploracion_costes.ipynb
│   ├── exploracion_costos_fijos.ipynb
│   └── exploracion.ipynb
│
├── src/
│   ├── extract.py
│   ├── load.py
│   ├── main.py
│   ├── transform.py
│   └── utils.py
│   
├── README.md
└── requirements.txt
```