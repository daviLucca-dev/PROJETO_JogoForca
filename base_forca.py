import aux_funcoes as f

def aumento(texto):
    return texto.upper()

def soma (a,b):
    a = a + 1
    return str(a + b)

def faz_traco(texto):
    nome_traco = []
    for carac in texto:
        if(carac != " "):
            nome_traco.append("_")
        else:
            nome_traco.append(" ")
    return nome_traco


def faz_traco_bonito(texto):
    nome_traco = ''
    for carac in texto:
        if(carac != " "):
            nome_traco += "_ "
        else:
            nome_traco += "    "
    return nome_traco

def localiza_letra(lista, letra):
    contador = 1
    localizei = 0
    for i in lista: 
        if(i == letra):
            localizei = localizei + 1
        contador += 1
    return localizei

def vira_lista(texto):
    lista = []
    for letra in texto:
        lista.append(letra)
    return lista

def troca_traco(lista_tracejada, lista, letra):
    contador = 0
    for i in lista:
        if ( i == letra):
            lista_tracejada[contador] = letra
        contador += 1
    return lista_tracejada

def arrumado_bonito(lista):
    texto = ''
    for i in lista:
        texto += str(i) + ' '
    return texto

final = 10
palavra = input ("\nDigite uma palavra: ")
palavra_arrumada = f.aumento(palavra)
tracejada_texto = f.faz_traco_bonito(palavra_arrumada)
tracejada_letra = f.faz_traco_bonito(palavra_arrumada)
tracejada_lista = f.faz_traco(palavra_arrumada)
lista = f.vira_lista(palavra_arrumada)

print(tracejada_texto)

while (final !=0):
    letra = input("\nDigite uma letra: ")
    letra = f.aumento(letra)
    posicao = f.localiza_letra(lista, letra)
    if (posicao > 0):
        print("\nAcertou\n")
        tracejada_letra = f.troca_traco(tracejada_lista, lista, letra)
        print(f.arrumado_bonito(tracejada_letra))
    else:
        print("\nErrou")

