import string
import random
    
def sim_ou_nao(pergunta):
    while True:
        resposta = input(pergunta).strip().lower()
        if resposta in ['s', 'sim']:
            return True
        elif resposta in ['n', 'nao', 'não']:
            return False
        else:
            print('Resposta Inválida.')

def gerar_senha(tamanho, usar_maiusculas, usar_minusculas, usar_numeros, usar_especiais):
    caracteres = ''
    if usar_maiusculas:
        caracteres += string.ascii_uppercase
    if usar_minusculas:
        caracteres += string.ascii_lowercase
    if usar_numeros:
        caracteres += string.digits
    if usar_especiais:
        caracteres += string.punctuation
    if not caracteres:
        return 'Você selecionar pelo menos um tipo de caracteres'
    
    senha = ''.join(random.choice(caracteres) for _ in range(tamanho))
    return senha
