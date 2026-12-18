# Proyecto-final-grupo-04---Sistema-Masa---Resorte---Amortiguador

# Grupo 4 — Proyecto final: simulador masa-resorte-amortiguador

Proyecto de *Programación de Computadores (2026-II)*. Simula la suspensión de un vehículo que pasa por un bache, usando un modelo masa-resorte-amortiguador y un menú interactivo en Python.

*Integrantes*
- Jerónimo Lozano — Mecánica
- Juan Ángel Niño — Eléctrica
- Juan Esteban González — Química

## Como funciona el proyecto

- Para el planteamiento de las funciones se manejo un algoritmo base el cual fue:

1.Establecer los datos necesarios para configurar el sistema de suspensión.
  
2.Realizar los cálculos matemáticos necesarios para caracterizar el comportamiento del sistema.

3.Diseñar estructuras condicionales para clasificar el comportamiento y tomar decisiones según las condiciones establecidas.

4.Determinar cómo influye la irregularidad del camino sobre el sistema.

5.Evaluar las condiciones de vibración para seleccionar el comportamiento del amortiguador electrónico.

6.Organizar y almacena la información obtenida durante el proceso.

7.Comprobar que los datos sean correctos y que las funciones produzcan los resultados esperados.

8.Presentar los resultados de los cálculos y las comprobaciones realizadas.


- Lógica central: el programa recibe información, la procesa, evalúa las condiciones del sistema, toma decisiones y verifica los resultados para representar el comportamiento de una suspensión vehicular.

- La carrocería se modela como una masa m apoyada en un resorte k y un amortiguador c. El bache es la entrada del camino y(t), con profundidad h, ancho ancho y velocidad de paso velocidad.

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

1. Funciones_Sistema_Masa_Resorte_Amortiguador_Grupo04_Entrega1.py — Codigo unificado del programa.
2. Menu_Simulacion_de_Suspecion_de_un_vehiculo_al_pasar_un_bache.py — simulación completa con menú.
3. Commits de cada integrante — contiene las funciones base y pruebas por celda.
4. README.md — el documento presente.
5. Links de las funciones en el colab para probar su funcionamiento

## Cómo ejecutar

1. Abrir el notebook en Google Colab, Jupyter Notebook o JupyterLab.
2. Ejecutar las celdas en orden (de arriba hacia abajo).
3. En la Entrega 1, la celda final ejecuta probar() y deben verse 7 pruebas con OK.
4. En la Entrega 2, ejecutar la celda de funciones y luego la celda del menú; interactuar con las opciones en consola.

## Funciones (Entrega 1)

| Integrante | Carrera | Funciones |
|---|---|---|
| Jerónimo Lozano | Mecánica | frecuencia_natural, caracterizar_suspension, estado_bache |
| Juan Ángel Niño | Eléctrica | amortiguador_activo, sensor_posicion |
| Juan Esteban González | Química | validar_numero, coeficiente_viscosidad, probar() |

Cada función tiene su prueba. La función probar() reúne casos conocidos y reporta OK/ERROR.

## Menú (Entrega 2)

El programa se controla desde menu() y se repite hasta elegir 0, en el caso cual el programa se reinicia, las opciones son las siguientes:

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

