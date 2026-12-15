Celda frecuencia_natural
import math  # Definición de la función de frecuencia natural


def frecuencia_natural(m, k):
    """Recibe m (kg) y k (N/m). Devuelve omega (rad/s)."""    # m = masa de la carrocería; k = rigidez del resorte.
                                                              # La frecuencia natural depende solo de estos dos datos.
                                                              # m y k deben ser positivos; el menú se encarga de validarlos.
    return math.sqrt(k / m)

Prueba de frecuencia_natural
# PRUEBA: usamos valores conocidos para comprobar que la función no cambie.
# Con m = 1000 kg y k = 20000 N/m, el resultado esperado es 4.4721 rad/s.
omega = frecuencia_natural(1000, 20000)     # Los argumentos llegan en orden: m, k.
print(round(omega, 4))                      # round(..., 4) muestra solo 4 decimales.

print("OK" if abs(omega - 4.4721) < 0.001 else "ERROR") # abs(omega - 4.4721) es la distancia entre lo obtenido y lo esperado.
                                                        # Si esa distancia es menor que 0.001, la prueba pasa.

Celda caracterizar_suspension
def caracterizar_suspension(m, c, k):
    """Recibe m (kg), c (N*s/m) y k (N/m). Devuelve (omega, zeta, tipo)."""
    
    omega = math.sqrt(k / m)              # omega: frecuencia natural del sistema.
       zeta = c / (2 * math.sqrt(k * m))  # zeta: razón de amortiguamiento; compara el amortiguador real con el crítico.
    if abs(zeta - 1) < 1e-3:              # No comparamos zeta == 1 porque los decimales pueden dar 0.999999.
                                          # Por eso usamos una tolerancia de 0.001 (1e-3).
        tipo = "critico"                  # Amortiguamiento crítico: vuelve sin oscilar.
    elif zeta < 1:
        tipo = "subamortiguado"           # Oscila antes de estabilizarse.
    else:
        tipo = "sobreamortiguado"         # Se estabiliza sin oscilar.
    
    return omega, zeta, tipo              # El return entrega un paquete con los tres resultados, en este orden.

Prueba de caracterizar_suspension
omega, zeta, tipo = caracterizar_suspension(1000, 2000, 20000)  # PRUEBA con valores conocidos: m = 1000 kg, c = 2000 N*s/m y k = 20000 N/m.
                                                                # La función devuelve tres valores; los repartimos en tres cajitas.
print(round(omega, 4), round(zeta, 4), tipo)  # Muestra los tres resultados.
print("OK" if abs(omega - 4.4721) < 0.001 and abs(zeta - 0.2236) < 0.001 and tipo == "subamortiguado" else "ERROR")
# Esta línea revisa los tres valores al mismo tiempo con and:
# - omega cercano a 4.4721
# - zeta cercano a 0.2236
# - tipo exactamente "subamortiguado"

Celda estado_bache
def estado_bache(t, h, ancho, velocidad):
    """Recibe t (s), h (m), ancho (m) y velocidad (m/s). Devuelve (y, y_punto) del camino."""   # t: instante actual; h: profundidad; ancho: largo del bache; velocidad: rapidez del carro.
                                                                                                # duracion: cuánto tiempo tarda el carro en pasar el bache.
    duracion = ancho / velocidad  # Si t está entre 0 y duracion, el carro está sobre el bache.
    if 0 <= t <= duracion:
       
        y = -h * (1 - math.cos(2 * math.pi * t / duracion)) / 2                   # y: altura del camino (0 al inicio, -h en el fondo, 0 al final).
        y_punto = -h * math.pi * math.sin(2 * math.pi * t / duracion) / duracion  # y_punto: velocidad con la que sube o baja el camino.
                                                                                  # cos y sin vienen de math y hacen que la entrada y salida sean suaves.
    else:
        y = 0.0        # Fuera del bache no hay hueco: camino plano.
        y_punto = 0.0
    return y, y_punto  # Entrega los dos valores en un paquete: primero y, después y_punto.

Prueba de estado_bache
y, yp = estado_bache(0.1, 0.1, 2.0, 10.0) # PRIMERA PRUEBA: en t = 0.1 s el carro está justo en el fondo del bache.
print(round(y, 6), round(yp, 6))          # Muestra y e y_punto con 6 decimales.
print("OK" if abs(y + 0.1) < 1e-9 and abs(yp) < 1e-9 else "ERROR")  # y debe ser -0.1; por eso comparamos abs(y + 0.1) con 0.
                                                                    # yp debe ser 0; por eso comparamos abs(yp) con 0.
y2, yp2 = estado_bache(0.0, 0.1, 2.0, 10.0)                # SEGUNDA PRUEBA: en t = 0 s el carro todavía no ha entrado al bache.
print("OK" if y2 == 0.0 and abs(yp2) < 1e-12 else "ERROR") # Aquí y2 debe ser exactamente 0.0 y yp2 debe ser casi 0.






