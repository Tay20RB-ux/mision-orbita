# ============================================================
# Archivo: mision_orbita.py
# Curso: SOFT-01 Principios de Programación 1 - Sección SCV6
# Integrantes: Tayrin Alexa Ramírez Barrantes
# Fecha: 30/11/2026          Versión: 1.0
# Descripción: Sistema integrado Misión Órbita. Administra el ciclo
#              completo de una misión: preparación, autorización,
#              viaje, llegada, exploración, evaluación del regreso y
#              resultado final, con menú principal e historial.
# ============================================================

# ============================================================
# EJEMPLO 1: Encabezado, constantes y tuplas
# ============================================================
# ------------------------------------------------------------
# Constantes de datos fijos (tuplas y matrices fijas)
# ------------------------------------------------------------
DESTINOS = (("Luna", 3), ("Marte", 5), ("Europa", 7))
# Cada actividad: (nombre, combustible, energía, provisiones, puntos)
ACTIVIDADES = (("Analizar terreno", 0, 8, 0, 10),
               ("Recolectar muestra", 0, 12, 2, 20),
               ("Realizar observación", 0, 5, 0, 8),
               ("Sobrevolar la zona", 15, 3, 0, 25))
RECURSOS = ("combustible", "oxígeno", "energía", "provisiones")
RECURSOS_VITALES = ("oxígeno", "energía", "provisiones")
RESULTADOS = ("Regreso exitoso", "Regreso interrumpido", "Tripulación varada",
              "No autorizada", "No planificada")

# ------------------------------------------------------------
# Constantes de posición (columnas de matrices y posición de recursos)
# ------------------------------------------------------------
# Columnas de DESTINOS: (nombre, dias)
DES_NOMBRE = 0
DES_DIAS = 1
# Columnas de ACTIVIDADES: (nombre, combustible, energía, provisiones, puntos)
ACT_NOMBRE = 0
ACT_COMBUSTIBLE = 1
ACT_ENERGIA = 2
ACT_PROVISIONES = 3
ACT_PUNTOS = 4
# Posición de cada recurso en las listas recursos, requeridos y consumo
COMBUSTIBLE = 0
OXIGENO = 1
ENERGIA = 2
PROVISIONES = 3
# Columnas de la matriz bitacora: [numero, actividad, puntos]
BIT_NUMERO = 0
BIT_ACTIVIDAD = 1
BIT_PUNTOS = 2
# Columnas de la matriz historial: [numero, nombre, destino, resultado, puntos]
MIS_NUMERO = 0
MIS_NOMBRE = 1
MIS_DESTINO = 2
MIS_RESULTADO = 3
MIS_PUNTOS = 4
# Posición de cada resultado en la tupla RESULTADOS
RES_EXITOSO = 0
RES_INTERRUMPIDO = 1
RES_VARADA = 2
RES_NO_AUTORIZADA = 3
RES_NO_PLANIFICADA = 4

# ------------------------------------------------------------
# Constantes numéricas de las fórmulas
# ------------------------------------------------------------
CONSUMO_COMBUSTIBLE_DIA = 8
CONSUMO_OXIGENO_TRIPULANTE = 2
CONSUMO_ENERGIA_DIA = 5
CONSUMO_PROVISIONES_TRIPULANTE = 1
TRAYECTOS = 2
RESERVA_COMBUSTIBLE = 10
OXIGENO_EMERGENCIA = 5
ENERGIA_EXPLORACION = 10
PROVISIONES_ADICIONALES = 3
MARGEN_MINIMO_COMBUSTIBLE = 10

# ------------------------------------------------------------
# Constantes del menú principal (grupos de 1 o 2 personas)
# ------------------------------------------------------------
OPCION_PLANIFICAR = 1
OPCION_HISTORIAL = 2
OPCION_SALIR = 3


# ============================================================
# EJEMPLO 2: Preparación, lectura y cálculo de recursos
# ============================================================
# Componente A: Preparación y autorización
# ============================================================
def mostrar_destinos():
    # Se recorre la tupla DESTINOS; el contador da el número de la opción
    print("Destinos disponibles:")
    numero = 1
    for destino in DESTINOS:
        print(f"{numero}. {destino[DES_NOMBRE]} ({destino[DES_DIAS]} días)")
        numero = numero + 1


def leer_recursos():
    # El orden de lectura es el de RECURSOS, que es el orden de la lista
    recursos = []
    for recurso in RECURSOS:
        cantidad = int(input("Cantidad disponible de " + recurso + ": "))
        recursos.append(cantidad)
    return recursos


def calcular_requeridos(dias_viaje, tripulantes):
    # Fórmulas del Avance 1: ida y vuelta (TRAYECTOS) más una reserva
    requeridos = []
    combustible = dias_viaje * CONSUMO_COMBUSTIBLE_DIA * TRAYECTOS + RESERVA_COMBUSTIBLE
    oxigeno = (dias_viaje * CONSUMO_OXIGENO_TRIPULANTE * TRAYECTOS * tripulantes
               + OXIGENO_EMERGENCIA)
    energia = dias_viaje * CONSUMO_ENERGIA_DIA * TRAYECTOS + ENERGIA_EXPLORACION
    provisiones = (dias_viaje * tripulantes * CONSUMO_PROVISIONES_TRIPULANTE * TRAYECTOS
                   + PROVISIONES_ADICIONALES)
    requeridos.append(combustible)
    requeridos.append(oxigeno)
    requeridos.append(energia)
    requeridos.append(provisiones)
    return requeridos


def mostrar_resumen(nombre_mision, nombre_destino, dias_viaje, tripulantes,
                    disponibles, requeridos):
    print("Misión: " + nombre_mision)
    print("Destino: " + nombre_destino)
    print(f"Duración del viaje de ida: {dias_viaje} días")
    print(f"Tripulantes: {tripulantes}")
    for i in range(len(RECURSOS)):
        print(RECURSOS[i].capitalize() + f": disponible {disponibles[i]} | requerido {requeridos[i]}")
    # El margen indica cuánto combustible sobra después de cubrir lo requerido
    margen = disponibles[COMBUSTIBLE] - requeridos[COMBUSTIBLE]
    print(f"Margen adicional de combustible: {margen} unidades")
    if margen < MARGEN_MINIMO_COMBUSTIBLE:
        print("Advertencia: el margen adicional de combustible es bajo.")


# ============================================================
# EJEMPLO 3: Autorización mediante recorrido de recursos
# ============================================================
def autorizar_lanzamiento(disponibles, requeridos):
    # Se autoriza solo si todos los recursos cubren lo requerido
    autorizado = True
    for i in range(len(RECURSOS)):
        if disponibles[i] < requeridos[i]:
            autorizado = False
    return autorizado


# ============================================================
# EJEMPLO 4: Viaje, simulación y recursos restantes
# ============================================================
# Componente B: Viaje de ida
# ============================================================
def calcular_consumo_diario(tripulantes):
    # Consumo de un día, en el orden de RECURSOS
    consumo = []
    consumo.append(CONSUMO_COMBUSTIBLE_DIA)
    consumo.append(tripulantes * CONSUMO_OXIGENO_TRIPULANTE)
    consumo.append(CONSUMO_ENERGIA_DIA)
    consumo.append(tripulantes * CONSUMO_PROVISIONES_TRIPULANTE)
    return consumo


def viajar_al_destino(recursos, dias_viaje, tripulantes):
    # La misión ya fue autorizada: se descuenta todo el viaje de una vez
    consumo = calcular_consumo_diario(tripulantes)
    for i in range(len(RECURSOS)):
        recursos[i] = recursos[i] - consumo[i] * dias_viaje
    return recursos


def recursos_alcanzan(recursos, consumo):
    # Verdadero solo si cada recurso cubre el consumo de un día
    alcanzan = True
    for i in range(len(RECURSOS)):
        if recursos[i] < consumo[i]:
            alcanzan = False
    return alcanzan


def simular_trayecto(recursos, dias, tripulantes):
    # Simula el trayecto día a día; la lista recursos se modifica en el lugar
    consumo = calcular_consumo_diario(tripulantes)
    dias_completados = 0
    puede_continuar = True
    while dias_completados < dias and puede_continuar:
        alcanzan = recursos_alcanzan(recursos, consumo)
        if alcanzan:
            for i in range(len(RECURSOS)):
                recursos[i] = recursos[i] - consumo[i]
            dias_completados = dias_completados + 1
            print(f"Día {dias_completados} | Combustible: {recursos[COMBUSTIBLE]}"
                  f" | Oxígeno: {recursos[OXIGENO]} | Energía: {recursos[ENERGIA]}"
                  f" | Provisiones: {recursos[PROVISIONES]}")
        else:
            puede_continuar = False
    return dias_completados


def mostrar_recursos(recursos):
    print("Recursos restantes:")
    for i in range(len(RECURSOS)):
        print("- " + RECURSOS[i].capitalize() + f": {recursos[i]} unidades")


# ============================================================
# EJEMPLO 5: Exploración y bitácora
# ============================================================
# Componente C: Exploración con bitácora
# ============================================================
def mostrar_menu_actividades():
    numero = 1
    for actividad in ACTIVIDADES:
        print(f"{numero}. {actividad[ACT_NOMBRE]}")
        numero = numero + 1
    # La opción de finalizar es la cantidad de actividades + 1
    print(f"{len(ACTIVIDADES) + 1}. Finalizar exploración")


def explorar(recursos):
    print("=== EXPLORACIÓN ===")
    bitacora = []
    explorando = True
    while explorando:
        mostrar_menu_actividades()
        opcion = int(input("Seleccione una actividad: "))
        if opcion == len(ACTIVIDADES) + 1:
            print("Exploración finalizada por la tripulación.")
            explorando = False
        elif opcion >= 1 and opcion <= len(ACTIVIDADES):
            actividad = ACTIVIDADES[opcion - 1]
            # Se verifica el costo completo antes de descontar cualquier recurso
            if (recursos[COMBUSTIBLE] >= actividad[ACT_COMBUSTIBLE]
                    and recursos[ENERGIA] >= actividad[ACT_ENERGIA]
                    and recursos[PROVISIONES] >= actividad[ACT_PROVISIONES]):
                recursos[COMBUSTIBLE] = recursos[COMBUSTIBLE] - actividad[ACT_COMBUSTIBLE]
                recursos[ENERGIA] = recursos[ENERGIA] - actividad[ACT_ENERGIA]
                recursos[PROVISIONES] = recursos[PROVISIONES] - actividad[ACT_PROVISIONES]
                numero_fila = len(bitacora) + 1
                bitacora.append([numero_fila, actividad[ACT_NOMBRE], actividad[ACT_PUNTOS]])
                print(f"Actividad realizada: {actividad[ACT_NOMBRE]}. "
                      f"Puntos obtenidos: {actividad[ACT_PUNTOS]}")
            else:
                print("Recursos insuficientes para realizar la actividad. "
                      "La exploración finaliza.")
                explorando = False
        else:
            print("Opción no válida.")
    return bitacora


def contar_actividad(bitacora, nombre_actividad):
    cantidad = 0
    for fila in bitacora:
        if fila[BIT_ACTIVIDAD] == nombre_actividad:
            cantidad = cantidad + 1
    return cantidad


def calcular_puntos(bitacora):
    total = 0
    for fila in bitacora:
        total = total + fila[BIT_PUNTOS]
    return total


def mostrar_resumen_exploracion(bitacora, recursos):
    print(f"Actividades realizadas: {len(bitacora)}")
    muestras = contar_actividad(bitacora, "Recolectar muestra")
    print(f"Muestras recolectadas: {muestras}")
    puntos = calcular_puntos(bitacora)
    print(f"Puntos científicos: {puntos}")
    mostrar_recursos(recursos)


# ============================================================
# EJEMPLO 6: Regreso, supervivencia y min()
# ============================================================
# Componente D: Regreso y supervivencia
# ============================================================
def puede_regresar(recursos, dias_viaje):
    # Aquí no se exige la reserva de 10 unidades, solo el combustible del regreso
    puede = recursos[COMBUSTIBLE] >= dias_viaje * CONSUMO_COMBUSTIBLE_DIA
    return puede


def calcular_supervivencia(recursos, tripulantes):
    # Días completos que alcanza cada recurso vital (división entera)
    dias_por_recurso = []
    dias_por_recurso.append(recursos[OXIGENO] // (tripulantes * CONSUMO_OXIGENO_TRIPULANTE))
    dias_por_recurso.append(recursos[ENERGIA] // CONSUMO_ENERGIA_DIA)
    dias_por_recurso.append(recursos[PROVISIONES] // (tripulantes * CONSUMO_PROVISIONES_TRIPULANTE))
    return dias_por_recurso


def obtener_limitantes(dias_por_recurso, minimo):
    # Si hay empate en el menor valor, hay más de un recurso limitante
    limitantes = []
    for i in range(len(dias_por_recurso)):
        if dias_por_recurso[i] == minimo:
            limitantes.append(RECURSOS_VITALES[i])
    return limitantes


def regresar(recursos, dias_viaje, tripulantes):
    print("=== REGRESO ===")
    puede = puede_regresar(recursos, dias_viaje)
    if puede:
        dias_completados = simular_trayecto(recursos, dias_viaje, tripulantes)
        if dias_completados == dias_viaje:
            print("La tripulación regresó exitosamente a la Tierra.")
            mostrar_recursos(recursos)
            resultado = RESULTADOS[RES_EXITOSO]
        else:
            print(f"El regreso se interrumpió en el día {dias_completados + 1}.")
            consumo = calcular_consumo_diario(tripulantes)
            for i in range(len(RECURSOS)):
                if recursos[i] < consumo[i]:
                    print("Recurso insuficiente: " + RECURSOS[i])
            print("La tripulación no completó el regreso.")
            resultado = RESULTADOS[RES_INTERRUMPIDO]
    else:
        print("La tripulación quedó varada en el destino.")
        dias_por_recurso = calcular_supervivencia(recursos, tripulantes)
        for i in range(len(RECURSOS_VITALES)):
            print(f"Días por {RECURSOS_VITALES[i]}: {dias_por_recurso[i]}")
        minimo = min(dias_por_recurso)
        limitantes = obtener_limitantes(dias_por_recurso, minimo)
        texto_limitantes = ", ".join(limitantes)
        print(f"Supervivencia estimada: {minimo} días")
        print("Recurso(s) limitante(s): " + texto_limitantes)
        resultado = RESULTADOS[RES_VARADA]
    return resultado


# ============================================================
# EJEMPLO 7: Reporte, bitácora ordenada y ejecución
# ============================================================
# Componente E: Reporte final ordenado
# ============================================================
def obtener_puntos_actividad(fila):
    # Criterio de sorted(): la columna de puntos de la bitácora
    puntos = fila[BIT_PUNTOS]
    return puntos


def ordenar_bitacora(bitacora):
    # sorted() devuelve una matriz nueva y conserva el orden de los empates
    ordenada = sorted(bitacora, key=obtener_puntos_actividad, reverse=True)
    return ordenada


def mostrar_reporte(mision, bitacora):
    print("=== REPORTE FINAL ===")
    print("Misión: " + mision[MIS_NOMBRE])
    print("Destino: " + mision[MIS_DESTINO])
    print("Resultado: " + mision[MIS_RESULTADO])
    print(f"Puntos científicos: {mision[MIS_PUNTOS]}")
    print("Bitácora de exploración (de mayor a menor puntaje):")
    if len(bitacora) == 0:
        print("Sin actividades registradas.")
    else:
        ordenada = ordenar_bitacora(bitacora)
        for fila in ordenada:
            print(f"#{fila[BIT_NUMERO]} {fila[BIT_ACTIVIDAD]} - {fila[BIT_PUNTOS]} puntos")


def ejecutar_mision(numero):
    # Valores por defecto de una misión que no llega a ejecutarse
    print("=== PLANIFICACIÓN ===")
    nombre_mision = input("Nombre de la misión: ")
    tripulantes = int(input("Cantidad de tripulantes: "))
    mostrar_destinos()
    opcion = int(input("Seleccione un destino: "))
    bitacora = []
    nombre_destino = "Ninguno"
    resultado = RESULTADOS[RES_NO_PLANIFICADA]
    if opcion < 1 or opcion > len(DESTINOS):
        print("Opción de destino no válida. La misión no puede planificarse.")
    else:
        destino = DESTINOS[opcion - 1]
        nombre_destino = destino[DES_NOMBRE]
        dias_viaje = destino[DES_DIAS]
        disponibles = leer_recursos()
        requeridos = calcular_requeridos(dias_viaje, tripulantes)
        mostrar_resumen(nombre_mision, nombre_destino, dias_viaje, tripulantes,
                        disponibles, requeridos)
        autorizado = autorizar_lanzamiento(disponibles, requeridos)
        if autorizado:
            print("Lanzamiento autorizado.")
            print("=== VIAJE DE IDA ===")
            recursos = viajar_al_destino(disponibles, dias_viaje, tripulantes)
            print(f"La nave llegó a {nombre_destino} en {dias_viaje} días.")
            mostrar_recursos(recursos)
            bitacora = explorar(recursos)
            mostrar_resumen_exploracion(bitacora, recursos)
            # regresar() decide entre regreso exitoso, interrumpido o tripulación varada
            resultado = regresar(recursos, dias_viaje, tripulantes)
        else:
            print("Lanzamiento no autorizado. La misión debe ser revisada.")
            resultado = RESULTADOS[RES_NO_AUTORIZADA]
    puntos = calcular_puntos(bitacora)
    mision = [numero, nombre_mision, nombre_destino, resultado, puntos]
    mostrar_reporte(mision, bitacora)
    return mision


# ============================================================
# EJEMPLO 8: Menú principal e historial con sorted()
# ============================================================
# Componente F: Menú principal e historial de misiones
# ============================================================
def mostrar_menu_principal():
    print("===== MISIÓN ÓRBITA =====")
    print("1. Planificar y ejecutar una misión")
    print("2. Ver historial de misiones")
    print("3. Salir")


def obtener_puntos_mision(mision):
    # Criterio de sorted(): la columna de puntos del historial
    puntos = mision[MIS_PUNTOS]
    return puntos


def ordenar_historial(historial):
    # El historial original no cambia: sorted() devuelve una matriz nueva
    ordenado = sorted(historial, key=obtener_puntos_mision, reverse=True)
    return ordenado


def linea_mision(mision):
    texto = (f"#{mision[MIS_NUMERO]} {mision[MIS_NOMBRE]} | {mision[MIS_DESTINO]}"
             f" | {mision[MIS_RESULTADO]} | {mision[MIS_PUNTOS]} puntos")
    return texto


def mostrar_historial(historial):
    print("=== HISTORIAL DE MISIONES ===")
    if len(historial) == 0:
        print("No hay misiones registradas.")
    else:
        ordenado = ordenar_historial(historial)
        for mision in ordenado:
            texto = linea_mision(mision)
            print(texto)


def main():
    historial = []
    opcion = 0
    while opcion != OPCION_SALIR:
        mostrar_menu_principal()
        opcion = int(input("Seleccione una opción: "))
        if opcion == OPCION_PLANIFICAR:
            mision = ejecutar_mision(len(historial) + 1)
            historial.append(mision)
        elif opcion == OPCION_HISTORIAL:
            mostrar_historial(historial)
        elif opcion != OPCION_SALIR:
            print("Opción no válida.")
    print("Fin del sistema Misión Órbita.")


main()
