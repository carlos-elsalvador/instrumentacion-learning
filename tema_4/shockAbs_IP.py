import numpy as np
import matplotlib.pyplot as plt
from scipy import signal
#Problemas Intermedios. Pata todo el problema se tiene:
m, wn   = 1, 1
Npts      = 512
w         = np.logspace(-2, 2, Npts, endpoint=True)
#Parte (f) Parámetros del modelo H1
v        = np.array([2, np.sqrt(2)/2, 1/2, 1/3])

# for b in v:
#     zeta = b/(2*m*wn)
#     #Se define la TF y la RF de H1
#     num = np.array([wn*wn])
#     den = np.array([1, 2*zeta*wn, wn*wn])
#     H  = signal.TransferFunction(num, den)
#     w, mag, phase = signal.bode(H, w)
#     plt.semilogx(w, mag,  label='\u03BE='+str(round(zeta,2)))
# plt.title('Sistema Masa-Resorte-Amortiguador (Wn= '+str(wn)+')')
# plt.xlabel('Frecuencia')
# plt.ylabel('Amplitud')
# plt.legend()
# plt.grid()    
# plt.show()

t = np.linspace (0 , 20 , Npts)
for b in v:
    zeta = b/(2*m*wn)
    #Se define la TF y la RF de H1
    num = np.array([wn*wn])
    den = np.array([1, 2*zeta*wn, wn*wn])
    H  = signal.TransferFunction(num, den)
    t, y = signal.step(H,T=t)
    plt.plot(t, y,  label='\u03BE='+str(round(zeta,2)))
plt.title('Sistema Masa-Resorte-Amortiguador (Wn= '+str(wn)+')')
plt.xlabel('Frecuencia')
plt.ylabel('Amplitud')
plt.legend()
plt.grid()    
plt.show()


#Youtube Tutorial https://www.youtube.com/watch?v=9XgvL05KPE4
#Diapos https://www.halvorsen.blog/documents/programming/python/resources/powerpoints/Frequency%20Response%20with%20Python.pdf
