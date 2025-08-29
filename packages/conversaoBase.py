#!/usr/bin/python
#-*- coding: utf-8 -*-

from random import randint
import gravaarquivos

class ConversaoBase:
    def __init__(self,quant,debug):
        self.quant = quant
        self.saida = GravaArquivos(os.getcwd())
        self.debug = debug
        
    def bin2dec(self):
        for i in rage(0,self.quantidade):
            decimal = randint(0,255)
            binario = format(,"08b")
            pergunta = f"De binário para decimal: {binario}?" 
            resposta = decimal
            self.saida.gravaLinha(pergunta,resposta)
            if self.debug:
                print(pergunta,resposta)
    
    def runAll():
        self.bin2dec()
        
