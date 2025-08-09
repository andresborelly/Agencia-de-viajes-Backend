from django.test import TestCase
from .models import PaqueteTuristico, Reserva, Pago, Soporte, Destino
from rest_framework import status
from rest_framework.test import APIClient

class PaqueteTuristicoTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.destino = Destino.objects.create(nombre='Destino Test', descripcion='Descripción del destino')
        self.paquete = PaqueteTuristico.objects.create(
            titulo='Paquete Test',
            descripcion='Descripción del paquete',
            precio=100.0,
            fecha_inicio='2023-01-01',
            fecha_fin='2023-01-10',
            imagen='imagen_test.jpg',
            destino=self.destino
        )

    def test_create_paquete_turistico(self):
        response = self.client.post('/tours/paquetes/', {
            'titulo': 'Nuevo Paquete',
            'descripcion': 'Descripción del nuevo paquete',
            'precio': 150.0,
            'fecha_inicio': '2023-02-01',
            'fecha_fin': '2023-02-10',
            'imagen': 'nueva_imagen.jpg',
            'destino_id': self.destino.id
        })
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_get_paquete_turistico(self):
        response = self.client.get(f'/tours/paquetes/{self.paquete.id}/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['titulo'], self.paquete.titulo)

class ReservaTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.paquete = PaqueteTuristico.objects.create(
            titulo='Paquete Test',
            descripcion='Descripción del paquete',
            precio=100.0,
            fecha_inicio='2023-01-01',
            fecha_fin='2023-01-10',
            imagen='imagen_test.jpg',
            destino=Destino.objects.create(nombre='Destino Test', descripcion='Descripción del destino')
        )

    def test_create_reserva(self):
        response = self.client.post('/tours/reservas/', {
            'paquete_turistico': self.paquete.id,
            'nombre_cliente': 'Cliente Test',
            'numero_personas': 2,
            'fecha_reserva': '2023-01-05'
        })
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

class PagoTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.reserva = Reserva.objects.create(
            paquete_turistico=PaqueteTuristico.objects.create(
                titulo='Paquete Test',
                descripcion='Descripción del paquete',
                precio=100.0,
                fecha_inicio='2023-01-01',
                fecha_fin='2023-01-10',
                imagen='imagen_test.jpg',
                destino=Destino.objects.create(nombre='Destino Test', descripcion='Descripción del destino')
            ),
            nombre_cliente='Cliente Test',
            numero_personas=2,
            fecha_reserva='2023-01-05'
        )

    def test_create_pago(self):
        response = self.client.post('/tours/pagos/', {
            'reserva': self.reserva.id,
            'monto': 100.0,
            'metodo_pago': 'Tarjeta'
        })
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

class SoporteTests(TestCase):
    def setUp(self):
        self.client = APIClient()

    def test_create_soporte(self):
        response = self.client.post('/tours/soportes/', {
            'nombre': 'Cliente Test',
            'email': 'cliente@test.com',
            'mensaje': 'Necesito ayuda con mi reserva.'
        })
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)