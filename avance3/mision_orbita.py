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
