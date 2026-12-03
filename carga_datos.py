
from datetime import date
from eventos.models import Lugar, Organizador, Actividad, FichaActividad


# ==================================================
# 1. CREACIÓN DE LUGARES
# ==================================================

plaza = Lugar.objects.create(
    nombre="Plaza Mayor",
    direccion="Calle Real, 1",
    aforo=500
)

teatro = Lugar.objects.create(
    nombre="Teatro Municipal",
    direccion="Calle Luna, 5",
    aforo=200
)

cultura = Lugar.objects.create(
    nombre="Casa de la Cultura",
    direccion="Calle Sol, 8",
    aforo=100
)


# ==================================================
# 2. CREACIÓN DE ORGANIZADORES
# ==================================================

ayuntamiento = Organizador.objects.create(
    nombre="Ayuntamiento",
    email="ayto@example.com",
    activo=True
)

vecinal = Organizador.objects.create(
    nombre="Asociación Vecinal",
    email="vecinos@example.com",
    activo=True
)

coro = Organizador.objects.create(
    nombre="Coro Municipal",
    email="coro@example.com",
    activo=True
)

juvenil = Organizador.objects.create(
    nombre="Asociación Juvenil",
    email="jovenes@example.com",
    activo=False
)


# ==================================================
# 3. CREACIÓN DE ACTIVIDADES
# ==================================================

mercado = Actividad.objects.create(
    nombre="Mercado navideño",
    fecha=date(2026, 12, 18),
    precio=0,
    cancelada=False,
    lugar=plaza
)

concierto = Actividad.objects.create(
    nombre="Concierto de villancicos",
    fecha=date(2026, 12, 20),
    precio=10,
    cancelada=False,
    lugar=teatro
)

adornos = Actividad.objects.create(
    nombre="Taller de adornos",
    fecha=date(2026, 12, 21),
    precio=5,
    cancelada=False,
    lugar=cultura
)

belen = Actividad.objects.create(
    nombre="Belén viviente",
    fecha=date(2026, 12, 22),
    precio=0,
    cancelada=False,
    lugar=plaza
)

musical = Actividad.objects.create(
    nombre="Musical de Navidad",
    fecha=date(2026, 12, 23),
    precio=15,
    cancelada=True,
    lugar=teatro
)

galletas = Actividad.objects.create(
    nombre="Taller de galletas",
    fecha=date(2026, 12, 26),
    precio=10,
    cancelada=False,
    lugar=cultura
)

luces = Actividad.objects.create(
    nombre="Espectáculo de luces",
    fecha=date(2026, 12, 27),
    precio=0,
    cancelada=False,
    lugar=plaza
)

gala = Actividad.objects.create(
    nombre="Gala solidaria",
    fecha=date(2026, 12, 28),
    precio=20,
    cancelada=False,
    lugar=teatro
)


# ==================================================
# 4. ASIGNACIÓN DE ORGANIZADORES A LAS ACTIVIDADES
# ==================================================

mercado.organizadores.add(ayuntamiento, vecinal)
concierto.organizadores.add(ayuntamiento, coro)
adornos.organizadores.add(vecinal)
belen.organizadores.add(vecinal, coro)
musical.organizadores.add(juvenil)
galletas.organizadores.add(vecinal, juvenil)
luces.organizadores.add(ayuntamiento)
gala.organizadores.add(ayuntamiento, coro)


# ==================================================
# 5. CREACIÓN DE FICHAS INFORMATIVAS
# ==================================================

FichaActividad.objects.create(
    actividad=adornos,
    descripcion="Creación de adornos navideños",
    edad_minima=6,
    requiere_inscripcion=True
)

FichaActividad.objects.create(
    actividad=galletas,
    descripcion="Elaboración de dulces navideños",
    edad_minima=8,
    requiere_inscripcion=True
)

FichaActividad.objects.create(
    actividad=concierto,
    descripcion="Actuación del coro municipal",
    edad_minima=0,
    requiere_inscripcion=False
)

FichaActividad.objects.create(
    actividad=gala,
    descripcion="Espectáculo benéfico",
    edad_minima=12,
    requiere_inscripcion=True
)


# ==================================================
# 6. COMPROBACIÓN DE LA CARGA DE DATOS
# ==================================================

print()
print("======================================")
print(" CARGA DE DATOS FINALIZADA")
print("======================================")
print(f"Lugares:         {Lugar.objects.count()}")
print(f"Organizadores:   {Organizador.objects.count()}")
print(f"Actividades:     {Actividad.objects.count()}")
print(f"Fichas:          {FichaActividad.objects.count()}")
print("======================================")
