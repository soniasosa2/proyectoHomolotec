from django.urls import path
from usuarios import views

urlpatterns = [
    path('', views.landing, name='landing'),
    path('login/', views.index, name='login'),
    path('cerrar-sesion/', views.cerrar_sesion, name='cerrar_sesion'),
    path('activar-cuenta/', views.activar_cuenta, name='activar_cuenta'),
    path('verificar-codigo/', views.verificar_codigo, name='verificar_codigo'),
    path('registro-exitoso/', views.registro_exitoso, name='registro_exitoso'),
]