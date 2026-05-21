def inverter (texto) -> str:
    return texto[::-1]

def contar_vogais (texto) -> int:
    return sum(1 for c in texto.lower() if c in 'aeiou')

def e_palindromo (texto) -> bool:
    limpo = texto.lower().replace(" ", "")
    return limpo == limpo[::-1]

def truncar (texto: str, limite: int) -> str:
    if limite < 0:
        raise ValueError("Limite deve ser >= 0")
    return texto[:limite] + ("..." if len(texto) > limite else "")


