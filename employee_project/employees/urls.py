from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import (
    EmployeeListView,
    EmployeeCreateView,
    EmployeeUpdateView,
    EmployeeDeleteView
)

from .api_views import EmployeeViewSet


# API Router
router = DefaultRouter()
router.register('employees', EmployeeViewSet)


urlpatterns = [

    # HTML CRUD URLs
    path('', EmployeeListView.as_view(), name='employee_list'),

    path('add/', EmployeeCreateView.as_view(), name='employee_add'),

    path('<int:pk>/edit/', EmployeeUpdateView.as_view(), name='employee_edit'),

    path('<int:pk>/delete/', EmployeeDeleteView.as_view(), name='employee_delete'),

    # REST API URLs
    path('api/', include(router.urls)),
]