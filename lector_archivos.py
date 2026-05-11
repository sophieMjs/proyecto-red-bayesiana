from red_bayesiana import RedBayesiana


class LectorArchivos:
    """
    Lee la red y las tablas desde archivos .txt.

    Archivo de estructura:
    - Sección NODES
    - Sección EDGES

    Archivo de probabilidades:
    - Bloques [NODE Nombre]
    - Líneas when:
    - Líneas prob:
    """

    @staticmethod
    def cargar_red(ruta_estructura, ruta_tablas):
        red = LectorArchivos.cargar_estructura(ruta_estructura)
        LectorArchivos.cargar_tablas(ruta_tablas, red)
        red.validar_tablas()
        return red

    @staticmethod
    def limpiar_linea(linea):
        """
        Elimina espacios y comentarios.
        Todo lo que esté después de # se ignora.
        """

        linea = linea.split("#", 1)[0]
        return linea.strip()

    @staticmethod
    def cargar_estructura(ruta_estructura):
        red = RedBayesiana()
        seccion_actual = None
        aristas_pendientes = []

        with open(ruta_estructura, "r", encoding="utf-8") as archivo:
            for numero_linea, linea in enumerate(archivo, start=1):
                linea = LectorArchivos.limpiar_linea(linea)

                if not linea:
                    continue

                linea_mayus = linea.upper()

                if linea_mayus == "NODES":
                    seccion_actual = "NODES"
                    continue

                if linea_mayus == "EDGES":
                    seccion_actual = "EDGES"
                    continue

                if seccion_actual == "NODES":
                    if ":" not in linea:
                        raise ValueError(
                            f"Error en línea {numero_linea}: un nodo debe tener formato Nombre: valor1, valor2"
                        )

                    nombre, dominio_txt = linea.split(":", 1)
                    nombre = nombre.strip()
                    dominio = [
                        valor.strip()
                        for valor in dominio_txt.split(",")
                        if valor.strip()
                    ]

                    if not nombre:
                        raise ValueError(f"Error en línea {numero_linea}: el nodo no tiene nombre.")

                    if not dominio:
                        raise ValueError(f"Error en línea {numero_linea}: el nodo {nombre} no tiene dominio.")

                    red.agregar_nodo(nombre, dominio)

                elif seccion_actual == "EDGES":
                    if "->" not in linea:
                        raise ValueError(
                            f"Error en línea {numero_linea}: una arista debe tener formato Padre -> Hijo"
                        )

                    padre, hijo = linea.split("->", 1)
                    padre = padre.strip()
                    hijo = hijo.strip()
                    aristas_pendientes.append((padre, hijo))

                else:
                    raise ValueError(
                        f"Error en línea {numero_linea}: debes escribir primero la sección NODES o EDGES."
                    )

        for padre, hijo in aristas_pendientes:
            red.agregar_arista(padre, hijo)

        return red

    @staticmethod
    def cargar_tablas(ruta_tablas, red):
        nodo_actual = None
        when_actual = None
        tablas = {}

        with open(ruta_tablas, "r", encoding="utf-8") as archivo:
            for numero_linea, linea in enumerate(archivo, start=1):
                linea = LectorArchivos.limpiar_linea(linea)

                if not linea:
                    continue

                if linea.startswith("[NODE ") and linea.endswith("]"):
                    nodo_actual = linea[6:-1].strip()

                    if nodo_actual not in red.nodos:
                        raise ValueError(
                            f"Error en línea {numero_linea}: el nodo '{nodo_actual}' no existe en la red."
                        )

                    if nodo_actual not in tablas:
                        tablas[nodo_actual] = []

                    when_actual = None
                    continue

                if nodo_actual is None:
                    raise ValueError(
                        f"Error en línea {numero_linea}: primero debes declarar un bloque [NODE Nombre]."
                    )

                if linea.startswith("when:"):
                    contenido = linea[len("when:"):].strip()
                    when_actual = LectorArchivos.parsear_asignaciones(contenido, numero_linea)
                    continue

                if linea.startswith("prob:"):
                    if when_actual is None:
                        raise ValueError(
                            f"Error en línea {numero_linea}: antes de prob debes escribir when."
                        )

                    contenido = linea[len("prob:"):].strip()
                    probabilidades = LectorArchivos.parsear_probabilidades(contenido, numero_linea)

                    tablas[nodo_actual].append(
                        {
                            "when": when_actual,
                            "prob": probabilidades
                        }
                    )

                    when_actual = None
                    continue

                raise ValueError(
                    f"Error en línea {numero_linea}: línea no reconocida: {linea}"
                )

        for nombre_nodo, tabla in tablas.items():
            red.asignar_tabla(nombre_nodo, tabla)

    @staticmethod
    def parsear_asignaciones(texto, numero_linea):
        """
        Convierte:
        Rain=light, Maintenance=no

        En:
        {
            "Rain": "light",
            "Maintenance": "no"
        }

        Si el texto está vacío, retorna {}.
        """

        if texto == "":
            return {}

        asignaciones = {}

        partes = texto.split(",")

        for parte in partes:
            if "=" not in parte:
                raise ValueError(
                    f"Error en línea {numero_linea}: asignación inválida '{parte}'. Usa Variable=valor."
                )

            variable, valor = parte.split("=", 1)
            variable = variable.strip()
            valor = valor.strip()

            if not variable or not valor:
                raise ValueError(
                    f"Error en línea {numero_linea}: asignación incompleta '{parte}'."
                )

            asignaciones[variable] = valor

        return asignaciones

    @staticmethod
    def parsear_probabilidades(texto, numero_linea):
        """
        Convierte:
        yes=0.4, no=0.6

        En:
        {
            "yes": 0.4,
            "no": 0.6
        }
        """

        if texto == "":
            raise ValueError(f"Error en línea {numero_linea}: prob no puede estar vacío.")

        probabilidades = {}
        partes = texto.split(",")

        for parte in partes:
            if "=" not in parte:
                raise ValueError(
                    f"Error en línea {numero_linea}: probabilidad inválida '{parte}'. Usa valor=numero."
                )

            valor, probabilidad_txt = parte.split("=", 1)
            valor = valor.strip()
            probabilidad_txt = probabilidad_txt.strip()

            try:
                probabilidad = float(probabilidad_txt)
            except ValueError:
                raise ValueError(
                    f"Error en línea {numero_linea}: '{probabilidad_txt}' no es un número válido."
                )

            probabilidades[valor] = probabilidad

        return probabilidades
