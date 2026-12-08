from django.contrib import admin
from .models import Carrera, Materia, PerfilUsuario, ProgramaAcademico, SolicitudHomologacion, MateriaSolicitada


admin.site.register(Carrera)
admin.site.register(Materia)
admin.site.register(PerfilUsuario)
admin.site.register(ProgramaAcademico)
admin.site.register(SolicitudHomologacion)
admin.site.register(MateriaSolicitada)
