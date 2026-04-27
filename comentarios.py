def validar_cpf(cpf):
    # 1. LIMPEZA DE DADOS
    # O strip() remove espaços e o filter mantém apenas o que for número
    cpf = ''.join(filter(str.isdigit, cpf))

    # 2. VALIDAÇÃO ESTRUTURAL BÁSICA
    # Um CPF deve ter 11 dígitos. Além disso, sequências como "111.111.111-11" 
    # passam no cálculo matemático, mas são inválidas no sistema da Receita.
    if len(cpf) != 11 or cpf == cpf[0] * 11:
        return False

    # 3. CÁLCULO DO PRIMEIRO DÍGITO VERIFICADOR
    soma = 0
    # Multiplicamos os 9 primeiros dígitos por pesos decrescentes de 10 a 2
    for i in range(9):
        soma += int(cpf[i]) * (10 - i)
    
    # Regra oficial: Resto da divisão por 11
    resto = soma % 11
    # Se o resto for menor que 2, o dígito é 0. Caso contrário, 11 menos o resto.
    digito1 = 0 if resto < 2 else 11 - resto

    # 4. CÁLCULO DO SEGUNDO DÍGITO VERIFICADOR
    soma = 0
    # Agora incluímos o primeiro dígito calculado no passo anterior.
    # Os pesos agora vão de 11 a 2.
    for i in range(10):
        soma += int(cpf[i]) * (11 - i)
    
    resto = soma % 11
    digito2 = 0 if resto < 2 else 11 - resto

    # 5. CONFERÊNCIA FINAL
    # Verificamos se os dois dígitos calculados (digito1 e digito2) 
    # são iguais aos dois últimos dígitos do CPF informado.
    return cpf[-2:] == f"{digito1}{digito2}"

# --- EXECUÇÃO DO PROGRAMA ---
print("--- Validador de CPF ---")
entrada = input("Digite o CPF para validar: ")

if validar_cpf(entrada):
    print(f"O CPF {entrada} é VÁLIDO.")
else:
    print(f"O CPF {entrada} é INVÁLIDO.")