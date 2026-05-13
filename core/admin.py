from django.contrib import admin
from .models import Proyecto


class ProyectoAdmin(admin.ModelAdmin):
    readonly_fields = ('fecha_creacion', 'fecha_modificacion')

    # TRUCO MÁGICO:
    list_display = ('titulo', 'orden')
    list_editable = ('orden',)


admin.site.register(Proyecto, ProyectoAdmin)