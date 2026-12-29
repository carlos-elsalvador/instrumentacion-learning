import numpy as np
import matplotlib.pyplot as plt
from scipy import signal
#Problemas Básicos. Pata todo el problema se tiene:
m, zeta   = 1, 1/np.sqrt(2)
Npts      = 512
w         = np.logspace(-2, 2, Npts, endpoint=True)
#Parte (b) Parámetros del modelo H1
k          = 1
wn1        = np.sqrt(k/m)
#Se define la TF de H1
num = np.array([wn1*wn1])
den = np.array([1, 2*zeta*wn1, wn1*wn1])
H1  = signal.TransferFunction(num, den)
#Respuesta en frecuencia
w1, mag1, phase1 = signal.bode(H1, w)

#PLOT
# fig, axs = plt.subplots(2)
# fig.suptitle('Función de Transferencia')
# axs[0].semilogx(w, mag1, color='red'),     axs[0].grid(), axs[0].set_ylabel('|H|')
# axs[1].semilogx(w, phase1, color='green'), axs[1].grid(), axs[1].set_ylabel('<|H|')
# plt.show()
# exit()
#Parte (c)
#Parametros del modelo H2
k      = 0.09
wn2       = np.sqrt(k/m)
#Se define la TF
num = np.array([wn2*wn2])
den = np.array([1, 2*zeta*wn2, wn2*wn2])
H2  = signal.TransferFunction(num, den)
#Respuesta en frecuencia
w2, mag2, phase2 = signal.bode(H2,w)

#Parametros del modelo H3
k       = 4
wn3        = np.sqrt(k/m)
#Se define la TF
num = np.array([wn3*wn3])
den = np.array([1, 2*zeta*wn3, wn3*wn3])
H3  = signal.TransferFunction(num, den)
#Respuesta en frecuencia
w3, mag3, phase3 = signal.bode(H3,w)
#Parte (d)
#PLOT
plt.semilogx(w, mag1, color='red',  label='Wn:'+str(wn1))
plt.semilogx(w, mag2, color='green',label='Wn:'+str(wn2))
plt.semilogx(w, mag3, color='blue', label='Wn:'+str(wn3))
plt.title('Sistema Masa-Resorte-Amortiguador (\u03BE= '+str(round(zeta,2))+')')
plt.xlabel('Frecuencia')
plt.ylabel('Amplitud')
plt.legend()
plt.grid()
plt.show()


#Youtube Tutorial https://www.youtube.com/watch?v=9XgvL05KPE4
#Diapos https://www.halvorsen.blog/documents/programming/python/resources/powerpoints/Frequency%20Response%20with%20Python.pdf
