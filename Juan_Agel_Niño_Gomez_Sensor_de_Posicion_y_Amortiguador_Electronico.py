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

c_base = 1500
c_max = 4000
umbral = 0.15

velocidades = [0.03, 0.08, 0.12, 0.20, 0.35, -0.25, 0.05]

for v in velocidades:

    c = amortiguador_activo(c_base, c_max, v, umbral)

    print("Velocidad:", v, "m/s",
          "| Amortiguamiento:", c, "N·s/m")
