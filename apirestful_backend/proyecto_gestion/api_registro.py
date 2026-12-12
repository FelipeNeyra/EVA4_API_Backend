# --- Módulos de Rest Framework
from rest_framework import filters, viewsets, generics, permissions
from rest_framework.response import Response

# --- Paginación 
from .pagination import PaginacionEstandar

# --- Modelos de Clases (Bases) ---
from .models import Categoria, Etiqueta

# --- Serializadores de Objetos ---
from .serializers import CategoriaSerializer, EtiquetaSerializer
# --- Serializadores de registro de usuario ---
from .serializers import RegistroSerializer, UsuarioSerializer

class CategoriaViewSet(viewsets.ModelViewSet):
    queryset = Categoria.objects.order_by('nombre')
    serializer_class = CategoriaSerializer

class EtiquetaViewSet(viewsets.ModelViewSet):
    queryset = Etiqueta.objects.order_by('nombre')
    serializer_class = EtiquetaSerializer

class RegistroViewSet(generics.CreateAPIView):
    serializer_class = RegistroSerializer
    permission_classes = [permissions.AllowAny]

class PerfilView(generics.RetrieveAPIView):
    serializer_class = UsuarioSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user