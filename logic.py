# LOGICA DE NUESTRA APP

def ruffier_index(p1:int, p2:int, p3:int) -> float:
    ''' Retorna el valor del índice según los tres cálculos de pulso para su comparación con la tabla'''
    return (4 * (p1 + p2 + p3) - 200) / 10


def check_int(number:str) -> int:
    try:
        return int(number)
    except ValueError:
        return False

