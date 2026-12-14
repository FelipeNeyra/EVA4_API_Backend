from rest_framework.pagination import PageNumberPagination

class PaginacionEstandar(PageNumberPagination):
    # Tamaño inicial y parámetro configurable, limitado para controlar la carga.
    page_size = 6
    page_size_query_param = 'page_size'
    max_page_size = 50