from django.urls import path
from . import views
urlpatterns = [
    path('',views.home,name='home'),
    path('ai_prediction',views.ai_prediction,name='predict'),
    path('employes',views.employes,name='employee_list'),
    path('department_trends',views.department_trends,name='dept_trends'),

    #for api
    path("employee_data_insert",views.employee_data_insert,name="employee_data_insert"),
    path("employee_data_delete",views.employee_data_delete,name="employee_data_delete"),

    #post method api
    path("get_username",views.get_username,name="get_username"),
]
