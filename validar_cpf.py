def validar_cpf(cpf):
    # Remove caracteres não numéricos
    cpf = ''.join(filter(str.isdigit, cpf))

    # Verifica se tem 11 dígitos ou se são todos iguais (CPFs inválidos conhecidos)
    if len(cpf) != 11 or cpf == cpf[0] * 11:
        return False

    # Cálculo do primeiro dígito verificador
    soma = 0
    for i in range(9):
        soma += int(cpf[i]) * (10 - i)
    resto = soma % 11
    digito1 = 0 if resto < 2 else 11 - resto

    # Cálculo do segundo dígito verificador
    soma = 0
    for i in range(10):
        soma += int(cpf[i]) * (11 - i)
    resto = soma % 11
    digito2 = 0 if resto < 2 else 11 - resto

    # Verifica se os dígitos calculados batem com os informados
    return cpf[-2:] == f"{digito1}{digito2}"

# Interface simples
cpf_input = input("Digite o CPF (apenas números): ")
if validar_cpf(cpf_input):
    print("✅ CPF Válido!")
else:
    print("❌ CPF Inválido!")
    