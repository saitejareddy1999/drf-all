from rest_framework.pagination import PageNumberPagination,LimitOffsetPagination




class EmployeePageNumberPagination(PageNumberPagination):

    page_size = 2

class EmployeeLimitOffsetPagination(LimitOffsetPagination):

    default_limit = 5
    max_limit = 50
