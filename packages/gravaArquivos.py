import datetime as dt

class GravaArquivos:
    def __init__(self,local):
        self.saidaUnica = True
        data = dt.datetime.now().strftime("%d-%m-%y_%h-%m-%s")
        if(self.saidaUnica):
            self.local = local
            nome = self.local+"/saidas_geradas/"+data+".gift"
            self.fd = open(nome,'x')

    def novaSecao(self):
        pass

    def gravaLinha(self,pergunta,resposta):
        linha = []
        linha.append(pergunta)
        linha.append('{#'+resposta+'}\n\n')
        self.fd.writelines(linha)

    def fechaArq(self):
        self.fd.close()
