# --- Modelos de Clases (Bases) ---
from .models import Categoria, Etiqueta, Evento
from django.contrib.auth.models import User
from rest_framework.validators import UniqueValidator

# --- Importaciones para autenticación y registro ---
from rest_framework import serializers
from django.contrib.auth.password_validation import validate_password

# -- Serializadores de Categoria y Etiqueta
class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = '__all__'
        extra_kwargs = {
            "nombre": {
                "error_messages": {
                    "blank": "El campo no puede estar vacío",
                    "required": "El nombre de usuario es obligatorio",
                }
            }
        }

class EtiquetaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Etiqueta
        fields = '__all__'
        extra_kwargs = {
            "nombre": {
                "error_messages": {
                    "blank": "El campo no puede estar vacío",
                    "required": "El nombre de usuario es obligatorio",
                }
            }
        }

# -- Serializador de Eventos
# Los detalles anidados complementan los IDs y son únicamente de salida.
class EventoSerializer(serializers.ModelSerializer):
    categoria_detalle = CategoriaSerializer(source='categoria', read_only=True)
    etiquetas_detalle = EtiquetaSerializer(source='etiquetas', many=True, read_only=True)

    class Meta:
        model = Evento
        fields = ['id', 'titulo', 'descripcion', 'lugar', 'categoria', 'categoria_detalle', 'etiquetas', 'etiquetas_detalle', 'organizador']
        extra_kwargs = {
            "titulo": {
                "error_messages": {
                    'blank': 'El campo no puede estar vacío',
                }
            },
            "descripcion": {
                "error_messages": {
                    'blank': 'El campo no puede estar vacío',
                }
            },
            "lugar": {
                "error_messages": {
                    'blank': 'El campo no puede estar vacío',
                }
            }
        }
        # La propiedad del evento se obtiene del token, nunca de la entrada JSON.
        read_only_fields = ["organizador"]

# -- Serializadores de Registro y Usuario --
class RegistroSerializer(serializers.ModelSerializer):
    # La contraseña se valida y nunca se incluye en la respuesta.
    password = serializers.CharField(
        write_only=True, 
        validators=[validate_password],
        error_messages={
            "blank": "Debes ingresar una contraseña",
            "required": "La contraseña es obligatoria",
        }
    )
    
    password2 = serializers.CharField(
        write_only=True, 
        label="Repetir Contraseña", 
        error_messages={
            "blank": "Debes rellenar o repetir tu contraseña de nuevo",
            "required": "Debes confirmar tu contraseña",
        }
    )

    class Meta:
        model = User
        fields = ["id", "username", "email", "password", "password2"]
        extra_kwargs = {
            "username": {
                "error_messages": {
                    "blank": "El campo no puede estar vacío",
                    "required": "El nombre de usuario es obligatorio",
                },
                "validators": [
                    UniqueValidator(
                        queryset=User.objects.all(),
                        message="Este nombre de usuario ya está en uso."
                    )
                ]
            },
            "email": {
                "validators": [
                    UniqueValidator(
                        queryset=User.objects.all(),
                        message="Este correo de usuario ya está en uso."
                    )
                ]
            }
        }

    def validate(self, attrs):
        # Rechaza el registro si la confirmación no coincide.
        if attrs["password"] != attrs["password2"]:
            raise serializers.ValidationError({"password2": "Las contraseñas no coinciden."})
        return attrs

    def create(self, validated_data):
        validated_data.pop("password2")
        # create_user aplica el hash de Django antes de persistir la contraseña.
        return User.objects.create_user(**validated_data) # create_user: Cifra la contraseña

class UsuarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username", "email"]