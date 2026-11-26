N=1000
BETA=0.3
GAMMA=0.1
ESTADO_INICIAL=(999, 1, 0, 0)  # S, I, R, V en el día 0, hay solo 1 infectado
TASA_VACUNACION=0.02
UMBRAL_INFECTADOS=50
DIAS=400
TOLERANCIA=0.01  # Personas por día


def calcular_tasas(estado, tasa_vacunacion):  #Nos dice cómo cambia cada 3 grupos
    S, I, R, V = estado
    infecciones = BETA * S * I / N
    recuperaciones = GAMMA * I
    vacunados = tasa_vacunacion * S
    dS_dt=-infecciones - vacunados
    dI_dt=infecciones - recuperaciones
    dR_dt=recuperaciones
    dV_dt=vacunados
    return dS_dt, dI_dt, dR_dt, dV_dt


def avanzar(estado, tasas, tiempo):
    return tuple(valor + tiempo * tasa for valor, tasa in zip(estado, tasas)) #empareja los estados que es lo que hay ahora, las tasas sin las que nos dicen qué tanto está cambiando esa cantidad 


def paso_rk4(estado, tasa_vacunacion, h=1.0):
    k1 = calcular_tasas(estado, tasa_vacunacion) #Calcula el estado al inicio del día
    k2 = calcular_tasas(avanzar(estado, k1, h / 2), tasa_vacunacion) #Estima el estado a mitad del día
    k3 = calcular_tasas(avanzar(estado, k2, h / 2), tasa_vacunacion) #Vuelve a estimar el estado a la mitad del día
    k4 = calcular_tasas(avanzar(estado, k3, h), tasa_vacunacion) #Estima el estado al final del día usando k3

    # El paso con este promedio coincide con Taylor hasta orden cuatro
    pendiente = tuple(
        (a + 2 * b + 2 * c + d) / 6 for a, b, c, d in zip(k1, k2, k3, k4)
    )
    return avanzar(estado, pendiente, h)


def simular(preventiva, subpasos=1):
    if not isinstance(subpasos, int) or subpasos < 1:
        raise ValueError("subpasos debe ser un entero positivo")
    h = 1.0 / subpasos
    historial=[ESTADO_INICIAL]
    vacunacion_activa=preventiva
    ultimo_dia_con_cambios=0

    for dia in range(1, DIAS + 1):
        estado = historial[-1]
        I = estado[1]
        if I >= UMBRAL_INFECTADOS:
            vacunacion_activa = True

        if vacunacion_activa:
            tasa = TASA_VACUNACION #si la vacunación está activa, usa el 0.2 de la tasa de vacunación que ya está definida
        else:
            tasa = 0.0

        # Se conserva un solo estado por día, aunque RK4 use pasos más pequeños.
        siguiente = estado
        for _ in range(subpasos):
            siguiente = paso_rk4(siguiente, tasa, h)
        historial.append(siguiente)

        if max(abs(nuevo - previo) for previo, nuevo in zip(estado, siguiente)) >= TOLERANCIA: #Evaluará el cambio más grande para comenzar a tener un panorama de cuándo comenzará a haber equilibrio
            ultimo_dia_con_cambios = dia

    # Primer paso de la racha final de cambios pequeños. Exigimos al menos 7 días.
    equilibrio = None
    if DIAS-ultimo_dia_con_cambios>=7:
        equilibrio = ultimo_dia_con_cambios + 1

    return historial, equilibrio
