usuario_candidato = input("Olá candidato, digite seu nome. ")
usuario_candidato_idade = int(input("Digite sua idade: "))


if usuario_candidato_idade >= 18:
    print(f"Parabéns {usuario_candidato}! Prossiga a tirar sua carteira")
    
elif usuario_candidato_idade == 17:
    print(f"{usuario_candidato}, se dedique as aulas teóricas até chegar a maioridade.")
    
else:
    print(f"É uma pena,{usuario_candidato} mas você precisa ter 18 anos ou mais para tirar sua carteira.")