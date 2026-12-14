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
            # La categoría permanece disponible mientras tenga eventos asociados.
            return Response(
                {"detail": "No se puede eliminar esta categoría porque está asociada con eventos existentes."},
                status=status.HTTP_409_CONFLICT
            )
        return Response(status=status.HTTP_204_NO_CONTENT)

class EtiquetaViewSet(generics.ListCreateAPIView):
    # El contrato expone únicamente el listado y la creación de etiquetas.
    queryset = Etiqueta.objects.order_by('nombre')
    serializer_class = EtiquetaSerializer

class EventoViewSet(viewsets.ModelViewSet):
    # Búsqueda textual y ordenamiento sobre los campos permitidos.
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
        # Reduce consultas al incluir relaciones usadas por el serializer.
        queryset = Evento.objects.select_related('categoria').prefetch_related('etiquetas')

        # Ignora categorías no numéricas para no aplicar filtros inválidos.
        categoria = self.request.query_params.get('categoria')
        if categoria and categoria.isdigit():
            queryset = queryset.filter(categoria_id=categoria)

        ids = [int(x) for x in self.request.query_params.getlist('etiquetas') if x.isdigit()]
        for etiqueta_id in ids:
            queryset = queryset.filter(tecnologias=etiqueta_id)

        mios = self.request.query_params.get('mios')
        page_size = self.request.query_params.get('page_size')
        print(page_size)
        # Sin autenticación, mios=1 no restringe el listado público.
        if mios == '1' and self.request.user.is_authenticated:
            queryset = queryset.filter(organizador=self.request.user.username)

        return queryset

    def perform_create(self, serializer):
        # El organizador siempre se deriva de la identidad autenticada.
        serializer.save(organizador=self.request.user.username)

class RegistroViewSet(generics.CreateAPIView):
    serializer_class = RegistroSerializer
    # El registro es público; las credenciales se validan en el serializer.
    permission_classes = [permissions.AllowAny]

class PerfilView(generics.RetrieveAPIView):
    serializer_class = UsuarioSerializer
    # El perfil solo puede consultarse usando una identidad autenticada.
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user