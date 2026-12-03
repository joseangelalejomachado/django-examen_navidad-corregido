from django.db.models import Avg, Count
from django.shortcuts import render

from .models import Actividad, Lugar, Organizador


def consultas(request):
    alumno = "José Ángel Alejo Sillero"

    # C01: un NÚMERO -> count() al final (sin count() devolvería un QuerySet)
    c01 = Actividad.objects.filter(cancelada=False).count()

    # C02: gratuitas = precio 0
    c02 = Actividad.objects.filter(cancelada=False, precio=0).order_by("nombre")

    # C03: entre 5 y 10, ambos incluidos (también valdría precio__range=(5, 10))
    c03 = Actividad.objects.filter(cancelada=False, precio__gte=5, precio__lte=10).order_by("fecha")

    # C04: cruzar la FK con __ (empiezo en Actividad, salto a lugar, miro su nombre)
    c04 = Actividad.objects.filter(lugar__nombre="Plaza Mayor").order_by("fecha")

    # C05: cruzar el N:M con el related_name de la ida (campo organizadores)
    c05 = Actividad.objects.filter(organizadores__nombre="Ayuntamiento").order_by("fecha")

    # C06: piden ACTIVIDADES, así que se empieza en Actividad y se salta por la
    # relación inversa "ficha" (el related_name del 1:1)
    c06 = Actividad.objects.filter(ficha__requiere_inscripcion=True).order_by("fecha")

    # C07: aggregate devuelve un diccionario; se saca el valor con ["media"].
    # Se excluyen gratuitas (precio__gt=0) y canceladas.
    c07 = Actividad.objects.filter(cancelada=False, precio__gt=0).aggregate(media=Avg("precio"))["media"]

    # C08: annotate añade "total" a cada lugar. Sin filtro: cuenta también las canceladas
    # y los lugares sin actividades salen con 0.
    c08 = Lugar.objects.annotate(total=Count("actividades")).order_by("nombre")

    # C09: __isnull=True sobre la relación inversa -> actividades sin ficha
    c09 = Actividad.objects.filter(ficha__isnull=True).order_by("fecha")

    # C10: primero annotate (contar) y DESPUÉS filter (filtrar por el total calculado)
    c10 = Organizador.objects.annotate(total=Count("actividades")).filter(total__gte=3).order_by("nombre")

    contexto = {
        'alumno': alumno,
        'c01': c01,
        'c02': c02,
        'c03': c03,
        'c04': c04,
        'c05': c05,
        'c06': c06,
        'c07': c07,
        'c08': c08,
        'c09': c09,
        'c10': c10,
    }

    return render(request, 'eventos/consultas.html', contexto)
