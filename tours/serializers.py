from rest_framework import serializers
from .models import Usuario, Destino, PaqueteTuristico, Reserva, Pago, Soporte
from django.contrib.auth.password_validation import validate_password
from rest_framework.validators import UniqueValidator


class CustomUserCreateSerializer(serializers.ModelSerializer):
    email = serializers.EmailField(
        required=True,
        validators=[UniqueValidator(queryset=Usuario.objects.all())]
    )
    username = serializers.CharField(
        required=True,
        validators=[UniqueValidator(queryset=Usuario.objects.all())]
    )
    password = serializers.CharField(
        write_only=True,
        required=True,
        validators=[validate_password]
    )

    class Meta:
        model = Usuario
        fields = ('id', 'email', 'username', 'password', 'telefono', 'direccion')

    def create(self, validated_data):
        return Usuario.objects.create_user(
            email=validated_data['email'],
            username=validated_data['username'],
            password=validated_data['password'],
            telefono=validated_data.get('telefono', ''),
            direccion=validated_data.get('direccion', '')
        )

class UsuarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Usuario
        fields = '__all__'

class DestinoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Destino
        fields = '__all__'


class PaqueteTuristicoSerializer(serializers.ModelSerializer):
    destino = DestinoSerializer(read_only=True)
    destino_id = serializers.PrimaryKeyRelatedField(queryset=Destino.objects.all(), source='destino', write_only=True)

    class Meta:
        model = PaqueteTuristico
        fields = ['id', 'titulo', 'descripcion', 'precio', 'fecha_inicio', 'fecha_fin', 'imagen', 'destino', 'destino_id']


class ReservaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reserva
        fields = '__all__'


class PagoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pago
        fields = '__all__'


class SoporteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Soporte
        fields = '__all__'