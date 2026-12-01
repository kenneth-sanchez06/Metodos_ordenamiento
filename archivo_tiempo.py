# -*- coding: utf-8 -*-
import metodos_ordenamiento as mt
import random as rn 
import copy 
from time import time

def crear_lista (longitud):
    lista=[]
    for i in range(0,longitud):
        lista.append(rn.randint(0,200))
    return lista

if __name__=="__main__":
    archivo_burbuja=open("burbuja.csv","w")
    archivo_insercion=open("insercion.csv","w")
    archivo_seleccion=open("seleccion.csv","w")
    archivo_mezcla=open("mezcla.csv","w")
    archivo_quicksort=open("quicksort.csv","w")
    
    archivo_burbuja.write("N;Tiempo\n")
    archivo_insercion.write("N;Tiempo\n")
    archivo_seleccion.write("N;Tiempo\n")
    archivo_mezcla.write("N;Tiempo\n")
    archivo_quicksort.write("N;Tiempo\n")
    
    lista=crear_lista(1000)
    x=100
    
    for i in range(100,1100,100):
        lista_burbuja =copy.deepcopy(lista[:x])
        lista_insercion =copy.deepcopy(lista[:x])
        lista_seleccion =copy.deepcopy(lista[:x])
        lista_mezcla =copy.deepcopy(lista[:x])
        lista_quicksort =copy.deepcopy(lista[:x])
        
        inicio_tiempo=time()
        mt.metodo_burbuja(lista_burbuja)
        t_burbuja=time()-inicio_tiempo
        
        inicio_tiempo=time()
        mt.metodo_insercion(lista_insercion)
        t_insercion=time()-inicio_tiempo
        
        inicio_tiempo=time()
        mt.metodo_seleccion(lista_seleccion)
        t_seleccion=time()-inicio_tiempo
        
        inicio_tiempo=time()
        mt.metodo_mezcla(lista_burbuja)
        t_mezcla=time()-inicio_tiempo
        
        inicio_tiempo=time()
        mt.metodo_quicksort(lista_quicksort,0,len(lista_quicksort)-1)
        t_quicksort=time()-inicio_tiempo
        
        archivo_burbuja.write(str(x)+";"+format(t_burbuja,'.5f')+"\n")
        archivo_insercion.write(str(x)+";"+format(t_insercion,'.5f')+"\n")
        archivo_seleccion.write(str(x)+";"+format(t_seleccion,'.5f')+"\n")
        archivo_mezcla.write(str(x)+";"+format(t_mezcla,'.5f')+"\n")
        archivo_quicksort.write(str(x)+";"+format(t_quicksort,'.5f')+"\n")
        
        print("burbuja"+str(x)+" "+format(t_burbuja,'.5f'))
        print("insercion" +str(x)+" "+format(t_insercion,'.5f'))
        print("seleccion" +str(x)+" "+format(t_seleccion,'.5f'))
        print("mezcla" +str(x)+" "+format(t_mezcla,'.5f'))
        print("quicksort" +str(x)+" "+format(t_quicksort,'.5f'))
        
        x=x+100
    archivo_burbuja.close()
    archivo_insercion.close()
    archivo_seleccion.close()
    archivo_mezcla.close()
    archivo_quicksort.close()
    