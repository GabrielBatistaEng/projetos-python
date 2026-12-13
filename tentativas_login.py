# Registro inicial de tentativas de login SSH: (usuario, porta_ssh, resultado)
tentativas = [
    ("gabriel", 22, "OK"),
    ("suporte", 22, "FALHA"),
    ("admin", 2222, "FALHA"),
]

# 1. Leitura inicial
print("Total de tentativas:", len(tentativas))

usuario_primeira = tentativas[0][0]
resultado_ultima = tentativas[-1][-1]

print("Usuário da primeira tentativa:", usuario_primeira)
print("Resultado da última tentativa:", resultado_ultima)

# 2. Registro de nova tentativa ao final da lista
tentativas.append(("root", 22, "BLOQUEADO"))
print("Nova tentativa registrada:", tentativas[-1])
print("Nova quantidade de tentativas:", len(tentativas))

# 3. Análise condicional da última tentativa
if tentativas[-1][2] == "BLOQUEADO" and tentativas[-1][1] == 22:
    print(f"ALERTA: tentativa do usuário '{tentativas[-1][0]}' bloqueada na porta SSH {tentativas[-1][1]}.")
elif tentativas[-1][2] == "OK":
    print("Login bem-sucedido!")
else:
    resultado = tentativas[-1][-1]
    print(f"Resultado atual: {resultado}")

# 4. Tuplas são imutáveis: substituímos a tupla inteira no índice 1
tentativas[1] = ("suporte", 22, "OK")
print(f"Item no índice 1 atualizado para: {tentativas[1]}")
print(f"Lista completa: {tentativas}")