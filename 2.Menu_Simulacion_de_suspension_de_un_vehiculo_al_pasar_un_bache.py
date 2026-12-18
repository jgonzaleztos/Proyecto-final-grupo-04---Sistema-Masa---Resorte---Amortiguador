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


import math  # Definición de la función de frecuencia natural


def frecuencia_natural(m, k):
    """Recibe m (kg) y k (N/m). Devuelve omega (rad/s)."""
    return math.sqrt(k / m)

omega = frecuencia_natural(1000, 20000)  # Prueba de la función de frecuencia
print(round(omega, 4))
print("OK" if abs(omega - 4.4721) < 0.001 else "ERROR")


def caracterizar_suspension(m, c, k): # Definición de la función de Caracterización de suspensión
    """Recibe m (kg), c (N*s/m) y k (N/m). Devuelve (omega, zeta, tipo)."""
    omega = math.sqrt(k / m)
    zeta = c / (2 * math.sqrt(k * m))
    if abs(zeta - 1) < 1e-3:
        tipo = "critico"
    elif zeta < 1:
        tipo = "subamortiguado"
    else:
        tipo = "sobreamortiguado"
    return omega, zeta, tipo

omega, zeta, tipo = caracterizar_suspension(1000, 2000, 20000) #Prueba Caracterización de suspensión
print(round(omega, 4), round(zeta, 4), tipo)
print("OK" if abs(omega - 4.4721) < 0.001 and abs(zeta - 0.2236) < 0.001 and tipo == "subamortiguado" else "ERROR")


def estado_bache(t, h, ancho, velocidad): # Definición de la función Estado de bache
    """Recibe t (s), h (m), ancho (m) y velocidad (m/s). Devuelve (y, y_punto) del camino."""
    duracion = ancho / velocidad
    if 0 <= t <= duracion:
        y = -h * (1 - math.cos(2 * math.pi * t / duracion)) / 2
        y_punto = -h * math.pi * math.sin(2 * math.pi * t / duracion) / duracion
    else:
        y = 0.0
        y_punto = 0.0
    return y, y_punto

y, yp = estado_bache(0.1, 0.1, 2.0, 10.0)   # Prueba de Estado de bache
print(round(y, 6), round(yp, 6))
print("OK" if abs(y + 0.1) < 1e-9 and abs(yp) < 1e-9 else "ERROR")

y2, yp2 = estado_bache(0.0, 0.1, 2.0, 10.0)
print("OK" if y2 == 0.0 and abs(yp2) < 1e-12 else "ERROR")


def amortiguador_activo(c_base, c_max, v, umbral):   # Definición de la función del amortiguador activo
    """
    Recibe: el amortiguamiento base, el máximo, la velocidad
    de vibración y el límite establecido.
    Devuelve: el amortiguamiento que se utilizará.
    """

    if abs(v) > umbral:
        c = c_max
    else:
        c = c_base

    return c


# Prueba del amortiguador

c_base = 1500
c_max = 4000
umbral = 0.15

velocidades = [0.03, 0.08, 0.12, 0.20, 0.35, -0.25, 0.05]

for v in velocidades:

    c = amortiguador_activo(c_base, c_max, v, umbral)

    print("Velocidad:", v, "m/s",
          "| Amortiguamiento:", c, "N·s/m")


def sensor_posicion(x, t):  # Definición de la función del sensor de posición
    """
    Recibe: la posición de la carrocería y el tiempo.
    Devuelve: la posición medida y el instante de medición.
    """

    posicion = x
    tiempo = t

    return posicion, tiempo


# Prueba del sensor

posiciones = [0.00, 0.015, 0.035, 0.045, 0.025,
              -0.005, -0.025, -0.020, 0.005, 0.015]

tiempo = 0

for x in posiciones:

    posicion, tiempo_sensor = sensor_posicion(x, tiempo)

    print("Tiempo:", round(tiempo_sensor, 2), "s",
          "| Posición:", posicion, "m")

    tiempo = tiempo + 0.1


# NOTA: calcular_paso no venía en los archivos enviados. Está escrita según lo acordado por el grupo
# (modelo con bache y Euler semi-implicito). Juan Ángel debe revisarla o reemplazarla por la suya.
def calcular_paso(x, v, t, m, k, c_base, c_max, umbral, h, ancho, velocidad, dt):   # Definición de la función que avanza un paso
    """
    Recibe: la posición x (m), la velocidad v (m/s), el tiempo t (s), la masa m, la rigidez k,
    los amortiguamientos c_base y c_max, el umbral, los datos del bache (h, ancho, velocidad) y el paso dt.
    Devuelve: (x_nuevo, v_nuevo, c_usado, acel) un paso dt después.
    """

    y, y_punto = estado_bache(t, h, ancho, velocidad)   # El camino en este instante
    c = amortiguador_activo(c_base, c_max, v, umbral)   # El amortiguamiento que elige el amortiguador activo
    acel = (-c * (v - y_punto) - k * (x - y)) / m
    v_nuevo = v + acel * dt
    x_nuevo = x + v_nuevo * dt

    return x_nuevo, v_nuevo, c, acel


# Prueba de calcular_paso: con x = 0.1, v = 0 y sin bache la aceleración es -k*x/m = -6 m/s2

x_nuevo, v_nuevo, c_usado, acel = calcular_paso(0.1, 0.0, 0.0, 250, 15000, 1200, 5000, 0.5, 0.1, 1.0, 5.0, 0.001)
print("OK" if abs(acel + 6) < 1e-9 and abs(v_nuevo + 0.006) < 1e-9 and abs(x_nuevo - 0.099994) < 1e-9 and c_usado == 1200 else "ERROR")

x_nuevo, v_nuevo, c_usado, acel = calcular_paso(0.0, 1.0, 5.0, 250, 15000, 1200, 5000, 0.5, 0.1, 1.0, 5.0, 0.001)
print("OK" if c_usado == 5000 else "ERROR")   # con v = 1 m/s supera el umbral de 0.5 y sube c


# ===================== MENÚ Y ENTRADA DE DATOS =====================
# Aquí se conectan las funciones de Jerónimo (frecuencia_natural, caracterizar_suspension, estado_bache)
# y de Juan Ángel (amortiguador_activo, calcular_paso) con las mías (validar_numero, coeficiente_viscosidad).
# El orden del menú sigue el del enunciado: definir el sistema -> simular -> tabla -> alertas -> resumen -> guardar y comparar -> salir.

MAX_PASOS = 100000 #Límite de pasos del ciclo while para que la simulación nunca sea infinita
LIMITE_RECORRIDO = 0.06 #Si la carrocería se mueve más que esto (m) sale una alerta (valor ilustrativo)
AVISO_RECORRIDO = 0.04 #Si se mueve más que esto (m) sale un aviso (valor ilustrativo)

# Cada parámetro: (clave, nombre, unidad, minimo, maximo, defecto). Son valores ilustrativos, no datos medidos
PARAMETROS = [
    ("m", "Masa", "kg", 1.0, 10000.0, 250.0),
    ("k", "Rigidez del resorte", "N/m", 100.0, 1000000.0, 15000.0),
    ("c_base", "Amortiguamiento base", "N*s/m", 1.0, 100000.0, 1200.0),
    ("c_max", "Amortiguamiento maximo", "N*s/m", 1.0, 100000.0, 5000.0),
    ("umbral", "Umbral de velocidad", "m/s", 0.01, 5.0, 0.5),
    ("h", "Altura del bache", "m", 0.01, 0.3, 0.10),
    ("ancho", "Ancho del bache", "m", 0.1, 5.0, 1.0),
    ("velocidad", "Velocidad del carro", "m/s", 0.5, 40.0, 5.0),
    ("dt", "Paso de tiempo", "s", 0.0001, 0.01, 0.001),
    ("t_max", "Tiempo maximo", "s", 0.1, 60.0, 10.0),
    ("tol", "Tolerancia de estabilizacion", "m", 0.0001, 0.05, 0.005),
]


def pedir_numero(nombre, unidad, minimo, maximo, defecto):
    """Recibe: nombre y unidad (str), minimo, maximo y defecto (float).
    Devuelve: un float valido; si el usuario solo pulsa Enter devuelve defecto."""
    while True: #Se repite la pregunta hasta que el dato sea válido
        texto = input(nombre + " [" + unidad + "] (" + str(minimo) + " a " + str(maximo)
                      + ", Enter = " + str(defecto) + "): ").strip()
        if texto == "":
            return defecto
        valido, valor = validar_numero(texto, minimo, maximo) #Aquí se usa mi función de validación
        if valido:
            return valor
        print("Dato invalido: escriba un numero entre", minimo, "y", maximo)

# Prueba manual (usa input): escriba abc, luego -5, luego 300. Debe devolver 300.0
# masa = pedir_numero("Masa", "kg", 1, 10000, 250)
# print(masa)


def pedir_parametros(actual):
    """Recibe: actual (diccionario con los valores actuales, se usan como defecto).
    Devuelve: diccionario p con todos los parametros ya validados."""
    p = {}
    for clave, nombre, unidad, minimo, maximo, defecto in PARAMETROS:
        p[clave] = pedir_numero(nombre, unidad, minimo, maximo, actual[clave])
    return p

# Prueba manual (usa input): pulse Enter en todo. Debe devolver los mismos valores que recibe
# print(pedir_parametros({"m": 250.0, "k": 15000.0, "c_base": 1200.0, "c_max": 5000.0, "umbral": 0.5,
#                         "h": 0.10, "ancho": 1.0, "velocidad": 5.0, "dt": 0.001, "t_max": 10.0, "tol": 0.005}))


def elegir_aceite():
    """Recibe: nada.
    Devuelve: c_base en N*s/m del aceite que escoja el usuario."""
    while True:
        for nombre in ACEITES: #Se muestran los aceites de la tabla
            print("  -", nombre, "->", ACEITES[nombre], "N*s/m")
        nombre = input("Escriba el nombre del aceite: ").strip().upper()
        c = coeficiente_viscosidad(nombre) #Aquí se usa mi función de la tabla de aceites
        if c is None:
            print("Ese aceite no esta en la tabla")
        else:
            return c

# Prueba manual (usa input): escriba ISO VG 99 y luego iso vg 46. Debe devolver 2500.0
# print(elegir_aceite())


def revisar_parametros(p):
    """Recibe: p (diccionario de parametros).
    Devuelve: lista de errores entre parametros (vacia si todo es coherente)."""
    errores = []
    if p["c_max"] < p["c_base"]:
        errores.append("c_max no puede ser menor que c_base")
    if p["t_max"] / p["dt"] > MAX_PASOS:
        errores.append("t_max/dt supera el limite de " + str(MAX_PASOS) + " pasos")
    if p["ancho"] / p["velocidad"] >= p["t_max"]:
        errores.append("el carro tarda mas en pasar el bache que el tiempo maximo")
    return errores


p_prueba = {"c_base": 1200.0, "c_max": 5000.0, "t_max": 10.0, "dt": 0.001, "ancho": 1.0, "velocidad": 5.0}
if revisar_parametros(p_prueba) == []:
    print("OK   revisar_parametros: valores coherentes")
else:
    print("ERROR revisar_parametros: valores coherentes")
p_prueba["c_max"] = 100.0
if len(revisar_parametros(p_prueba)) == 1:
    print("OK   revisar_parametros: c_max menor que c_base se detecta")
else:
    print("ERROR revisar_parametros: c_max menor que c_base")


def simular(p):
    """Recibe: p (diccionario de parametros).
    Devuelve: diccionario con las listas t, x, v, a, c, el paso de parada, el motivo y c_mayor."""
    dt = p["dt"]
    n_pasos = int(round(p["t_max"] / dt))
    x = 0.0 #El carro arranca en equilibrio, el bache entra como camino y(t) dentro de calcular_paso
    v = 0.0
    posicion, instante = sensor_posicion(x, 0.0) #El sensor de Juan Ángel mide la posición de la carrocería
    lista_t = [instante]
    lista_x = [posicion]
    lista_v = [v]
    lista_a = [0.0]
    lista_c = [p["c_base"]]
    c_mayor = p["c_base"]
    paso = 0
    motivo = "tiempo maximo"
    while paso < n_pasos and paso < MAX_PASOS: #Condición de parada y límite de pasos
        x, v, c_usado, acel = calcular_paso(x, v, paso * dt, p["m"], p["k"], p["c_base"], p["c_max"],
                                            p["umbral"], p["h"], p["ancho"], p["velocidad"], dt)
        paso = paso + 1
        posicion, instante = sensor_posicion(x, paso * dt)
        lista_t.append(instante)
        lista_x.append(posicion)
        lista_v.append(v)
        lista_a.append(acel)
        lista_c.append(c_usado)
        if c_usado > c_mayor:
            c_mayor = c_usado
        if abs(x) > 1000: #Si x explota, el método numérico se volvió inestable
            motivo = "divergencia numerica"
            break
    if motivo == "tiempo maximo" and paso < n_pasos:
        motivo = "limite de pasos"
    return {"t": lista_t, "x": lista_x, "v": lista_v, "a": lista_a, "c": lista_c,
            "paso": paso, "motivo": motivo, "c_mayor": c_mayor}

# Prueba de simular: 1 segundo con dt = 0.001 son 1000 pasos y 1001 puntos
p_sim = {"m": 250.0, "k": 15000.0, "c_base": 1200.0, "c_max": 5000.0, "umbral": 0.5, "h": 0.10,
         "ancho": 1.0, "velocidad": 5.0, "dt": 0.001, "t_max": 1.0}
res = simular(p_sim)
if res["paso"] == 1000 and len(res["t"]) == 1001 and res["motivo"] == "tiempo maximo":
    print("OK   simular: 1000 pasos y 1001 puntos")
else:
    print("ERROR simular: 1000 pasos y 1001 puntos")


def imprimir_tabla(res, cada):
    """Recibe: res (resultado de simular) y cada (int, una fila cada 'cada' pasos).
    Devuelve: nada (imprime la tabla)."""
    print("paso | t [s] | x [m] | v [m/s] | a [m/s2] | c [N*s/m]")
    for i in range(0, len(res["t"]), cada): #Tabla con for y range
        print(i, "|", round(res["t"][i], 3), "|", round(res["x"][i], 5), "|", round(res["v"][i], 4),
              "|", round(res["a"][i], 3), "|", round(res["c"][i], 1))

# Prueba (se ve a ojo): con 5 puntos y cada = 2 deben salir las filas 0, 2 y 4
imprimir_tabla({"t": [0.0, 0.1, 0.2, 0.3, 0.4], "x": [0.0, 0.01, 0.02, 0.01, 0.0], "v": [0.0, 0.1, 0.0, -0.1, 0.0],
                "a": [0.0, 1.0, 0.0, -1.0, 0.0], "c": [1200.0, 1200.0, 5000.0, 5000.0, 1200.0]}, 2)


def tabla_bache(p, filas):
    """Recibe: p (diccionario de parametros) y filas (int, minimo 2).
    Devuelve: lista de (t, y, y_punto) desde que el carro entra al bache hasta que sale."""
    duracion = p["ancho"] / p["velocidad"] #Tiempo que tarda el carro en pasar el bache
    lista = []
    for i in range(filas):
        t = duracion * i / (filas - 1)
        y, y_punto = estado_bache(t, p["h"], p["ancho"], p["velocidad"]) #Aquí se usa la función de Jerónimo
        lista.append((t, y, y_punto))
    return lista


bache_prueba = tabla_bache({"h": 0.10, "ancho": 1.0, "velocidad": 5.0}, 3)
if bache_prueba[0] == (0.0, 0.0, 0.0) and abs(bache_prueba[1][1] + 0.10) < 1e-9 and abs(bache_prueba[2][1]) < 1e-9:
    print("OK   tabla_bache: empieza en 0, baja h a la mitad del bache y vuelve a 0")
else:
    print("ERROR tabla_bache: empieza en 0, baja h a la mitad del bache y vuelve a 0")


def c_segun_velocidad(p, velocidades):
    """Recibe: p (diccionario de parametros) y velocidades (lista de m/s).
    Devuelve: lista de (v, c) con el c que elige el amortiguador activo para cada velocidad."""
    lista = []
    for v in velocidades:
        lista.append((v, amortiguador_activo(p["c_base"], p["c_max"], v, p["umbral"]))) #Aquí se usa la función de Juan Ángel
    return lista


if c_segun_velocidad({"c_base": 1200.0, "c_max": 5000.0, "umbral": 0.5}, [0.1, 1.0]) == [(0.1, 1200.0), (1.0, 5000.0)]:
    print("OK   c_segun_velocidad: c base con poca velocidad y c maximo con mucha")
else:
    print("ERROR c_segun_velocidad: c base con poca velocidad y c maximo con mucha")


def resumen(x, paso_parada):
    """Recibe: x (lista de posiciones en m) y paso_parada (int).
    Devuelve: diccionario con maximo, minimo, paso y final."""
    mayor = x[0]
    menor = x[0]
    for valor in x: #Se recorre la lista guardando el mayor y el menor
        if valor > mayor:
            mayor = valor
        if valor < menor:
            menor = valor
    return {"maximo": mayor, "minimo": menor, "paso": paso_parada, "final": x[-1]}


r_prueba = resumen([0.0, 0.02, -0.05, 0.01, 0.0], 4)
if r_prueba["maximo"] == 0.02 and r_prueba["minimo"] == -0.05 and r_prueba["paso"] == 4 and r_prueba["final"] == 0.0:
    print("OK   resumen: maximo, minimo, paso y final")
else:
    print("ERROR resumen: maximo, minimo, paso y final")


def tiempo_estabilizacion(t, x, tol):
    """Recibe: t (lista en s), x (lista en m) y tol (m).
    Devuelve: tiempo desde el cual |x| <= tol hasta el final, o None si no se estabilizo."""
    i = len(x) - 1
    while i >= 0 and abs(x[i]) <= tol: #Se recorre desde el final hasta encontrar la última salida de la banda
        i = i - 1
    if i == len(x) - 1:
        return None
    elif i < 0:
        return t[0]
    else:
        return t[i + 1]


if tiempo_estabilizacion([0, 1, 2, 3, 4, 5], [0.1, 0.02, 0.003, 0.01, 0.001, 0.002], 0.005) == 4:
    print("OK   tiempo_estabilizacion: vuelve a salir de la banda y estabiliza en 4")
else:
    print("ERROR tiempo_estabilizacion: vuelve a salir de la banda")
if tiempo_estabilizacion([0, 1, 2], [0.1, 0.05, 0.04], 0.005) is None:
    print("OK   tiempo_estabilizacion: nunca se estabiliza -> None")
else:
    print("ERROR tiempo_estabilizacion: nunca se estabiliza")


def alertas(r, p):
    """Recibe: r (diccionario con maximo, minimo, t_est, c_mayor y motivo) y p (parametros).
    Devuelve: lista de textos de alerta."""
    lista = []
    recorrido = abs(r["maximo"]) if abs(r["maximo"]) > abs(r["minimo"]) else abs(r["minimo"]) #Operador ternario
    if recorrido > LIMITE_RECORRIDO:
        lista.append("ALERTA: la carroceria se mueve " + str(round(recorrido, 3)) + " m")
    elif recorrido > AVISO_RECORRIDO:
        lista.append("AVISO: la carroceria se mueve " + str(round(recorrido, 3)) + " m")
    else:
        lista.append("OK: el recorrido es de " + str(round(recorrido, 3)) + " m")
    if r["t_est"] is None:
        lista.append("ALERTA: no se estabilizo en el tiempo simulado")
    else:
        lista.append("INFO: se estabiliza a los " + str(round(r["t_est"], 3)) + " s")
    if r["c_mayor"] > p["c_base"]:
        lista.append("INFO: el amortiguador activo subio c hasta " + str(r["c_mayor"]) + " N*s/m")
    if r["motivo"] != "tiempo maximo":
        lista.append("ALERTA: la simulacion paro por " + r["motivo"])
    return lista


r_alerta = {"maximo": 0.02, "minimo": -0.08, "t_est": None, "c_mayor": 5000.0, "motivo": "tiempo maximo"}
if alertas(r_alerta, {"c_base": 1200.0})[0].startswith("ALERTA") and alertas(r_alerta, {"c_base": 1200.0})[1].startswith("ALERTA"):
    print("OK   alertas: recorrido grande y sin estabilizar")
else:
    print("ERROR alertas: recorrido grande y sin estabilizar")
r_alerta = {"maximo": 0.01, "minimo": -0.02, "t_est": 1.5, "c_mayor": 1200.0, "motivo": "tiempo maximo"}
if alertas(r_alerta, {"c_base": 1200.0})[0].startswith("OK") and len(alertas(r_alerta, {"c_base": 1200.0})) == 2:
    print("OK   alertas: recorrido pequeno y estabilizado")
else:
    print("ERROR alertas: recorrido pequeno y estabilizado")


def guardar_escenario(lista, nombre, p, r):
    """Recibe: lista (escenarios guardados), nombre (str), p (parametros) y r (resumen con t_est).
    Devuelve: nada (agrega el escenario a la lista; si el nombre ya existe lo reemplaza)."""
    escenario = {"nombre": nombre, "c_base": p["c_base"], "c_max": p["c_max"], "maximo": r["maximo"],
                 "minimo": r["minimo"], "final": r["final"], "t_est": r["t_est"]}
    for i in range(len(lista)):
        if lista[i]["nombre"] == nombre:
            lista[i] = escenario
            return
    lista.append(escenario)


guardados = []
guardar_escenario(guardados, "A", {"c_base": 1200.0, "c_max": 1200.0}, {"maximo": 0.02, "minimo": -0.06, "final": 0.0, "t_est": 2.0})
guardar_escenario(guardados, "B", {"c_base": 1200.0, "c_max": 5000.0}, {"maximo": 0.02, "minimo": -0.05, "final": 0.0, "t_est": 1.5})
guardar_escenario(guardados, "A", {"c_base": 2500.0, "c_max": 2500.0}, {"maximo": 0.01, "minimo": -0.04, "final": 0.0, "t_est": 1.0})
if len(guardados) == 2 and guardados[0]["c_base"] == 2500.0:
    print("OK   guardar_escenario: no duplica y reemplaza por nombre")
else:
    print("ERROR guardar_escenario: no duplica y reemplaza por nombre")


def comparar_escenarios(lista):
    """Recibe: lista (escenarios guardados).
    Devuelve: nombre del escenario que se estabiliza primero, o None. Imprime la comparacion."""
    if len(lista) < 2:
        print("Guarde al menos dos escenarios para compararlos")
        return None
    print("escenario | c_base | c_max | x max | x min | x final | t estabilizacion")
    mejor = None
    mejor_tiempo = None
    for e in lista:
        tiempo = "no se estabiliza" if e["t_est"] is None else str(round(e["t_est"], 3)) + " s" #Operador ternario
        print(e["nombre"], "|", e["c_base"], "|", e["c_max"], "|", round(e["maximo"], 4), "|",
              round(e["minimo"], 4), "|", round(e["final"], 5) + 0.0, "|", tiempo)
        if e["t_est"] is not None:
            if mejor_tiempo is None or e["t_est"] < mejor_tiempo:
                mejor_tiempo = e["t_est"]
                mejor = e["nombre"]
    print("Se estabiliza primero:", mejor)
    return mejor


if comparar_escenarios(guardados) == "A":
    print("OK   comparar_escenarios: A (t = 1.0 s) se estabiliza antes que B (t = 1.5 s)")
else:
    print("ERROR comparar_escenarios: A se estabiliza antes que B")


def correr_simulacion(p):
    """Recibe: p (diccionario de parametros).
    Devuelve: (res, r) con la simulacion y su resumen (maximo, minimo, paso, final, t_est, c_mayor y motivo)."""
    res = simular(p)
    r = resumen(res["x"], res["paso"])
    r["t_est"] = tiempo_estabilizacion(res["t"], res["x"], p["tol"])
    r["c_mayor"] = res["c_mayor"]
    r["motivo"] = res["motivo"]
    return res, r


p_corta = {"m": 250.0, "k": 15000.0, "c_base": 1200.0, "c_max": 5000.0, "umbral": 0.5, "h": 0.10,
           "ancho": 1.0, "velocidad": 5.0, "dt": 0.001, "t_max": 1.0, "tol": 0.005}
res_corta, r_corta = correr_simulacion(p_corta)
if r_corta["paso"] == 1000 and r_corta["minimo"] < 0 and r_corta["c_mayor"] == 5000.0 and r_corta["motivo"] == "tiempo maximo":
    print("OK   correr_simulacion: 1000 pasos, el carro baja al pasar el bache y el amortiguador activo sube c")
else:
    print("ERROR correr_simulacion: 1000 pasos, el carro baja al pasar el bache y el amortiguador activo sube c")


def imprimir_resumen(r):
    """Recibe: r (diccionario del resumen).
    Devuelve: nada (imprime maximo, minimo, paso de parada y valor final)."""
    print("--- Resumen ---")
    print("Valor maximo de x:", round(r["maximo"], 6), "m")
    print("Valor minimo de x:", round(r["minimo"], 6), "m")
    print("Paso de parada   :", r["paso"], "(", r["motivo"], ")")
    print("Valor final de x :", round(r["final"], 8), "m")

# Prueba (se ve a ojo): deben salir las 4 líneas del resumen con estos valores
imprimir_resumen({"maximo": 0.02, "minimo": -0.05, "paso": 1000, "motivo": "tiempo maximo", "final": 0.0})


def ver_sistema(p):
    """Recibe: p (diccionario de parametros).
    Devuelve: nada (imprime frecuencia natural, tipo de amortiguamiento, el bache y el amortiguador activo)."""
    omega = frecuencia_natural(p["m"], p["k"])
    ignorar, zeta, tipo = caracterizar_suspension(p["m"], p["c_base"], p["k"])
    print("Frecuencia natural =", round(omega, 3), "rad/s (", round(omega / 6.28319, 3), "Hz )")
    print("Razon de amortiguamiento zeta =", round(zeta, 3), "->", tipo)
    print("--- Bache de", p["h"], "m de altura y", p["ancho"], "m de ancho, a", p["velocidad"], "m/s ---")
    print("t [s] | y [m] | y_punto [m/s]")
    for t, y, y_punto in tabla_bache(p, 9):
        print(round(t, 4), "|", round(y, 5) + 0.0, "|", round(y_punto, 4) + 0.0) #El + 0.0 evita que salga -0.0
    print("--- Amortiguador activo: c base =", p["c_base"], "| c max =", p["c_max"], "| umbral =", p["umbral"], "m/s ---")
    print("v [m/s] | c elegido [N*s/m]")
    velocidades = [0.0, 0.5 * p["umbral"], p["umbral"], 1.5 * p["umbral"], 2.0 * p["umbral"]]
    for v, c in c_segun_velocidad(p, velocidades):
        print(round(v, 3), "|", c)

# Prueba (se ve a ojo): quitar el # para ver la salida con los parametros por defecto
# ver_sistema({"m": 250.0, "k": 15000.0, "c_base": 1200.0, "c_max": 5000.0, "umbral": 0.5, "h": 0.10, "ancho": 1.0, "velocidad": 5.0})


def menu():
    """Recibe: nada.
    Devuelve: nada (repite el menu hasta que el usuario elija 0)."""
    p = {}
    for clave, nombre, unidad, minimo, maximo, defecto in PARAMETROS: #Se empieza con los valores por defecto
        p[clave] = defecto
    escenarios = []
    res = None #Resultado de la última simulación
    r = None #Resumen de la última simulación
    p_sim = None #Parámetros con los que se hizo esa simulación
    while True: #El menú se repite hasta que se elija salir
        print()
        print("===== SUSPENSION MASA-RESORTE-AMORTIGUADOR =====")
        print("1. Definir el sistema (parametros y aceite)")
        print("2. Simular el bache")
        print("3. Mostrar la tabla de resultados")
        print("4. Mostrar las alertas")
        print("5. Mostrar el resumen")
        print("6. Guardar este escenario")
        print("7. Comparar escenarios guardados")
        print("8. Ver datos del sistema (frecuencia, bache y amortiguador activo)")
        print("9. Comparar los tres aceites (automatico)")
        print("10. Ejecutar pruebas")
        print("0. Salir")
        opcion = input("Opcion: ").strip()
        if opcion == "1":
            errores = ["pendiente"]
            while errores != []: #Se vuelve a preguntar hasta que los parámetros sean coherentes
                p = pedir_parametros(p)
                errores = revisar_parametros(p)
                for e in errores:
                    print("Parametros incoherentes:", e)
            usar_aceite = input("Quiere sacar c base de un aceite de la tabla? (s/n): ").strip().lower()
            if usar_aceite == "s":
                p["c_base"] = elegir_aceite()
                if p["c_max"] < p["c_base"]:
                    p["c_max"] = p["c_base"] #Así c_max nunca queda por debajo de c_base
            res = None #Al cambiar el sistema hay que simular de nuevo
            r = None
            print("Sistema definido: c base =", p["c_base"], "N*s/m y c max =", p["c_max"], "N*s/m")
        elif opcion == "2":
            errores = revisar_parametros(p)
            if errores != []:
                for e in errores:
                    print("Parametros incoherentes:", e)
            else:
                p_sim = dict(p)
                res, r = correr_simulacion(p_sim)
                print("Simulacion terminada en el paso", r["paso"], "(", r["motivo"], ")")
        elif opcion == "3":
            if res is None:
                print("Primero simule (opcion 2)")
            else:
                cada = int(pedir_numero("Una fila cada", "pasos", 1, 10000, 1000))
                imprimir_tabla(res, cada)
        elif opcion == "4":
            if res is None:
                print("Primero simule (opcion 2)")
            else:
                print("--- Alertas ---")
                for a in alertas(r, p_sim):
                    print(a)
        elif opcion == "5":
            if res is None:
                print("Primero simule (opcion 2)")
            else:
                imprimir_resumen(r)
        elif opcion == "6":
            if res is None:
                print("Primero simule (opcion 2)")
            else:
                nombre = input("Nombre del escenario (Enter = automatico): ").strip()
                if nombre == "":
                    nombre = "escenario " + str(len(escenarios) + 1)
                guardar_escenario(escenarios, nombre, p_sim, r)
                print("Escenario guardado:", nombre, "(", len(escenarios), "en total )")
        elif opcion == "7":
            comparar_escenarios(escenarios)
        elif opcion == "8":
            ver_sistema(p)
        elif opcion == "9":
            for nombre_aceite in ACEITES: #Un escenario por cada aceite de la tabla
                p_aceite = dict(p)
                p_aceite["c_base"] = coeficiente_viscosidad(nombre_aceite)
                if p_aceite["c_max"] < p_aceite["c_base"]:
                    p_aceite["c_max"] = p_aceite["c_base"]
                res_aceite, r_aceite = correr_simulacion(p_aceite)
                guardar_escenario(escenarios, nombre_aceite, p_aceite, r_aceite)
            comparar_escenarios(escenarios)
        elif opcion == "10":
            probar()
        elif opcion == "0":
            print("Programa terminado")
            break
        else:
            print("Opcion no valida")


menu() #Aquí arranca el programa
