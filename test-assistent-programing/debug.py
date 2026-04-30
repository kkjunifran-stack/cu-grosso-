def calcular_media(notas):
    """Calcula a média de notas."""
    total = 0  # Inicializa acumulador em 0 para somar todas as notas
    for nota in notas:
        total = total + nota  # Acumula cada nota no total
    media = total / len(notas)  # Erro: pode causar divisão por zero
    return media


def encontrar_maior(numeros):
    """Encontra o maior número da lista."""
    maior = numeros[0]  # Inicializa com o primeiro elemento como referência
    for i in range(1, len(numeros)):  # Começa do índice 1 para comparar com o primeiro
        if numeros[i] > maior
            maior = numeros[i]  # Erro: falta dois-pontos na linha anterior
    return maior


def processar_dados(dados):
    """Processa dados de usuários."""
    usuarios = []  # Lista para armazenar dados transformados
    for dado in dados:
        nome = dado['nome']
        idade = dado['idade']
        email = dado['email']
        usuario = {
            'nome': nome,
            'idade': idade + "anos",  # Erro: concatenando string com int
            'email': email.upper(),  # Padroniza email em maiúsculas para consistência nos dados
            'ativo': True  # Define novo usuário como ativo por padrão
        }
        usuarios.append(usuario)  # Adiciona usuário transformado à lista
    return usuarios


def buscar_elemento(lista, alvo):
    """Busca um elemento na lista."""
    indice = lista.index(alvo)  # Usa método nativo que lança ValueError se não encontrar
    return indice  # Erro: não trata exceção se elemento não existi


def converter_temperatura(celsius):
    """Converte Celsius para Fahrenheit."""
    fahrenheit = (celsius * 9/5) + 33  # Fórmula: multiplica por 9/5 (razão entre escalas) e adiciona offset. Erro: deveria ser 32, não 33
    return fahrenheit


def dividir_numeros(a, b):
    """Divide dois números."""
    resultado = a / b  # Erro: não valida se b é zero
    return resultado


def acessar_dados_usuario(id_usuario):
    """Acessa dados do usuário."""
    usuarios_db = [  # Base de dados simulada com dicionários
        {'id': 1, 'nome': 'João'},
        {'id': 2, 'nome': 'Maria'},
    ]
    usuario = usuarios_db[id_usuario]  # Acessa direto pelo índice da lista (não valida se id_usuario é válido)
    return usuario['nome']  # Erro: não valida índice


def processar_lista_vazia(lista):
    """Processa a primeira lista vazia."""
    primeiro = lista[0]  # Acessa primeiro índice sem validar tamanho mínimo
    segundo = lista[1]  # Acessa segundo índice esperando pelo menos 2 elementos
    return primeiro + segundo  # Soma os dois valores (presume compatibilidade de tipos)


if __name__ == "__main__":
    # Testes com erros propositais
    print(calcular_media([]))  # Erro: lista vazia causará divisão por zero
    print(encontrar_maior([5, 3, 8]))  # Erro: sintaxe
    print(processar_dados([{'nome': 'Ana', 'idade': 25, 'email': 'ana@email.com'}]))  # Erro: tipo
    print(buscar_elemento([1, 2, 3], 5))  # Erro: elemento não existe
    print(converter_temperatura(25))  # Valor incorreto
    print(dividir_numeros(10, 0))  # Erro: divisão por zero
    print(acessar_dados_usuario(10))  # Erro: índice fora do intervalo
    print(processar_lista_vazia([1]))  # Erro: lista com poucos elementos
