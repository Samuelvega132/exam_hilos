## Análisis: hilos vs procesos

En este ejercicio, la mejor opción depende del tipo de trabajo que hagan las tareas:

- Usa **hilos** cuando las tareas pasan mucho tiempo esperando recursos externos, como red, disco o pausas simuladas con `sleep`.
- Usa **procesos** cuando el trabajo es intensivo en CPU, por ejemplo cálculos pesados, porque cada proceso corre en su propio espacio y puede aprovechar varios núcleos.

### En este caso

Como las tareas simuladas usan espera con `sleep`, normalmente los **hilos** resultan más eficientes porque tienen menor sobrecarga de creación y coordinación.

### Regla práctica

- I/O-bound: hilos.
- CPU-bound: procesos.
