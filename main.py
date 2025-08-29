import os
from packages.gerasaida import *
import ConversaoBase

saida = GeraSaida(os.getcwd())

for i in range(0,10):
    saida.gravaLinha(linha)

saida.fechaArq()
