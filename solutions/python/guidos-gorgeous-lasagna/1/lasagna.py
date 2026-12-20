"""Functions used in preparing Guido's gorgeous lasagna.

Learn about Guido, the creator of the Python language:
https://en.wikipedia.org/wiki/Guido_van_Rossum

This is a module docstring, used to describe the functionality
of a module and its functions and/or classes.
"""

EXPECTED_BAKE_TIME = 40
PREPARATION_TIME = 2

def bake_time_remaining(tiempo_en_horno):
    """Calculate the bake time remaining.

    Parameters:
        elapsed_bake_time (int): The baking time already elapsed.

    Returns:
        int: The remaining bake time (in minutes) derived from 'EXPECTED_BAKE_TIME'.

    Function that takes the actual minutes the lasagna has been in the oven as
    an argument and returns how many minutes the lasagna still needs to bake
    based on the `EXPECTED_BAKE_TIME`.
    """
    return EXPECTED_BAKE_TIME - tiempo_en_horno

def preparation_time_in_minutes(numero_capas):
    """Calcula el tiempo de preparación de todas las capas.

    Parametros:
        numero_capas (int): El número de capas que se preparan.

    Returns:
        int: El tiempo en minutos que se tardará en base a la constante 'PREPARATION_TIME'.

    Función que toma el número total de capas de la lasaña y multiplica por el tiempo
    de preparación de una sola capa para calcular el total.
    """
    return PREPARATION_TIME * numero_capas

def elapsed_time_in_minutes(numer_of_layers, elapsed_bake_time):
    """ Calcula el tiempo total en cocina.

    Parametros:
        number_of_layers (int): Número total de capas a preparar.
        elapsed_bake_time (int): Tiempo en minutos que la lasaña lleva en el horno.

    Returns:
        int: Tiempo, en minutos, que se lleva en cocina preparando la lasaña.

    Calcula el tiempo invertido en el armado de todas las capas usando
    la función 'preparation_time_in_minutes' para luego sumar la variable
    'elapsed_bake_time'.
    """
    return preparation_time_in_minutes(numer_of_layers) + elapsed_bake_time
