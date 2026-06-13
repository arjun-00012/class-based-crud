from django.urls import path

from .views import (
    EmployeeListView,
    EmployeeDetailView,
    EmployeeCreateView,
    EmployeeUpdateView,
    EmployeeDeleteView,
)

urlpatterns = [
    path('', EmployeeListView.as_view(), name='employee_list'),

    path('detail/<int:pk>/',
         EmployeeDetailView.as_view(),
         name='employee_detail'),

    path('add/',
         EmployeeCreateView.as_view(),
         name='employee_add'),

    path('update/<int:pk>/',
         EmployeeUpdateView.as_view(),
         name='employee_update'),

    path('delete/<int:pk>/',
         EmployeeDeleteView.as_view(),
         name='employee_delete'),
]