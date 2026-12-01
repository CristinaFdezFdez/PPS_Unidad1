
# PPS_Unidad1

Práctica de evaluación de la Unidad 1 del módulo Puesta en Producción Segura, correspondiente al curso de Especialización en Ciberseguridad.

## Objetivo

Realizar diferentes ejercicios de programación con Python 3, trabajar con funciones y comprobar su funcionamiento mediante pruebas automáticas.

## Contenido

- **Ejercicio 1:** Clasificación de lenguajes de programación.
- **Ejercicio 2:** Comprobación y conversión de números binarios a decimal.
- **Ejercicio 3:** Comprobación de rangos y pertenencia a listas.
- **Ejercicio 4:** Pruebas unitarias utilizando unittest.
- **Ejercicio 5:** Pruebas automáticas utilizando pytest.

## Estructura del proyecto

```text
PPS_Unidad1/
├── src/
│   └── pps_unidad1/
│       ├── __init__.py
│       ├── binario.py
│       └── lista.py
├── tests/
│   ├── __init__.py
│   ├── test_unittest.py
│   └── test_pytest.py
├── lenguajes.pdf
├── .gitignore
├── requirements.txt
├── README.md
└── LICENSE
```

## Requisitos

- Python 3
- pytest
- Git

## Instalación

Clonar el repositorio:

```bash
git clone https://github.com/CristinaFdezFdez/PPS_Unidad1.git
cd PPS_Unidad1
```

Crear y activar un entorno virtual:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Instalar las dependencias:

```bash
pip install -r requirements.txt
```

## Ejecución de los programas

Ejecutar el programa de números binarios:

```bash
python src/pps_unidad1/binario.py
```

Ejecutar el programa de listas:

```bash
python src/pps_unidad1/lista.py
```

## Ejecución de las pruebas

Con unittest:

```bash
python -m unittest discover -s tests
```

Con pytest:

```bash
pytest
```

## Repositorio

https://github.com/CristinaFdezFdez/PPS_Unidad1

## Autora

Cristina Fernández

Módulo: Puesta en Producción Segura  
Curso: Especialización en Ciberseguridad
