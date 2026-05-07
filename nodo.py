class Nodo:
    """
    Representa un nodo de una Red Bayesiana.

    Cada nodo tiene:
    - nombre
    - dominio de valores posibles
    - padres
    - hijos
    - tabla de probabilidad condicional
    """

    def __init__(self, nombre, dominio):
        self.nombre = nombre
        self.dominio = dominio
        self.padres = []
        self.hijos = []
        self.tabla_probabilidad = []

    def agregar_padre(self, padre):
        if padre not in self.padres:
            self.padres.append(padre)

    def agregar_hijo(self, hijo):
        if hijo not in self.hijos:
            self.hijos.append(hijo)

    def asignar_tabla_probabilidad(self, tabla):
        self.tabla_probabilidad = tabla

    def obtener_probabilidad(self, valor, evidencia):
        """
        Retorna P(self.nombre = valor | padres).

        evidencia es un diccionario, por ejemplo:
        {
            "Rain": "light",
            "Maintenance": "no"
        }
        """

        for fila in self.tabla_probabilidad:
            condiciones = fila["when"]
            probabilidades = fila["prob"]

            coincide = True

            for padre in self.padres:
                if padre not in evidencia:
                    raise ValueError(
                        f"Falta el valor del padre '{padre}' para calcular P({self.nombre})."
                    )

                if condiciones.get(padre) != evidencia[padre]:
                    coincide = False
                    break

            if coincide:
                if valor not in probabilidades:
                    raise ValueError(
                        f"El valor '{valor}' no aparece en la tabla de probabilidad del nodo {self.nombre}."
                    )

                return probabilidades[valor]

        raise ValueError(
            f"No se encontró una fila en la tabla de {self.nombre} para la evidencia: {evidencia}"
        )
