def sensor_posicion(x, t):

#Recibe: la posición de la carrocería y el tiempo.
#Devuelve: la posición medida con límite de +-0.20 m y resolución de 4 decimales, y el instante de medición.

    limite = 0.20 # Rango máximo que alcanza a medir el sensor (+-20 cm)
    if x > limite:
        posicion = limite
    elif x < -limite:
        posicion = -limite
    else:
        posicion = round(x, 4) # Resolución del sensor (0.1 mm)

    tiempo = round(t, 4)
    return posicion, tiempo

# Prueba de el sensor de posicion:

    def probar():

# Caso 1: ok
    resultado = sensor_posicion(0.125678, 1.5)
    esperado = (0.1257, 1.5)

    if resultado == esperado:
        print("Caso 1: OK")
    else:
        print("Caso 1: ERROR")


# Caso 2: ok
    resultado = sensor_posicion(-0.15432, 2.5)
    esperado = (-0.1543, 2.5)

    if resultado == esperado:
        print("Caso 2: OK")
    else:
        print("Caso 2: ERROR")


# Caso 3: ok
    resultado = sensor_posicion(0.30, 3.0)
    esperado = (0.20, 3.0)

    if resultado == esperado:
        print("Caso 3: OK")
    else:
        print("Caso 3: ERROR")

# Caso 4: error
    resultado = sensor_posicion(0.10, 6.0)
    esperado = (0.15, 6.0)

    if resultado == esperado:
        print("Caso 6: OK")
    else:
        print("Caso 6: ERROR")


# Caso 5: error
    resultado = sensor_posicion(-0.10, 7.0)
    esperado = (-0.10, 8.0)

    if resultado == esperado:
        print("Caso 7: OK")
    else:
        print("Caso 7: ERROR")

#Esta funcion decidi reescribirla de una forma que me parecia mas eficiente, 
#pero no se pudo integrar con la unificada, que habia sido hecha con la version anterior de esta funcion por que empezaba a causar errores.

 #---------------------------------------------------------------------------------------------------------

def amortiguador_activo(c_base, c_max, v, umbral):   # Definición de la función del amortiguador activo

#Recibe: el amortiguamiento base, el máximo, la velocidad de vibración y el límite establecido.
#Devuelve: el amortiguamiento que se utilizará.

    if abs(v) > umbral:
        c = c_max
    else:
        c = c_base
    return c


# Prueba del amortiguador:

# Caso 1: OK

resultado = amortiguador_activo(1500, 4000, 0.03, 0.15)
esperado = 1500

if resultado == esperado:
    print("Caso 1: OK")
else:
    print("Caso 1: ERROR")


# Caso 2: OK

resultado = amortiguador_activo(1500, 4000, 0.20, 0.15)
esperado = 4000

if resultado == esperado:
    print("Caso 2: OK")
else:
    print("Caso 2: ERROR")


# Caso 3: OK

resultado = amortiguador_activo(1500, 4000, -0.25, 0.15)
esperado = 4000

if resultado == esperado:
    print("Caso 3: OK")
else:
    print("Caso 3: ERROR")


# Caso 4: ERROR

resultado = amortiguador_activo(1500, 4000, 0.08, 0.15)
esperado = 4000

if resultado == esperado:
    print("Caso 4: OK")
else:
    print("Caso 4: ERROR")


# Caso 5: ERROR

resultado = amortiguador_activo(1500, 4000, 0.35, 0.15)
esperado = 1500

if resultado == esperado:
    print("Caso 5: OK")
else:
    print("Caso 5: ERROR")
