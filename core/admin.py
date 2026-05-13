from django.contrib import admin
from .models import Proyecto, Persona

class ProyectoAdmin(admin.ModelAdmin):
    readonly_fields = ('fecha_creacion', 'fecha_modificacion')
    list_display = ('titulo', 'orden')
    list_editable = ('orden',)

admin.site.register(Proyecto, ProyectoAdmin)
admin.site.register(Persona)