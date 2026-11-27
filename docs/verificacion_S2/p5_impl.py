import math
def sugerir_pedido(ultimos):
    if any(c < 0 for c in ultimos):
        raise ValueError("cantidad negativa")
    if not ultimos:
        return 0
    ultimas = ultimos[-3:]
    return math.ceil(sum(ultimas) / len(ultimas))
