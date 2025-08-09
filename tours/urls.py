from django.urls import path
from .views import PaqueteTuristicoList, PaqueteTuristicoDetail, ReservaList, ReservaDetail, PagoList, PagoDetail, SoporteList, SoporteDetail

urlpatterns = [
    path('paquetes/', PaqueteTuristicoList.as_view(), name='paquete-turistico-list'),
    path('paquetes/<int:pk>/', PaqueteTuristicoDetail.as_view(), name='paquete-turistico-detail'),
    path('reservas/', ReservaList.as_view(), name='reserva-list'),
    path('reservas/<int:pk>/', ReservaDetail.as_view(), name='reserva-detail'),
    path('pagos/', PagoList.as_view(), name='pago-list'),
    path('pagos/<int:pk>/', PagoDetail.as_view(), name='pago-detail'),
    path('soportes/', SoporteList.as_view(), name='soporte-list'),
    path('soportes/<int:pk>/', SoporteDetail.as_view(), name='soporte-detail'),
]