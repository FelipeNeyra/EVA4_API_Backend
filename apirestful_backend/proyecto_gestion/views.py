from django.http import JsonResponse

#JSON de repuesta para Respuestas HTTP 400
def custom404(request, exception=None):
    return JsonResponse(
        {
            "detail": "No se ha podido procesar la solicitud hacía la ruta escogida",
            "Código de Error": 404
        },
        status=404
    )

