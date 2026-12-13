# --- Módulos de Rest Framework
from rest_framework import filters, viewsets, generics, permissions, status 
from rest_framework.response import Response
from django.db.models import ProtectedError
from django.db import IntegrityError

# --- Permisos de Lectura y Organización (CRUD)
from .permissions import EsOrganizadorOrReadOnly

# --- Paginación 
from .pagination import PaginacionEstandar


# --- Modelos de Clases (Bases) ---
from .models import Categoria, Etiqueta, Evento

# --- Serializadores de Objetos ---
from .serializers import CategoriaSerializer, EtiquetaSerializer, EventoSerializer
# --- Serializadores de registro de usuario ---
from .serializers import RegistroSerializer, UsuarioSerializer

class CategoriaViewSet(viewsets.ModelViewSet):
    queryset = Categoria.objects.order_by('nombre')
    serializer_class = CategoriaSerializer

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        try:
            self.perform_destroy(instance)
        except (ProtectedError, IntegrityError):
            return Response(
                {"detail": "No se puede eliminar esta categoría porque está asociada con eventos existentes."},
                status=status.HTTP_409_CONFLICT
            )
        return Response(status=status.HTTP_204_NO_CONTENT)

class EtiquetaViewSet(viewsets.ModelViewSet):
    queryset = Etiqueta.objects.order_by('nombre')
    serializer_class = EtiquetaSerializer

class EventoViewSet(viewsets.ModelViewSet):
    # Importación de Filtros
    filter_backends = [
        filters.SearchFilter,
        filters.OrderingFilter
    ]
    #Filtros de Búsqueda
    search_fields = ['titulo', 'descripcion', 'lugar']
    #Filtros de Orden
    ordering_fields = ['titulo', 'id']
    ordering = ['titulo']

    # Paginación 
    pagination_class = PaginacionEstandar

    #Serializador
    serializer_class = EventoSerializer

    #Verificador de Permisos
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, EsOrganizadorOrReadOnly]

    def get_queryset(self):
        queryset = Evento.objects.select_related('categoria').prefetch_related('etiquetas')

        categoria = self.request.query_params.get('categoria')
        if categoria and categoria.isdigit():
            queryset = queryset.filter(categoria_id=categoria)

        ids = [int(x) for x in self.request.query_params.getlist('etiquetas') if x.isdigit()]
        for etiqueta_id in ids:
            queryset = queryset.filter(tecnologias=etiqueta_id)

        mios = self.request.query_params.get('mios')
        if mios == '1' and self.request.user.is_authenticated:
            queryset = queryset.filter(organizador=self.request.user.username)

        return queryset

    def perform_create(self, serializer):
        serializer.save(organizador=self.request.user.username)

class RegistroViewSet(generics.CreateAPIView):
    serializer_class = RegistroSerializer
    permission_classes = [permissions.AllowAny]

class PerfilView(generics.RetrieveAPIView):
    serializer_class = UsuarioSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user