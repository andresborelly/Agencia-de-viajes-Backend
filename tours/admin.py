from django.contrib import admin
from .models import Usuario, Destino, PaqueteTuristico, Reserva, Pago, Soporte

admin.site.register(Usuario)
admin.site.register(Destino)
admin.site.register(PaqueteTuristico)
admin.site.register(Reserva)
admin.site.register(Pago)
admin.site.register(Soporte)