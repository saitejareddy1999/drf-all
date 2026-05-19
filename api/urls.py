from django.urls import path,include
from employee import views as employee_views
from rest_framework.routers import DefaultRouter
router = DefaultRouter()
router.register(r'employees', employee_views.EmployeeView, basename='employee')
urlpatterns = [
    # path('employees/',employee_views.EmployeeView.as_view(),name='employee-list'),
    # path("employees/<int:pk>/",employee_views.EmployeeDetailView.as_view(),name='employee-detail'),
    path('', include(router.urls)),
]