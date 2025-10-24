from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import ProgresoUsuario

@login_required
def panel_progreso(request):
    # Obtiene todos los registros de progreso del usuario actual
    progreso_por_modulo = ProgresoUsuario.objects.filter(usuario=request.user)
    
    # También puedes obtener todos los módulos para mostrar los que no ha empezado
    modulos_disponibles = Modulo.objects.all()
    
    context = {
        'progreso_por_modulo': progreso_por_modulo,
        'modulos_disponibles': modulos_disponibles
    }
    return render(request, 'estudiantes/panel_progreso.html', context)