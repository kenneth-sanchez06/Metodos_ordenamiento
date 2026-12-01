# -*- coding: utf-8 -*-
import pandas as pd
import matplotlib.pyplot as plt

if __name__=="__main__":
    datos=pd.read_csv("mezcla.csv", sep=";")
    datosDos=pd.read_csv("quicksort.csv", sep=";")
    x=datos.N
    y=datos.Tiempo
    yy=datosDos.Tiempo
    plt.plot(x,y,x,yy)
    plt.xlabel("N")
    plt.ylabel("Tiempo")
    plt.title("mezcla vs quicksort")
    plt.legend(['Mezcla', 'Quicksort'], prop={'size': 10}, loc='upper right')
    plt.grid()
    plt.show()
    