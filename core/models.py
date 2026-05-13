from django.db import models

# --- EL MODELO QUE YA TENÍAS ---
class Proyecto(models.Model):
    titulo = models.CharField(max_length=200, verbose_name="Título del Proyecto")
    descripcion = models.TextField(verbose_name="Descripción")
    imagen = models.ImageField(upload_to="proyectos", verbose_name="Imagen")
    enlace = models.URLField(null=True, blank=True, verbose_name="Enlace externo (Opcional)")
    fecha_creacion = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de creación")
    fecha_modificacion = models.DateTimeField(auto_now=True, verbose_name="Fecha de modificación")
    orden = models.SmallIntegerField(default=0, verbose_name="Orden")

    class Meta:
        verbose_name = "proyecto"
        verbose_name_plural = "proyectos"
        ordering = ["-fecha_creacion"]

    def __str__(self):
        return self.titulo

class Persona(models.Model):
    nombres = models.CharField(max_length=100)
    apellidos = models.CharField(max_length=100)
    direccion = models.CharField(max_length=200)
    telefono = models.CharField(max_length=20)
    titulo_academico = models.CharField(max_length=100)
    biografia = models.TextField()
    correo_electronico = models.EmailField()
    dedicacion = models.CharField(max_length=100, verbose_name="Dedicación Persona (opcional)")

    class Meta:
        verbose_name = "persona"
        verbose_name_plural = "personas"

    def __str__(self):
        return f"{self.nombres} {self.apellidos}"