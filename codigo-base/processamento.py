def validar_grupo(texto):
    """Recebe texto. Devolve (tamanho, None) ou (None, mensagem)."""
    texto = texto.strip()
    if not texto:
        return (None, 'informe o tamanho')
    try:
        tamanho = int(texto)
    except ValueError:
        return (None, 'o grupo deve ser um número inteiro')

    if tamanho < 1 or tamanho > 8:
        return (None, 'o tamanho deve estar entre 1 e 8')

    return (tamanho, None)


def filtrar_oficinas(oficinas, tamanho):
    disponiveis = []
    for oficina in oficinas:
        if oficina["aberta"] is True and oficina["vagas"] >= tamanho:
            disponiveis.append(oficina)
    return disponiveis
        

    """Recebe uma lista e um inteiro válido. Devolve uma lista de oficinas."""
    # 2. Substitua o pass pela sua consulta.



# 4. Explique uma decisão. Complete os comentários abaixo.
# Trecho que decide a inclusão:
# a oficina precisa estar aberta e com vagas disponiveis para tal inclusão

# Robótica e Cinema para um grupo de 4 pessoas:
# nao ha ter como mais 4 pessoas pois a oficina de cinema esta com vagas lotadas, ja robotica é possivel e esta aberta

# Se precisasse sobrar uma vaga após acomodar o grupo (regra e resultado):
# a regra é tamanho < ou = ao tanto de vagas, se nao for não é possivel adicionar

