from django.urls import include, path
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView, TokenVerifyView

# Importar archivo API desde la raíz del proyecto
from . import api_registro

# Variable de almacenamiento de rutas internas (y vistas) de API
router = DefaultRouter()
router.register('categorias', api_registro.CategoriaViewSet, basename='categoria')
#router.register('etiquetas', api_registro.EtiquetaViewSet, basename='etiqueta')
router.register('eventos', api_registro.EventoViewSet, basename='evento')

urlpatterns = [
    path('', include(router.urls)),
    # Autenticación con JWT
    path('auth/register/', api_registro.RegistroViewSet.as_view(), name="registro"),
    path('auth/token/', TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path('auth/token/refresh/', TokenRefreshView.as_view(), name="token_refresh"),
    path('auth/token/verify/', TokenVerifyView.as_view(), name="token_verify"),
    path('auth/profile/', api_registro.PerfilView.as_view(), name="perfil"),
    # Endpoint para etiquetas
    path('etiquetas/', api_registro.EtiquetaViewSet.as_view(), name='etiquetas'),
]