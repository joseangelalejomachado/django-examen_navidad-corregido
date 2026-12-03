from django.db import models
from django.db.models import Q


class Lugar(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    direccion = models.CharField(max_length=200)
    aforo = models.PositiveIntegerField()

    def __str__(self):
        return self.nombre


class Organizador(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    email = models.EmailField()
    activo = models.BooleanField(default=True)

    def __str__(self):
        return self.nombre


class Actividad(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    fecha = models.DateField()
    precio = models.DecimalField(max_digits=6, decimal_places=2)
    cancelada = models.BooleanField(default=False)
    # 1:N. La FK va en el lado "muchos" (Actividad).
    # PROTECT: "no se podrá eliminar un lugar con actividades asociadas".
    # Con CASCADE se borrarían también sus actividades, que es lo contrario.
    lugar = models.ForeignKey(Lugar, on_delete=models.PROTECT, related_name="actividades")
    # N:M sin modelo intermedio propio: Django crea la tabla. Sin on_delete.
    # related_name="actividades": desde un Organizador, organizador.actividades.all()
    organizadores = models.ManyToManyField(Organizador, related_name="actividades")

    class Meta:
        # Restricción a nivel de base de datos (se aplica en el CREATE TABLE)
        constraints = [
            models.CheckConstraint(condition=Q(precio__gte=0), name="actividad_precio_no_negativo"),
        ]

    def __str__(self):
        return self.nombre


class FichaActividad(models.Model):
    # 1:1. Obligatoria (sin null=True) y CASCADE: si se borra la actividad, se borra su ficha.
    # related_name="ficha": desde una actividad, actividad.ficha
    # y en consultas: Actividad.objects.filter(ficha__requiere_inscripcion=True)
    actividad = models.OneToOneField(Actividad, on_delete=models.CASCADE, related_name="ficha")
    descripcion = models.TextField()
    edad_minima = models.PositiveIntegerField(default=0)
    requiere_inscripcion = models.BooleanField(default=False)  # BooleanField, no entero

    def __str__(self):
        return self.actividad.nombre
