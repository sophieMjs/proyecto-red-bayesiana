class MotorInferencia:
    """
    Motor de Inferencia Bayesiana por Enumeración.

    Calcula consultas de la forma:

    P(X | evidencia)
    """

    def __init__(self, red):
        self.red = red
        self.traza = []

    def consultar(self, variable_consulta, evidencia, mostrar_traza=True):
        self.traza = []

        if variable_consulta not in self.red.nodos:
            raise ValueError(f"La variable de consulta '{variable_consulta}' no existe en la red.")

        for variable in evidencia:
            if variable not in self.red.nodos:
                raise ValueError(f"La variable de evidencia '{variable}' no existe en la red.")

        orden_variables = self.red.orden_topologico()

        variables_ocultas = [
            variable for variable in orden_variables
            if variable != variable_consulta and variable not in evidencia
        ]

        self.traza.append("\n=== TRAZA DE INFERENCIA POR ENUMERACIÓN ===")
        self.traza.append(f"Consulta: P({variable_consulta} | {evidencia})")
        self.traza.append(f"Orden topológico: {orden_variables}")
        self.traza.append(f"Variable consulta X: {variable_consulta}")
        self.traza.append(f"Variables evidencia E: {evidencia}")
        self.traza.append(f"Variables ocultas Y: {variables_ocultas}")
        self.traza.append("")

        distribucion = {}
        nodo_consulta = self.red.obtener_nodo(variable_consulta)

        for valor in nodo_consulta.dominio:
            evidencia_extendida = evidencia.copy()
            evidencia_extendida[variable_consulta] = valor

            self.traza.append(f"Evaluando {variable_consulta} = {valor}")

            distribucion[valor] = self._enumerar_todas(
                orden_variables,
                evidencia_extendida,
                nivel=1
            )

            self.traza.append(
                f"Resultado parcial sin normalizar para {variable_consulta}={valor}: {distribucion[valor]}"
            )
            self.traza.append("")

        distribucion_normalizada = self._normalizar(distribucion)

        self.traza.append("Distribución sin normalizar:")
        self.traza.append(str(distribucion))
        self.traza.append("")
        self.traza.append("Distribución normalizada:")
        self.traza.append(str(distribucion_normalizada))

        if mostrar_traza:
            print("\n".join(self.traza))

        return distribucion_normalizada

    def _enumerar_todas(self, variables, evidencia, nivel):
        if len(variables) == 0:
            return 1.0

        primera = variables[0]
        resto = variables[1:]
        nodo = self.red.obtener_nodo(primera)

        indentacion = "  " * nivel

        if primera in evidencia:
            valor = evidencia[primera]
            probabilidad = nodo.obtener_probabilidad(valor, evidencia)

            self.traza.append(
                f"{indentacion}{primera} observado como {valor}: P({primera}={valor} | padres) = {probabilidad}"
            )

            return probabilidad * self._enumerar_todas(resto, evidencia, nivel + 1)

        suma = 0.0

        self.traza.append(
            f"{indentacion}{primera} es oculta. Se enumeran sus valores: {nodo.dominio}"
        )

        for valor in nodo.dominio:
            evidencia_extendida = evidencia.copy()
            evidencia_extendida[primera] = valor

            probabilidad = nodo.obtener_probabilidad(valor, evidencia_extendida)

            self.traza.append(
                f"{indentacion}Probando {primera}={valor}: P({primera}={valor} | padres) = {probabilidad}"
            )

            resultado = probabilidad * self._enumerar_todas(
                resto,
                evidencia_extendida,
                nivel + 1
            )

            self.traza.append(
                f"{indentacion}Resultado acumulado para {primera}={valor}: {resultado}"
            )

            suma += resultado

        self.traza.append(f"{indentacion}Suma total para {primera}: {suma}")

        return suma

    def _normalizar(self, distribucion):
        suma = sum(distribucion.values())

        if suma == 0:
            raise ValueError("No se puede normalizar porque la suma de probabilidades es 0.")

        return {
            valor: probabilidad / suma
            for valor, probabilidad in distribucion.items()
        }
