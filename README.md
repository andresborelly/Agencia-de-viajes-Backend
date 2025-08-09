# Proyecto Agencia de Viajes

Este proyecto es una aplicación web desarrollada con Django para gestionar paquetes turísticos, reservas y pagos. A continuación se detallan los archivos y su propósito dentro del proyecto.

## Estructura del Proyecto

```
agencia-viajes-backend
├── manage.py: Script principal para gestionar el proyecto Django.
├── agencia_viajes: Contiene la configuración y las rutas del proyecto.
│   ├── __init__.py: Indica que el directorio es un paquete de Python.
│   ├── settings.py: Configuración del proyecto, incluyendo base de datos y aplicaciones instaladas.
│   ├── urls.py: Define las rutas URL del proyecto.
│   └── wsgi.py: Punto de entrada para servidores WSGI.
├── tours: Aplicación que gestiona los paquetes turísticos.
│   ├── __init__.py: Indica que el directorio es un paquete de Python.
│   ├── admin.py: Registro de modelos en el panel de administración de Django.
│   ├── apps.py: Configuración de la aplicación tours.
│   ├── models.py: Definición de los modelos de datos.
│   ├── serializers.py: Serializadores para transformar modelos a JSON y viceversa.
│   ├── tests.py: Pruebas automatizadas para la aplicación tours.
│   ├── urls.py: Rutas URL específicas para la aplicación tours.
│   └── views.py: Vistas que manejan las solicitudes y respuestas.
├── requirements.txt: Lista de dependencias del proyecto.
└── README.md: Documentación del proyecto.
```

## Instalación

1. Clona el repositorio en tu máquina local.
2. Navega al directorio del proyecto.
3. Crea un entorno virtual y actívalo.
4. Instala las dependencias con el siguiente comando:

```
pip install -r requirements.txt
```

## Ejecución

Para ejecutar el servidor de desarrollo, utiliza el siguiente comando:

```
python manage.py runserver
```

Accede a la aplicación en tu navegador en `http://127.0.0.1:8000/`.

## Contribuciones

Las contribuciones son bienvenidas. Si deseas contribuir, por favor abre un issue o envía un pull request.

## Licencia

Este proyecto está bajo la Licencia MIT.