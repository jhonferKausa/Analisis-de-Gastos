ANALISIS DE GASTOS

Descripción general:
    La API de Análisis de Gastos Inteligente permite registrar, clasificar y analizar los gastos e ingresos personales de los usuarios.
    Proporciona reportes automáticos por categoría, mes y tipo de gasto, y detecta comportamientos financieros atípicos (como gastos
     excesivos en un mes determinado).

El sistema esta diseñado bajo una arquitectura modular que separa:
    - La lógica de negocio (servicios y validaciones),
    - El acceso a datos (DAO),
    - Y la exposición de endpoints REST mediante Flask.

Objetivos

    Objetivo general:
        Desarrollar un backend modular en Flask que gestione transacciones financieras y genere análisis automatizados de gastos e ingresos.

    Objetivos específicos:

        - Permitir CRUD completo de usuarios, categorías y transacciones.
        - Calcular balances mensuales y anuales.
        - Detectar gastos atípicos o superiores al promedio.
        - Generar reportes JSON por usuario, fecha y categoría.
        - Documentar los endpoints de la API para su consumo desde cualquier frontend.

Alcance del proyecto

    El sistema abarcará:

        - Gestión de usuarios (autenticación básica).
        - Gestión de categorías de gastos e ingresos.
        - Registro de transacciones con tipo, monto y fecha.
        - Cálculo de estadísticas y reportes.
        - Documentación en README y pruebas locales con Postman.

    No incluye, por ahora:

        - Interfaz gráfica (frontend).
        - Módulos de IA o predicción avanzada.
        - Persistencia en la nube (opcional a futuro).

Requerimientos

    Funcionales:

        - Registrar, actualizar, listar y eliminar usuarios.
        - Registrar transacciones (ingresos/gastos).
        - Calcular balance general por usuario y mes.
        - Filtrar transacciones por categoría, tipo y rango de fechas.
        - Generar reportes de gasto por categoría.
        - Detectar gastos atípicos (por encima de la media mensual).
        - Consultar los “top 3” gastos del mes.

    No funcionales:

        - Arquitectura modular (separación DAO / servicios / rutas).
        - API RESTful con formato JSON.
        - Base de datos relacional (MySQL o SQLite).
        - Código limpio y documentado (PEP8).
        - Pruebas unitarias de los módulos principales.

Arquitectura del Sistema

    Análisis de Gastos/ 
    │
    ├── api/ 
    │   ├── rutas/ -- respectivas rutas --
    │   ├── __init__.py
    │   └── app.py                         
    │
    ├── dao/  
    │   ├── __init__.py
    │   ├── categoria_dao.py            
    │   ├── transaccion_dao.py 
    │   └── usuario_dao.py               
    │
    ├── database/ 
    │   ├── __init__.py
    │   └── conexion_db.py 
    │
    ├── modelos/ 
    │   ├── __init__.py
    │   ├── categoria.py            
    │   ├── transaccion.py 
    │   └── usuario.py 
    │
    ├── servicios/
    │   ├── __init__.py
    │   ├── categoria_servicio.py      
    │   ├── transaccion_servicio.py 
    │   └── usuario_servicio.py
    │

    ├── test/          
    │   └── --- respectivas pruebas ---                 
    │
    ├── utils/ 
    │   ├── __init__.py
    │   ├── validaciones.py            
    │   └── helpers.py  
    │ 
    └── README.md

Modelo Entidad-Relación

Diagrama de Clases

Diagrama de Casos de Uso

Endpoints iniciales