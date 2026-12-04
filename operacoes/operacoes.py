class Operacoes:
    def __init__(self):
        self.numeros = []

    def somar(self):
        resultado = sum(self.numeros)
        return resultado

    def subtrair(self):
        resultado = self.numeros[0]
        for num in self.numeros[1:]:
            resultado -= num
        return resultado

    def multiplicar(self):
        resultado = 1
        for num in self.numeros:
            resultado *= num
        return resultado

    def dividir(self):
        resultado = self.numeros[0]
        for num in self.numeros[1:]:
            if num == 0:
                raise ValueError("Escolha outro numero, não é possível dividir por zero")
            resultado /= num
        return resultado

    def calcular(self, operacao):
        if operacao == "soma":
            return self.somar()
        elif operacao == "subtracao":
            return self.subtrair()
        elif operacao == "multiplicacao":
            return self.multiplicar()
        elif operacao == "divisao":
            return self.dividir()
        else:
            raise ValueError("Operação inválida")