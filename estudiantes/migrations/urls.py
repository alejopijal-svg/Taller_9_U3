# estudiantes/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('diagnostico/', views.diagnostico_inicial, name='diagnostico'),
    path('tutor_ia/', views.chat_tutor_ia, name='tutor_ia'),
    path('panel_progreso/', views.panel_progreso, name='panel_progreso'),
]