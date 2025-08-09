from django.db import models

class Usuario(models.Model):
    email = models.EmailField(unique=True)
    username = models.CharField(max_length=150, unique=True)
    password = models.CharField(max_length=128)
    telefono = models.CharField(max_length=15, blank=True)
    direccion = models.TextField(blank=True)

    def __str__(self):
        return self.username

class Destino(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    pais = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre

class PaqueteTuristico(models.Model):
    titulo = models.CharField(max_length=200)
    descripcion = models.TextField()
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    fecha_inicio = models.DateField()
    fecha_fin = models.DateField()
    imagen = models.ImageField(upload_to='paquetes/')
    destino = models.ForeignKey(Destino, related_name='paquetes', on_delete=models.CASCADE)

    def __str__(self):
        return self.titulo

class Reserva(models.Model):
    usuario = models.ForeignKey(Usuario, related_name='reservas', on_delete=models.CASCADE)
    paquete_turistico = models.ForeignKey(PaqueteTuristico, related_name='reservas', on_delete=models.CASCADE)
    fecha_reserva = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Reserva de {self.usuario.username} para {self.paquete_turistico.titulo}'

class Pago(models.Model):
    reserva = models.ForeignKey(Reserva, related_name='pagos', on_delete=models.CASCADE)
    monto = models.DecimalField(max_digits=10, decimal_places=2)
    fecha_pago = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Pago de {self.monto} para la reserva {self.reserva.id}'

class Soporte(models.Model):
    usuario = models.ForeignKey(Usuario, related_name='soportes', on_delete=models.CASCADE)
    mensaje = models.TextField()
    fecha_contacto = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Soporte de {self.usuario.username}'