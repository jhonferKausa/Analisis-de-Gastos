def validar_texto(texto, campo):
    if not texto or texto.strip() == "":
        print(f"El campo '{campo}' no pude estar vacio.")
        return False
    return True

def validar_numero(valor):
    try:
        int(valor)
        return True
    except ValueError:
        return False
    
def validar_precio(valor):
    try:
        float(valor)
        if float(valor) < 0:
            return False
        return True
    except ValueError:
        return False
    
def validar_mes(mes):
    try:
        int(mes)
        if int(mes) <= 0 or int(mes) >= 13:
            return False
        return True
    except ValueError:
        return False