from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import PaqueteTuristico, Reserva, Pago, Soporte
from .serializers import PaqueteTuristicoSerializer, ReservaSerializer, PagoSerializer, SoporteSerializer

class PaqueteTuristicoViewSet(viewsets.ModelViewSet):
    queryset = PaqueteTuristico.objects.all()
    serializer_class = PaqueteTuristicoSerializer
    permission_classes = [IsAuthenticated]

class ReservaViewSet(viewsets.ModelViewSet):
    queryset = Reserva.objects.all()
    serializer_class = ReservaSerializer
    permission_classes = [IsAuthenticated]

class PagoViewSet(viewsets.ModelViewSet):
    queryset = Pago.objects.all()
    serializer_class = PagoSerializer
    permission_classes = [IsAuthenticated]

class SoporteViewSet(viewsets.ModelViewSet):
    queryset = Soporte.objects.all()
    serializer_class = SoporteSerializer
    permission_classes = [IsAuthenticated]