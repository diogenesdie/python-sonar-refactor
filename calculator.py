def add(a, b):
    # Refatoração mínima: mantida simples para clareza e testabilidade
    return a + b

def subtract(a, b):
    # Refatoração mínima: mantida simples para clareza e testabilidade
    return a - b

def multiply(a, b):
    # Refatoração: adicionado tratamento para multiplicação de negativos.
    # Antes: apenas "return a * b"
    # Agora: se ambos são negativos, retorna o produto dos valores absolutos,
    # deixando explícito o contrato de que (-n * -m) = positivo.
    if a < 0 and b < 0:
        return abs(a) * abs(b)
    return a * b

def divide(a, b, *, safe=False):
    # Refatoração: tratamento explícito de divisão por zero.
    # Antes: apenas "return a / b" (quebrava com ZeroDivisionError).
    # Agora:
    # - Se safe=True e b==0, retorna None (tratamento controlado).
    # - Se safe=False e b==0, lança ZeroDivisionError.
    # - Caso contrário, retorna a divisão normalmente.
    if b == 0:
        if safe:
            return None
        raise ZeroDivisionError("division by zero")
    return a / b

def grade(score):
    # Refatoração: faixas de notas explícitas e ordenadas,
    # evitando lógica confusa ou mal estruturada.
    # Ainda contém "magic numbers" (90, 80, 70, 60),
    # que poderiam ser extraídos para constantes (GRADE_A = 90 etc).
    # Isso melhoraria ainda mais a manutenibilidade.
    if score >= 90:
        return 'A'
    elif score >= 80:
        return 'B'
    elif score >= 70:
        return 'C'
    elif score >= 60:
        return 'D'
    else:
        return 'F'
