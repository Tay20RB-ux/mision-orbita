# Misión Órbita

Sistema integrado en Python que administra el ciclo completo de una misión de exploración espacial mediante un simulador básico con unidades ficticias: preparación, autorización, viaje de ida, llegada, exploración con bitácora, evaluación del regreso, supervivencia si la tripulación queda varada, reporte final ordenado, menú principal e historial de misiones.

Proyecto del curso **SOFT-01 Principios de programación 1**, sección **SCV6**, periodo **C3-2026**, Universidad CENFOTEC.

## Integrante

- Tayrin Alexa Ramírez Barrantes (trabajo individual).

## Estructura del repositorio

```text
mision-orbita/
├── README.md
├── avance1/                      (archivos del primer avance)
├── avance2/                      (archivos del segundo avance)
├── avance3/
│   └── mision_orbita.py          (sistema integrado)
└── documentacion/
    └── avance3_mision_orbita.pdf (tabla de variables, diagramas, código y casos de prueba)
```

## Cómo ejecutar el sistema

1. Instalar Python 3.
2. Abrir una terminal dentro de la carpeta `avance3`.
3. Ejecutar el programa:

   ```bash
   python mision_orbita.py
   ```

4. Utilizar el menú principal:
   - **1.** Planificar y ejecutar una misión.
   - **2.** Ver el historial de misiones, ordenado de mayor a menor puntaje.
   - **3.** Salir del sistema.

El programa no requiere instalar librerías externas. Los datos solicitados se ingresan como números enteros positivos.

## Componentes del sistema

- **Preparación y autorización:** selección del destino, lectura de recursos, cálculo de recursos requeridos y verificación de las condiciones de lanzamiento.
- **Viaje de ida:** simulación del trayecto y actualización de los recursos disponibles.
- **Exploración:** selección de actividades científicas y registro de resultados en una bitácora.
- **Regreso y supervivencia:** evaluación de los recursos para regresar y cálculo de los días de supervivencia cuando la tripulación queda varada.
- **Reporte e historial:** presentación del resultado de la misión, ordenamiento de la bitácora y consulta del historial.

## Convenciones y restricciones de programación

- El sistema integrado se entrega en un único archivo llamado `mision_orbita.py`, con la llamada `main()` como última línea.
- Los nombres de variables y funciones son descriptivos y utilizan `snake_case`.
- Las constantes se escriben en MAYÚSCULAS y se declaran al inicio.
- Los datos fijos se organizan en las tuplas y matrices `DESTINOS`, `ACTIVIDADES`, `RECURSOS` y `RESULTADOS`, utilizando constantes de posición para acceder a sus elementos.
- Se utiliza indentación de cuatro espacios, espacios alrededor de los operadores y líneas en blanco entre bloques lógicos.
- Los datos se comunican entre funciones mediante parámetros y valores de retorno; no se utilizan variables globales.
- Cada función que devuelve un valor tiene un único `return`, ubicado al final.
- No se utilizan `break`, `continue`, `exit()`, `quit()`, diccionarios, conjuntos, `sum()`, `count()`, `sort()`, listas por comprensión, `lambda`, clases, archivos ni módulos importados.
- Para el cálculo del menor valor y el ordenamiento se utilizan `min()` y `sorted()`. El historial y la bitácora se ordenan sin modificar las matrices originales.
- Los mensajes de consola presentan las unidades y los formatos establecidos para el proyecto.

## Documentación

La carpeta `documentacion/` contiene el PDF de la entrega, con la tabla de variables, los diagramas de flujo, el código y los casos de prueba del sistema.
