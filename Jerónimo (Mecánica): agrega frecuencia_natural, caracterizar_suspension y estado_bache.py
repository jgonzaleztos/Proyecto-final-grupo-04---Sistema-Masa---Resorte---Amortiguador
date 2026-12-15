Celda frecuencia_natural
import math  # Definición de la función de frecuencia natural


def frecuencia_natural(m, k):
    """Recibe m (kg) y k (N/m). Devuelve omega (rad/s)."""    # m = masa de la carrocería; k = rigidez del resorte.
                                                              # La frecuencia natural depende solo de estos dos datos.
                                                              # m y k deben ser positivos; el menú se encarga de validarlos.
    return math.sqrt(k / m)
