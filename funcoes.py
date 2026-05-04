def iniciar_jogo_auto():
    palavra = random.choice(palavras)
    return iniciar_base(palavra)

def iniciar_base(palavra):
    lista = list(palavra)
    descobertas = ["_" for _ in palavra]
    usadas = []
    tentativas = 6
    return palavra, lista, descobertas, usadas, tentativas

def processar_letra(letra, lista, descobertas, usadas, tentativas):
    if letra in usadas:
        return descobertas, usadas, tentativas

    usadas.append(letra)

    if letra in lista:
        for i in range(len(lista)):
            if lista[i] == letra:
                descobertas[i] = letra
    else:
        tentativas -= 1

    return descobertas, usadas, tentativas

def verificar_fim(descobertas, tentativas):
    if "_" not in descobertas:
        return "ganhou"
    elif tentativas <= 0:
        return "perdeu"
    else:
        return "jogando"
