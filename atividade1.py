nome = input("Digite seu nome: ")
cpf = input("Digite seu CPF: ") 
idade = int(input("Digite sua idade: ")) 
plano = input("Digite seu plano (BRONZE, PRATA ou OURO): ").upper()

print(f"\nOlá, {nome}! Baseado no seu plano ({plano}) e idade ({idade} anos), aqui estão os filmes disponíveis:\n")

filmes_bronze = [
    "Forrest Gump", "Toy Story", "O Rei Leão", 
    "Jurassic Park", "Titanic", "Harry Potter e a Pedra Filosofal", 
    "De Volta para o Futuro"
] 

filmes_prata = ["Matrix", "Gladiador", "Os Vingadores"]
filmes_ouro = ["Interestelar", "Clube da Luta", "A Origem"]
filmes_terror = ["O Exorcista", "It - A Coisa"] 

if plano == "BRONZE":
    for filme in filmes_bronze:
        print(filme)

elif plano == "PRATA": 
    todos_filmes = filmes_bronze + filmes_prata

    if idade >= 18: 
        todos_filmes += filmes_terror
        
    for filme in todos_filmes:
        print(filme)

elif plano == "OURO": 
    todos_filmes = filmes_bronze + filmes_prata + filmes_ouro
    if idade >= 18:  
        todos_filmes += filmes_terror
        
    for filme in todos_filmes:
        print(filme)

else:
    print("Plano inválido. Por favor, digite BRONZE, PRATA ou OURO.")