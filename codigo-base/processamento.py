def validar_grupo(texto):
    """Recebe texto. Devolve (tamanho, None) ou (None, mensagem)."""

    texto = texto.strip()

    if texto == "":
        return None, "Pode deixar vazio não"

    try:
        tamanho = int(texto)
    except ValueError:
        return None, "Só número inteiro pow"

    if tamanho < 1 or tamanho > 8:
        return None, "Infelizmente só pode grupo de 1 até 8"

    return tamanho, None

def filtrar_oficinas(oficinas, tamanho):
    """Recebe uma lista e um inteiro válido. Devolve uma lista de oficinas."""

    resultado = []

    for oficina in oficinas:
        if oficina["aberta"] == True and oficina ["vagas"] >= tamanho:
            resultado.append(oficina)

            return resultado

# 4. 
#A condicão olha se a oficina está aberta e se possui vagas maiores ou iguais ao tamanho do grupo.
#No caso robótica entra pq está aberta e possui exatamente 4 vagas, já cinema não está aberta mesmo possuindo 8 vagas.
#Se precisar sobrar é só alterar a condição vagas >= para vagas > tamanho. Para um grupo de 4, apareceria apenas oficinas abertas com pelo menos 5 vagas, ou seja, só fotografia.