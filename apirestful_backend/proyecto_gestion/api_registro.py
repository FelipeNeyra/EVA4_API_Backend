# --- Módulos de Rest Framework
from rest_framework import filters, viewsets, generics, permissions

# --- Paginación 
# from .pagination import PaginacionEstandar

# --- Modelos de Clases (Bases) ---
# from .models import Categoria, Tecnologia, Proyecto

# --- Serializadores de Objetos ---
# from .serializers import CategoriaSerializer, TecnologiaSerializer, ProyectoSerializer, RegistroSerializer, UsuarioSerializer
# --- Serializadores de registro de usuario ---
from .serializers import RegistroSerializer, UsuarioSerializer

class RegistroViewSet(generics.CreateAPIView):
    serializer_class = RegistroSerializer
    permission_classes = [permissions.AllowAny]

class PerfilView(generics.RetrieveAPIView):
    serializer_class = UsuarioSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user