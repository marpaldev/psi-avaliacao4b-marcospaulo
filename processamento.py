def validar_grupo(texto):
    """Recebe texto. Devolve (tamanho, None) ou (None, mensagem)."""
    # 1. Substitua o pass pela sua validação.
    falha = None
    try:
        try:
            tamanho = int(texto.strip())
        except Exception:
            tamanho = None

        if tamanho == None:
            raise ValueError("O tamanho tem que ser um inteiro")
        if tamanho < 1 and tamanho > 8:
            raise ValueError("O tamanho do grupo tem que ser entre 1 e 8 pessoas.")

        if texto == "":
            raise ValueError("O campo não pode ser vazio")
    except ValueError as e:
        falha = e
    return tamanho, falha



def filtrar_oficinas(oficinas, tamanho):
    """Recebe uma lista e um inteiro válido. Devolve uma lista de oficinas."""
    # 2. Substitua o pass pela sua consulta.
    if not isinstance(tamanho, int) and (tamanho < 1 and tamanho > 8):
        return None

    lista = []
    for oficina in oficinas:
        if oficina["aberta"] and oficina["vagas"] == tamanho:
            lista.append(oficina)
    return lista


# 4. Explique uma decisão. Complete os comentários abaixo.
# Trecho que decide a inclusão:
#   A condição que está entre as linhas 31 e 33 em que filtra as oficinas que estão abertas.
#
# Robótica e Cinema para um grupo de 4 pessoas:
#   O Cinema não entra por conta de que ela não está aberta em que oficina["aberta"] == False
#
# Se precisasse sobrar uma vaga após acomodar o grupo (regra e resultado):
#
#
