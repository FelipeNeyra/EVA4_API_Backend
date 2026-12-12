# --- Modelos de Clases (Bases) ---
from .models import Categoria, Etiqueta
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

# -- Serializadores de Registro y Usuario --
class RegistroSerializer(serializers.ModelSerializer):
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
        if attrs["password"] != attrs["password2"]:
            raise serializers.ValidationError({"password2": "Las contraseñas no coinciden."})
        return attrs

    def create(self, validated_data):
        validated_data.pop("password2")
        return User.objects.create_user(**validated_data) # create_user: Cifra la contraseña

class UsuarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username", "email"]