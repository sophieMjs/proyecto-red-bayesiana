# Proyecto Red Bayesiana

**Motor de Inferencia por Enumeración con archivos TXT**

## Diagramas

Red de ejemplo de clase:

```mermaid
flowchart LR
    Rain --> Maintenance
    Rain --> Train
    Maintenance --> Train
    Train --> Appointment
```

Arquitectura del programa:

```mermaid
flowchart LR
    T1[red.txt] --> L[LectorArchivos]
    T2[probabilidades.txt] --> L
    L --> R[RedBayesiana<br/>Nodo + tablas de probabilidad]
    R --> M[MotorInferencia<br/>enumeración + normalización]
    Q["main.py --query --evidence"] --> M
    M --> S["P(X | evidencia)"]
```

Motor genérico que responde consultas `P(X | evidencia)` sobre cualquier red bayesiana descrita en archivos de texto. El enunciado está en [enunciado.pdf](enunciado.pdf).

Este proyecto implementa un motor genérico de inferencia para Redes Bayesianas.

Sirve para consultas de la forma:

P(X | evidencia)

Ejemplo:

P(Appointment | Rain=light, Maintenance=no)

## Archivos principales

- `nodo.py`: clase Nodo.
- `red_bayesiana.py`: estructura de la Red Bayesiana.
- `lector_archivos.py`: lectura de archivos `.txt`.
- `motor_inferencia.py`: algoritmo de inferencia por enumeración.
- `main.py`: ejecución del programa.

## Archivos TXT de datos

En la carpeta `data/` hay dos ejemplos:

### Ejemplo de clase

- `red_clase.txt`
- `probabilidades_clase.txt`

Red:

Rain -> Maintenance  
Rain -> Train  
Maintenance -> Train  
Train -> Appointment  

### Ejemplo adicional

- `red_nueva_ejemplo.txt`
- `probabilidades_nueva_ejemplo.txt`

Sirve para probar que el motor funciona con otra red.

## Cómo ejecutar el ejemplo de clase

Desde la carpeta del proyecto:

```bash
python main.py
```

Consulta por defecto:

```text
P(Appointment | Rain=light, Maintenance=no)
```

## Ejecutar otra consulta

```bash
python main.py --query Appointment --evidence Rain=heavy Maintenance=yes
```

## Ejecutar con otra red

```bash
python main.py --network data/red_nueva_ejemplo.txt --cpt data/probabilidades_nueva_ejemplo.txt --query LlegarTarde --evidence Lluvia=si
```

## Ocultar traza

```bash
python main.py --no-trace
```

# Formato de red TXT

```txt
NODES
Rain: none, light, heavy
Maintenance: yes, no
Train: on_time, delayed
Appointment: attend, miss

EDGES
Rain -> Maintenance
Rain -> Train
Maintenance -> Train
Train -> Appointment
```

## Reglas del archivo de red

1. Primero va la sección `NODES`.
2. Cada nodo se escribe así:

```txt
NombreNodo: valor1, valor2, valor3
```

3. Después va la sección `EDGES`.
4. Cada dependencia se escribe así:

```txt
Padre -> Hijo
```

# Formato de probabilidades TXT

Para un nodo sin padres:

```txt
[NODE Rain]
when:
prob: none=0.7, light=0.2, heavy=0.1
```

Para un nodo con padres:

```txt
[NODE Maintenance]
when: Rain=none
prob: yes=0.4, no=0.6

when: Rain=light
prob: yes=0.2, no=0.8
```

## Reglas del archivo de probabilidades

1. Cada nodo tiene un bloque:

```txt
[NODE NombreNodo]
```

2. Cada fila de la tabla tiene:

```txt
when: condiciones
prob: probabilidades
```

3. Si el nodo no tiene padres, se deja `when:` vacío.

4. Cada línea de probabilidades debe sumar 1.

Ejemplo válido:

```txt
prob: yes=0.4, no=0.6
```

porque:

```txt
0.4 + 0.6 = 1
```

## Comentarios

Puedes escribir comentarios con `#`.

Ejemplo:

```txt
# Esto es un comentario
```


---

Proyecto del curso de Inteligencia Artificial, Pontificia Universidad Javeriana.
**Grupo Axiom:** Sophie Mejía · Santiago Ibáñez · Joel Martínez · Esteban Blanco
