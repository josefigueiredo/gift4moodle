#!/usr/bin/python
#-*- coding: utf-8 -*-

# O objetivo é gerar um arquivo texto contendo uma lista de números binários gerados aleatorioamente
# o arquivo resutlado deve estar no formato GIFT para ser imprtado pelo moodle

from random import randint
from math import modf
from decimal import Decimal, ROUND_DOWN

tamanho = 50
#bin 2 dec
arqB2D = open('baseConversion/bin2dec.gift','w')
for i in range(tamanho):
    # gera numeros aleatorios entre 0 e 255
    decimal = randint(0,255)

    #converte para binario no formato de 8 bits (preenche com zero a esquerda)
    binario = format(decimal, "08b")

    linhas = []
    #     Qual é o valor de pi (até 3 casas decimais)? {#3.1415:0.0005}.
    linhas.append('De binário para decimal: '+binario+'?')
    linhas.append(' {#'+str(decimal)+'}\n\n')

    # grava no arquivo no formato GIFT
    arqB2D.writelines(linhas)

arqB2D.close()

#dec 2 bin
arqD2B = open('baseConversion/dec2bin.gift','w')
for i in range(tamanho):
    # gera numeros aleatorios entre 0 e 255
    decimal = randint(0,255)

    #converte para binario no formato de 8 bits (preenche com zero a esquerda)
    binario = format(decimal, "08b")

    linhas = []
    #     Qual é o valor de pi (até 3 casas decimais)? {#3.1415:0.0005}.
    linhas.append('De decimal para binário: '+str(decimal)+'?')
    linhas.append(' {#'+binario+'}\n\n')

    # grava no arquivo no formato GIFT
    arqD2B.writelines(linhas)
arqD2B.close()

#bin 2 hex
arqB2H = open('baseConversion/bin2hex.gift','w')
for i in range(tamanho):
    # gera numeros aleatorios entre 0 e 255
    decimal = randint(0,255)

    #converte para binario no formato de 8 bits (preenche com zero a esquerda)
    binario = format(decimal, "08b")
    hexadecimal = format(decimal, "02x")

    linhas = []
    #     Qual é o valor de pi (até 3 casas decimais)? {#3.1415:0.0005}.
    linhas.append('De binário para hexadecimal: '+binario+'?')
    linhas.append(' {='+hexadecimal+'}\n\n')

    # grava no arquivo no formato GIFT
    arqB2H.writelines(linhas)
arqB2H.close()

#hex 2 bin
arqH2B = open('baseConversion/hex2bin.gift','w')
for i in range(tamanho):
    # gera numeros aleatorios entre 0 e 255
    decimal = randint(0,255)

    #converte para binario no formato de 8 bits (preenche com zero a esquerda)
    binario = format(decimal, "08b")
    hexadecimal = format(decimal, "02x")

    linhas = []
    #     Qual é o valor de pi (até 3 casas decimais)? {#3.1415:0.0005}.
    linhas.append('De hexadecimal para binário: '+hexadecimal+'?')
    linhas.append(' {#'+binario+'}\n\n')

    # grava no arquivo no formato GIFT
    arqH2B.writelines(linhas)
arqH2B.close()

#bin 2 oct
arqB2O = open('baseConversion/bin2oct.gift','w')
for i in range(tamanho):
    # gera numeros aleatorios entre 0 e 255
    decimal = randint(0,255)

    #converte para binario no formato de 8 bits (preenche com zero a esquerda)
    binario = format(decimal, "08b")
    octal = format(decimal, "03o")

    linhas = []
    #     Qual é o valor de pi (até 3 casas decimais)? {#3.1415:0.0005}.
    linhas.append('De binário para octal: '+binario+'?')
    linhas.append(' {#'+octal+'}\n\n')

    # grava no arquivo no formato GIFT
    arqB2O.writelines(linhas)
arqB2O.close()

#oct 2 bin
arqO2B = open('baseConversion/oct2bin.gift','w')
for i in range(tamanho):
    # gera numeros aleatorios entre 0 e 255
    decimal = randint(0,255)

    #converte para binario no formato de 8 bits (preenche com zero a esquerda)
    binario = format(decimal, "08b")
    octal = format(decimal, "03o")

    linhas = []
    #     Qual é o valor de pi (até 3 casas decimais)? {#3.1415:0.0005}.
    linhas.append('De octal para binário: '+octal+'?')
    linhas.append(' {#'+binario+'}\n\n')

    # grava no arquivo no formato GIFT
    arqO2B.writelines(linhas)
arqO2B.close()

#dec 2 hex
arqD2H = open('baseConversion/dec2hex.gift','w')
for i in range(tamanho):
    # gera numeros aleatorios entre 0 e 255
    decimal = randint(0,255)

    #converte para binario no formato de 8 bits (preenche com zero a esquerda)
    hexadecimal = format(decimal, "02x")

    linhas = []
    #     Qual é o valor de pi (até 3 casas decimais)? {#3.1415:0.0005}.
    linhas.append('De decimal para hexadecimal: '+str(decimal)+'?')
    linhas.append(' {='+hexadecimal+'}\n\n')

    # grava no arquivo no formato GIFT
    arqD2H.writelines(linhas)
arqD2H.close()

#dec 2 oct
arqD2O = open('baseConversion/dec2oct.gift','w')
for i in range(tamanho):
    # gera numeros aleatorios entre 0 e 255
    decimal = randint(0,255)

    #converte para binario no formato de 8 bits (preenche com zero a esquerda)
    octal = format(decimal, "02o")

    linhas = []
    #     Qual é o valor de pi (até 3 casas decimais)? {#3.1415:0.0005}.
    linhas.append('De decimal para octal: '+str(decimal)+'?')
    linhas.append(' {='+octal+'}\n\n')

    # grava no arquivo no formato GIFT
    arqD2O.writelines(linhas)
arqD2O.close()

#hex 2 dec
arqH2D = open('baseConversion/hex2dec.gift','w')
for i in range(tamanho):
    # gera numeros aleatorios entre 0 e 255
    decimal = randint(0,255)

    #converte para binario no formato de 8 bits (preenche com zero a esquerda)
    hexadecimal = format(decimal, "02x")

    linhas = []
    #     Qual é o valor de pi (até 3 casas decimais)? {#3.1415:0.0005}.
    linhas.append('De hexadecimal para decimal: '+hexadecimal+'?')
    linhas.append(' {#'+str(decimal)+'}\n\n')

    # grava no arquivo no formato GIFT
    arqH2D.writelines(linhas)
arqH2D.close()

#oct 2 dec
arqO2D = open('baseConversion/oct2dec.gift','w')
for i in range(tamanho):
    # gera numeros aleatorios entre 0 e 255
    decimal = randint(0,255)

    #converte para binario no formato de 8 bits (preenche com zero a esquerda)
    octal = format(decimal, "02o")

    linhas = []
    #     Qual é o valor de pi (até 3 casas decimais)? {#3.1415:0.0005}.
    linhas.append('De octal para decimal: '+octal+'?')
    linhas.append(' {#'+str(decimal)+'}\n\n')

    # grava no arquivo no formato GIFT
    arqO2D.writelines(linhas)
arqO2D.close()


#dec 2 bin fracionário
arqD2B_F = open('baseConversion/dec2bin-frac.gift','w')
for i in range(tamanho):
    # gera numeros aleatorios 
    a = randint(0,512)
    b = randint(0,255)
    # se gerar números iguais refaz o laço
    if(a==b or b==0):
        i-=1
        continue
    
    # pega a divisao de a por b com 3 casas decimais.
    numero = Decimal(str(a/b)).quantize(Decimal('0.001'), rounding=ROUND_DOWN)

    # separa o número em parte inteira e parte decimal
    parteDecimal, parteInteira = modf(numero)   
    
    #transforma a parte inteira em binário e "corta" os 0s à esquerda.
    partInteiraString = format(int(parteInteira), "08b")
    parteInteiraBin = partInteiraString[partInteiraString.find("1"):]
    
    # transforma a parte fracionária em binário
    decimal = parteDecimal
    arrBin = []
    for d in range(5):
        # multiplica a parte fracionária por 2 e pega a parte inteira, guardando em um array
        decimal,inteiro = modf(decimal*2)
        arrBin.append(int(inteiro))
    
    #pega o array a parte fracionária já em binário e transforma pra string
    parteFracionBin = "".join(map(str,arrBin))
    
    #concatena a string do inteiro com a string fracionária
    resposta = parteInteiraBin + ","+parteFracionBin
    
    #monta a linha para gravar no arquivo
    linhas = []
    #     Qual é o valor de pi (até 3 casas decimais)? {#3.1415:0.0005}.
    linhas.append(f'De decimal para binário: (com 5 casas binárias depois da vírgula) {numero}?')
    linhas.append(' {#'+str(resposta)+'}\n\n')

    # grava no arquivo no formato GIFT
    arqD2B_F.writelines(linhas)    

arqD2B_F.close()

#dec 2 bin fracionário
arqB2D_F = open('baseConversion/bin2dec-frac.gift','w')
for i in range(tamanho):
    # gera numeros aleatorios 
    a = randint(0,512)
    b = randint(0,255)
    # se gerar números iguais refaz o laço
    if(a==b or b==0):
        i-=1
        continue
    
    # pega a divisao de a por b com 3 casas decimais.
    numero = Decimal(str(a/b)).quantize(Decimal('0.01'), rounding=ROUND_DOWN)

    # separa o número em parte inteira e parte decimal
    parteDecimal, parteInteira = modf(numero)   
    
    #transforma a parte inteira em binário e "corta" os 0s à esquerda.
    partInteiraString = format(int(parteInteira), "08b")
    parteInteiraBin = partInteiraString[partInteiraString.find("1"):]
    
    # transforma a parte fracionária em binário
    decimal = parteDecimal
    arrBin = []
    for d in range(5):
        # multiplica a parte fracionária por 2 e pega a parte inteira, guardando em um array
        decimal,inteiro = modf(decimal*2)
        arrBin.append(int(inteiro))
    
    #pega o array a parte fracionária já em binário e transforma pra string
    parteFracionBin = "".join(map(str,arrBin))
    
    #concatena a string do inteiro com a string fracionária
    emBin = parteInteiraBin + ","+parteFracionBin
    
    #Remonta o número decimal a partir do binário 
    emDec = parteInteira
    exp = -1
    for d in arrBin:
        emDec += int(d) * 2**(exp)
        exp-=1
    
    #monta a linha para gravar no arquivo
    linhas = []
    #     Qual é o valor de pi (até 3 casas decimais)? {#3.1415:0.0005}.
    linhas.append(f'De binário para decimal: {emBin}?')
    linhas.append(' {#'+str(emDec)+'}\n\n')

    # grava no arquivo no formato GIFT
    arqB2D_F.writelines(linhas)    

arqB2D_F.close()