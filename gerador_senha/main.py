from uteis import sim_ou_nao, gerar_senha

def main():
    print('\n\n', '='*10, 'GERADOR DE SENHAS', '='*10)

    try:
        tamanho = int(input('Insira o tamanho da senha: '))
    except:
        print('Tamanho inválido. O Tamanho mínimo é 8 caracteres. Tente novamente')
        return 
    
    usar_maiusculas = sim_ou_nao('Você quer usar letras maíusculas? ')
    usar_minusculas = sim_ou_nao('Você quer usar letras minúsculas? ')
    usar_numeros = sim_ou_nao('Você quer usar números? ')
    usar_especiais = sim_ou_nao('Você quer usar caracteres especiais? ')
    senha = gerar_senha(tamanho, usar_maiusculas, usar_minusculas, usar_numeros, usar_especiais)
    print(f'Senha gerada: {senha}')

if  __name__ == '__main__':
    main()