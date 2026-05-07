from nodo import Nodo


class RedBayesiana:
    """
    Estructura general de una Red Bayesiana.
    """

    def __init__(self):
        self.nodos = {}

    def agregar_nodo(self, nombre, dominio):
        if nombre not in self.nodos:
            self.nodos[nombre] = Nodo(nombre, dominio)

    def agregar_arista(self, padre, hijo):
        if padre not in self.nodos:
            raise ValueError(f"El nodo padre '{padre}' no existe.")
        if hijo not in self.nodos:
            raise ValueError(f"El nodo hijo '{hijo}' no existe.")

        self.nodos[padre].agregar_hijo(hijo)
        self.nodos[hijo].agregar_padre(padre)

    def asignar_tabla(self, nombre_nodo, tabla):
        if nombre_nodo not in self.nodos:
            raise ValueError(f"No existe el nodo '{nombre_nodo}' para asignar tabla.")

        self.nodos[nombre_nodo].asignar_tabla_probabilidad(tabla)

    def obtener_nodo(self, nombre):
        if nombre not in self.nodos:
            raise ValueError(f"No existe el nodo '{nombre}' en la red.")

        return self.nodos[nombre]

    def obtener_variables(self):
        return list(self.nodos.keys())

    def obtener_raices(self):
        return [
            nombre for nombre, nodo in self.nodos.items()
            if len(nodo.padres) == 0
        ]

    def mostrar_estructura(self):
        print("\n=== ESTRUCTURA DE LA RED BAYESIANA ===")

        for nombre, nodo in self.nodos.items():
            padres = ", ".join(nodo.padres) if nodo.padres else "Ninguno"
            hijos = ", ".join(nodo.hijos) if nodo.hijos else "Ninguno"

            print(f"\nNodo: {nombre}")
            print(f"  Dominio: {nodo.dominio}")
            print(f"  Padres: {padres}")
            print(f"  Hijos: {hijos}")

    def mostrar_tablas(self):
        print("\n=== TABLAS DE PROBABILIDAD ===")

        for nombre, nodo in self.nodos.items():
            print(f"\nTabla de {nombre}:")

            for fila in nodo.tabla_probabilidad:
                print(f"  Si {fila['when']} -> {fila['prob']}")

    def orden_topologico(self):
        """
        Ordena las variables para que los padres aparezcan antes que los hijos.
        Esto es necesario para la inferencia por enumeración.
        """

        visitados = set()
        orden = []

        def visitar(nombre):
            if nombre in visitados:
                return

            visitados.add(nombre)

            for hijo in self.nodos[nombre].hijos:
                visitar(hijo)

            orden.append(nombre)

        for raiz in self.obtener_raices():
            visitar(raiz)

        orden.reverse()

        if len(orden) != len(self.nodos):
            raise ValueError(
                "La red parece tener ciclos o nodos desconectados. Revisa el archivo de estructura."
            )

        return orden

    def validar_tablas(self):
        """
        Verifica que cada nodo tenga tabla y que cada fila sume 1.
        """

        for nombre, nodo in self.nodos.items():
            if not nodo.tabla_probabilidad:
                raise ValueError(f"El nodo {nombre} no tiene tabla de probabilidad.")

            for fila in nodo.tabla_probabilidad:
                suma = sum(fila["prob"].values())

                if abs(suma - 1.0) > 0.00001:
                    raise ValueError(
                        f"La tabla del nodo {nombre} tiene una fila que no suma 1: {fila}"
                    )
