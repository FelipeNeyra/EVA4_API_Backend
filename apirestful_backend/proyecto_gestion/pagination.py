from rest_framework.pagination import PageNumberPagination

class PaginacionEstandar(PageNumberPagination):
    page_size = 6
    page_size_query_params = 'page_size'
    max_page_size = page_size