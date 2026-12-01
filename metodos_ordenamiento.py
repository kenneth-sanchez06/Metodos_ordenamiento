# -*- coding: utf-8 -*-
def metodo_burbuja(lista):
    for i in range(1,len(lista)):
        for j in range(0,len(lista)-i):
            if(lista[j]>lista[j+1]):
                aux=lista[j]
                lista[j]=lista[j+1]
                lista[j+1]=aux

def metodo_insercion(lista):
    for i in range(1, len(lista)):
        clave = lista[i]
        j = i - 1
        while j >= 0 and lista[j] > clave:
            lista[j + 1] = lista[j]
            j -= 1      
        lista[j + 1] = clave 
    return lista

def metodo_seleccion(lista):
    n = len(lista)
    for i in range(n - 1):
        indice_minimo = i
        for j in range(i + 1, n):
            if lista[j] < lista[indice_minimo]:
                indice_minimo = j
        if indice_minimo != i:
            lista[i], lista[indice_minimo] = lista[indice_minimo], lista[i]
    return lista

def metodo_mezcla(lista):
    if len(lista) <= 1:
        return lista

    medio = len(lista) // 2
    izquierda = lista[:medio]
    derecha = lista[medio:]

    izquierda_ordenada = metodo_mezcla(izquierda)
    derecha_ordenada = metodo_mezcla(derecha)

    return mezclar(izquierda_ordenada, derecha_ordenada)
def mezclar(izquierda, derecha):
    resultado = []
    i = j = 0

    while i < len(izquierda) and j < len(derecha):
        if izquierda[i] <= derecha[j]:
            resultado.append(izquierda[i])
            i += 1
        else:
            resultado.append(derecha[j])
            j += 1

    resultado.extend(izquierda[i:])
    resultado.extend(derecha[j:])

    return resultado

def metodo_quicksort(lista, menor, mayor):
    if menor < mayor:
        pi = particion(lista, menor, mayor)

        metodo_quicksort(lista, menor, pi - 1)
        metodo_quicksort(lista, pi + 1, mayor)
def particion(lista, menor, mayor):
    pivote = lista[mayor]
    i = menor - 1  
    for j in range(menor, mayor):
        if lista[j] <= pivote:
            i += 1
            lista[i], lista[j] = lista[j], lista[i]
    lista[i + 1], lista[mayor] = lista[mayor], lista[i + 1]
    return i + 1
