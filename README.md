# Corrección del examen de Django (UT4)

Examen de Desarrollo Web en Entorno Servidor (2.º DAW, IES Hermanos Machado): aplicación **Navidad en la ciudad**, con los modelos `Lugar`, `Organizador`, `Actividad` y `FichaActividad`, diez consultas ORM y una página que las muestra.

Esta es la versión corregida de mi entrega, con los errores que cometí explicados.

## Ejecutar

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py shell < carga_datos.py     # una sola vez (en PowerShell: ver nota)
python manage.py runserver
```

Después, abrir <http://127.0.0.1:8000/>. En PowerShell no existe el operador `<`; se puede usar:

```powershell
python -X utf8 manage.py shell -c "exec(open('carga_datos.py', encoding='utf-8').read())"
```

`carga_datos.py` es el script del profesor y se ejecuta **una sola vez**.

## Errores corregidos

### Modelos (`eventos/models.py`)

| Error                                                            | Qué pedía el enunciado                                    | Corrección                                         |
| ---------------------------------------------------------------- | --------------------------------------------------------- | -------------------------------------------------- |
| `Actividad.lugar` con `CASCADE`                                  | No se puede eliminar un lugar con actividades             | `on_delete=models.PROTECT`                         |
| Faltaba la restricción del precio                                | El precio no puede ser negativo, a nivel de base de datos | `CheckConstraint(condition=Q(precio__gte=0), ...)` |
| `related_name="FichasActividades"`                               | La relación inversa se llama `ficha`                      | `related_name="ficha"`                             |
| `requiere_inscripcion` salió como entero en la primera migración | Debe ser `BooleanField`                                   | Campo corregido y migración regenerada             |

**Idea clave:** cada frase de la sección de integridad del enunciado se traduce a algo concreto en el modelo (un `on_delete`, un `related_name` o una restricción). Hay que repasarlas una a una antes de migrar.

Tipos de borrado usados:

| `on_delete` | Efecto                                                         | Dónde                      |
| ----------- | -------------------------------------------------------------- | -------------------------- |
| `PROTECT`   | Impide borrar el lugar si tiene actividades (`ProtectedError`) | `Actividad.lugar`          |
| `CASCADE`   | Al borrar la actividad se borra su ficha                       | `FichaActividad.actividad` |

### Consultas (`eventos/views.py`)

| Consulta  | Error                                                                        | Corrección                                                       |
| --------- | ---------------------------------------------------------------------------- | ---------------------------------------------------------------- |
| C01       | Devolvía un QuerySet y pedían un número                                      | `.count()`                                                       |
| C06       | Empezaba en `FichaActividad` y pedían actividades; faltaba ordenar por fecha | Empezar en `Actividad` y usar `ficha__requiere_inscripcion=True` |
| C07 a C10 | Sin resolver                                                                 | Ver las explicaciones de abajo                                   |
| Nombre    | Quedaba el texto de ejemplo                                                  | `alumno = "José Ángel Alejo Sillero"`                            |

## Cómo se resuelve cada consulta

**Regla para empezar:** el modelo de delante es lo que se obtiene; lo demás son condiciones.

| Consulta  | Resultado               | Idea                                                                 |
| --------- | ----------------------- | -------------------------------------------------------------------- |
| C01       | Número                  | `filter(...)` + `count()`                                            |
| C02 a C04 | QuerySet de `Actividad` | `filter` + `order_by`; `lugar__nombre` salta por la FK               |
| C05       | QuerySet de `Actividad` | `organizadores__nombre` salta por el N:M                             |
| C06       | QuerySet de `Actividad` | `ficha__requiere_inscripcion`: salto por la relación inversa del 1:1 |
| C07       | Número (11,25)          | `aggregate(media=Avg("precio"))["media"]`                            |
| C08       | Lugares con `total`     | `annotate(total=Count("actividades"))`: incluye los de 0             |
| C09       | QuerySet de `Actividad` | `ficha__isnull=True`                                                 |
| C10       | Organizadores           | `annotate` primero y `filter(total__gte=3)` después                  |

### `aggregate` y `annotate`

- `aggregate()` calcula **un único resultado global** y devuelve un diccionario.
- `annotate()` añade **un cálculo a cada objeto** (aquí `total`); los objetos sin relacionados quedan con 0.
- Si se filtra **antes** del `annotate`, se limita lo que se cuenta; si se filtra **después**, se filtra por el resultado calculado (C10).

## Resultados esperados con los datos de carga

| Consulta | Resultado                                                                        |
| -------- | -------------------------------------------------------------------------------- |
| C01      | 7                                                                                |
| C02      | Belén viviente, Espectáculo de luces, Mercado navideño                           |
| C03      | Concierto de villancicos, Taller de adornos, Taller de galletas                  |
| C04      | Mercado navideño, Belén viviente, Espectáculo de luces                           |
| C05      | Mercado navideño, Concierto de villancicos, Espectáculo de luces, Gala solidaria |
| C06      | Taller de adornos, Taller de galletas, Gala solidaria                            |
| C07      | 11,25 €                                                                          |
| C08      | Casa de la Cultura 2, Plaza Mayor 3, Teatro Municipal 3                          |
| C09      | Mercado navideño, Belén viviente, Musical de Navidad, Espectáculo de luces       |
| C10      | Asociación Vecinal, Ayuntamiento, Coro Municipal                                 |

## Estructura

```text
navidad/            configuración del proyecto
eventos/
  models.py         modelos con las correcciones
  views.py          consultas C01 a C10
  admin.py          registro de los modelos
  migrations/       migración inicial (incluye la restricción del precio)
  templates/        plantilla del profesor (sin modificar)
carga_datos.py      script de carga del profesor (sin modificar)
```
