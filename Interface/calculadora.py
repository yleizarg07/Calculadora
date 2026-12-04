import customtkinter
from operacoes.operacoes import Operacoes

class App():
    def __init__(self):
        self.operacoes = Operacoes()
        self.root = customtkinter.CTk()
        self.root.title("Calculadora")
        self.root.geometry("420x400")

        self.frase = customtkinter.CTkLabel(self.root, text="Digite os números separados por vírgula e clique na operação desejada", font=("Arial", 12))
        self.frase.pack(pady=5)

        self.entry = customtkinter.CTkEntry(self.root, placeholder_text="Digite os números separados por vírgula")
        self.entry.pack(pady=15)

        self.result_label = customtkinter.CTkLabel(self.root, text="")
        self.result_label.pack(pady=10)

        self.soma_button = customtkinter.CTkButton(self.root, text="Somar", command=lambda: self.calcular("soma"))
        self.soma_button.pack(pady=5)

        self.subtracao_button = customtkinter.CTkButton(self.root, text="Subtrair", command=lambda: self.calcular("subtracao"))
        self.subtracao_button.pack(pady=5)

        self.multiplicacao_button = customtkinter.CTkButton(self.root, text="Multiplicar", command=lambda: self.calcular("multiplicacao"))
        self.multiplicacao_button.pack(pady=5)

        self.divisao_button = customtkinter.CTkButton(self.root, text="Dividir", command=lambda: self.calcular("divisao"))
        self.divisao_button.pack(pady=5)

    def calcular(self, operacao):
        numeros_str = self.entry.get().split(",")
        try:
            numeros = [float(num.strip()) for num in numeros_str]
            self.operacoes.numeros = numeros
            resultado = self.operacoes.calcular(operacao)
            self.result_label.configure(text=f"Resultado: {resultado}")
        except ValueError as e:
            self.result_label.configure(text=f"Erro: {str(e)}")

    def mainloop(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = App()
    app.mainloop()