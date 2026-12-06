
print("Triagem de Alerta")

pais_habitual = input("O login veio de um país habitual?: ").lower().strip()
mfa = input("A MFA está ativa?: ").lower().strip()
horario_atipico = input("Tentativa de login em horário atipíco?: ").lower().strip()
ip_desconhecido = input("O IP veio de um país desconhecido?: ").lower().strip()
tentativas = int(input("Quantas tentativas de login?: "))

if tentativas >= 5 or pais_habitual != "sim" and mfa == "nao":
    risco = "ALTO RISCO: Bloquear login e avise a equipe "

elif (pais_habitual != "sim" or horario_atipico == "sim") and not tentativas >= 5:
    risco = "MÉDIO RISCO: Exigir MFA e Restringir Ações sensíveis."

else: 
    risco = "BAIXO RISCO: Libere o login e fique em observação."

resumo = (
    f"\n--- RESUMO DA TRIAGEM ---\n"
    f"País habitual: {pais_habitual} | IP desconhecido: {ip_desconhecido}\n"
    f"Horário atípico: {horario_atipico} | MFA ativa: {mfa} | Tentativas: {tentativas}\n"
    f"Diagnóstico: {risco}"
)   
print(resumo)