# Proyecto-final-grupo-04---Sistema-Masa---Resorte---Amortiguador

# Grupo 4 — Proyecto final: simulador masa-resorte-amortiguador

Proyecto de *Programación de Computadores (2026-II)*. Simula la suspensión de un vehículo que pasa por un bache, usando un modelo masa-resorte-amortiguador y un menú interactivo en Python.

*Integrantes*
- Jerónimo Lozano — Mecánica
- Juan Ángel Niño — Eléctrica
- Juan Esteban González — Química

## Como funciona el proyecto

La carrocería se modela como una masa m apoyada en un resorte k y un amortiguador c. El bache es la entrada del camino y(t), con profundidad h, ancho ancho y velocidad de paso velocidad.

Ecuaciones usadas:

- Modelo base:
$$
m x'' = -c x' - k x
$$

- Modelo con bache:
$$
m x'' = -c (x' - y') - k (x - y)
$$

- Frecuencia natural y razón de amortiguamiento:
$$
\omega = \sqrt{k/m} \qquad \zeta = c/(2\sqrt{k m})
$$

- Perfil del bache (para 0 <= t <= T, con T = ancho/velocidad):
$$
y(t) = -h(1 - \cos(2\pi t/T))/2
$$

- Velocidad vertical del camino:
$$
y'(t) = -h\pi\sin(2\pi t/T)/T
$$

Fuera del bache: y = 0 y y' = 0.

## Archivos

- Entrega1.ipynb — Entrega 1: funciones base y pruebas por celda.
- Simulación_de_suspensión_de_un_vehiculo_al_pasar_un_bache.ipynb — Entrega 2: simulación completa con menú.
- Guion_Sustentacion.tex / Guion_Sustentacion.pdf — guion de sustentación.
- README.md — este documento.

> Nota: en la carpeta superior (Programación/) también están las copias de trabajo Proyecto_final_grupo_04_Sistema_Masa_Resorte_Amortiguador.ipynb y Simulación_de_suspensión_de_un_vehiculo_al_pasar_un_bache.ipynb.

## Cómo ejecutar

1. Abrir el notebook en Google Colab, Jupyter Notebook o JupyterLab.
2. Ejecutar las celdas en orden (de arriba hacia abajo).
3. En la Entrega 1, la celda final ejecuta probar() y deben verse 7 pruebas con OK.
4. En la Entrega 2, ejecutar la celda de funciones y luego la celda del menú; interactuar con las opciones en consola.

No requiere instalar librerías externas: usa Python estándar y math.

## Funciones (Entrega 1)

| Integrante | Carrera | Funciones |
|---|---|---|
| Jerónimo Lozano | Mecánica | frecuencia_natural, caracterizar_suspension, estado_bache |
| Juan Ángel Niño | Eléctrica | amortiguador_activo, calcular_paso (en la versión integrada) / sensor_posicion |
| Juan Esteban González | Química | validar_numero, coeficiente_viscosidad, probar() |

Cada función tiene su prueba. La función probar() reúne casos conocidos y reporta OK/ERROR.

## Menú (Entrega 2)

El programa se controla desde menu() y se repite hasta elegir 0:

1. Definir el sistema (parámetros y aceite)
2. Simular el bache
3. Mostrar la tabla de resultados
4. Mostrar las alertas
5. Mostrar el resumen
6. Guardar este escenario
7. Comparar escenarios guardados
8. Ver datos del sistema (frecuencia, bache y amortiguador activo)
9. Comparar los tres aceites (automático)
10. Ejecutar pruebas
11. Salir

## Conexión entre funciones

- validar_numero y coeficiente_viscosidad validan y preparan los datos de entrada.
- frecuencia_natural y caracterizar_suspension describen el comportamiento mecánico del sistema.
- estado_bache entrega la posición y velocidad del camino (y, y_punto).
- amortiguador_activo selecciona c_base o c_max según el umbral de vibración.
- calcular_paso avanza la simulación un paso dt usando el modelo con bache.
- simular/correr_simulacion ejecutan el ciclo de simulación y guardan resultados para tabla, alertas, resumen y comparación.

## Uso de IA

Se usó IA como apoyo para organizar la estructura del código, pues en un inicio estaba muy desordenada, revisar errores, hacer mas comprensibles los comentarios, y preparar la documentación, corrigiendo errores de redacción y con la claridad de lo escrito.

