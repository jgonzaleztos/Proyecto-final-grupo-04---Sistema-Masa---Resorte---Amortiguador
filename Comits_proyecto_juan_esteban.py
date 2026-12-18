def validar_numero(texto, minimo, maximo): #Se define los valores como aceptados para ingresar y que el programa funcione
    """Recibe: texto (str), minimo y maximo (float) permitidos.
    Devuelve: (True, valor float) si el texto es un numero dentro del rango;
    (False, None) en cualquier otro caso."""
    if not texto.replace('.', '', 1).isdigit():
        return False, None
    valor = float(texto)
    if valor < minimo or valor > maximo:
        return False, None
    return True, valor



if validar_numero("5", 1, 10) == (True, 5.0):
    print("OK   validar_numero: 5 en [1, 10]")
else:
    print("ERROR validar_numero: 5 en [1, 10]")
if validar_numero("50", 1, 10) == (False, None):
    print("OK   validar_numero: 50 fuera de rango")
else:
    print("ERROR validar_numero: 50 fuera de rango")
if validar_numero("hola", 1, 10) == (False, None):
    print("OK   validar_numero: texto no numerico")
else:
    print("ERROR validar_numero: texto no numerico") #Puede devolver true o false o el número convertido si no funciona (none)

ACEITES = {"ISO VG 32": 1500.0, "ISO VG 46": 2500.0, "ISO VG 68": 4000.0} #Aquí se hace la función que busca el nombre del aceite según el coeficiente de amortiguamiento c


def coeficiente_viscosidad(nombre_aceite):
    """Recibe: nombre_aceite (str), clave de la tabla ACEITES.
    Devuelve: c_base en N*s/m, o None si el aceite no esta en la tabla."""
    if nombre_aceite in ACEITES:
        return ACEITES[nombre_aceite]
    return None


if coeficiente_viscosidad("ISO VG 46") == 2500.0:
    print("OK   coeficiente_viscosidad: ISO VG 46 -> 2500.0")
else:
    print("ERROR coeficiente_viscosidad: ISO VG 46")
if coeficiente_viscosidad("10W40") is None:
    print("OK   coeficiente_viscosidad: aceite desconocido -> None")
else:
    print("ERROR coeficiente_viscosidad: aceite desconocido")

def probar(): # Aquí se prueban casos donde ya se sabe como funcionan antes de agregar todo el código para validar que funcione correctamente esta parte
    """Recibe: nada.
    Devuelve: nada (imprime OK o ERROR por cada uno de los 7 casos y el total)."""
    casos = [
        ("5 en [1, 10] es valido", validar_numero("5", 1, 10), (True, 5.0)),
        ("0.5 en [0, 1] es valido", validar_numero("0.5", 0, 1), (True, 0.5)),
        ("50 fuera de [1, 10]", validar_numero("50", 1, 10), (False, None)),
        ("hola no es numero", validar_numero("hola", 1, 10), (False, None)),
        ("-3 se rechaza", validar_numero("-3", -5, 5), (False, None)),
        ("ISO VG 68 -> 4000.0", coeficiente_viscosidad("ISO VG 68"), 4000.0),
        ("aceite desconocido -> None", coeficiente_viscosidad("10W40"), None),
    ]
    buenos = 0
    for nombre, obtenido, esperado in casos:
        if obtenido == esperado:
            print("OK   ", nombre)
            buenos = buenos + 1
        else:
            print("ERROR", nombre, "->", obtenido)
    print(buenos, "de", len(casos), "pruebas OK")


probar()
