from rest_framework import permissions

class EsOrganizadorOrReadOnly(permissions.BasePermission):
    message = "Acceso indebido: No eres el organizador de este recurso."

    def has_object_permission(self, request, view, obj):
        # Las consultas seguras son públicas; las escrituras requieren ser dueño.
        if request.method in permissions.SAFE_METHODS:
            return True
        
        return bool(request.user and request.user.is_authenticated and obj.organizador == request.user.username)
