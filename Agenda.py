def adicionar_contatos (lista, nome, telefone, email):
    novo_contato = {'nome': nome, 'telefone': telefone, 'email': email, 'favorito': False}
    lista.append(novo_contato)
    print(f'Contato {nome} adicionado !')
    return

def ver_contato (contatos):
    print('\nLista de contatos')
    for indice, contato in enumerate(contatos, start = 1):
        marcador = '★' if contato['favorito'] else ' '
        nome = contato['nome']
        telefone = contato['telefone']
        email = contato['email']
        print(f'{indice}.{marcador} Nome: {nome} \nTelefone: {telefone} \nEmail: {email}')
    return

def editar_contato(contatos, indice_contato, novo_nome, novo_telefone, novo_email):
    contato_editado = int(indice_contato) - 1
    if contato_editado >= 0 and contato_editado < len(contatos):
        if novo_nome:
             contatos[contato_editado]['nome'] = novo_nome
        if novo_telefone:
            contatos[contato_editado]['telefone'] = novo_telefone
        if novo_email:
            contatos[contato_editado]['email'] = novo_email
        print('Contato editado com sucesso! ')
    else:
        print('Este numero nao existe na lista')
    return


def adicionar_contato_favorito (contatos, indice_contato):
    contato_editado = int(indice_contato) - 1
    if contato_editado >= 0 and contato_editado < len(contatos):
        if contatos[contato_editado]['favorito'] == True :
            contatos[contato_editado]['favorito'] = False
        else:
            contatos[contato_editado]['favorito'] = True   
        print(f'Contato {indice_contato} marcado como favorito! ')
    return

def lista_favorito(contatos):
    print('\nLista de contatos favoritos: ')
    tem_favorito = False 
    for indice, contato in enumerate (contatos, start=1):
        marcador = '★'
        if contato ['favorito']:
            nome = contato['nome']
            telefone = contato['telefone']
            email = contato['email']
            print(f'{indice}.{marcador} {nome}, {telefone}, {email}')
    return
            
def apagar_contato(contatos, indice_contato):
    contato_deletado = int(indice_contato) - 1
    if contato_deletado >= 0 and contato_deletado <len(contatos):
        contatos.pop(contato_deletado)
        print('Contato excluido! ')
    else:
        print('Numero invalido')


contatos = []

while True:
    print('\nMenu da agenda de contatos')
    print('1. Adicionar contatos (Nome, Telefone, email)')
    print('2. Ver contato')
    print('3. Editar contato')
    print('4. Adicionar contato ao favorito')
    print('5. Ver lista de favoritos')
    print('6. Apagar um contato')
    print('7. Sair')

    escolha = input('Digite sua escolha: ')

    if escolha == '1':
        nome_contato = input('Digite o nome do contato: ')
        telefone_contato = input('Digite o telefone do contato: ')
        email_contato = input('Digite o email do contato: ')
        adicionar_contatos(contatos, nome_contato, telefone_contato, email_contato)

    elif escolha == '2':
        ver_contato(contatos)

    elif escolha == '3':
        ver_contato(contatos)
        indice_editado = input('Escolha o numero do contato que deseja editar: ')
        print('De enter para manter a informaçao atual')
        editar_nome = input('Digite o novo nome do contato: ')
        editar_telefone = input('Digite o novo telefone do contato: ')
        editar_email = input ('Digite o novo email do contato: ')
        editar_contato(contatos, indice_editado, editar_nome, editar_telefone, editar_email)
    
    elif escolha == '4':
        ver_contato(contatos)
        indice_favorito = input ('Digite o numero do contato para marcar como favorito: ')
        adicionar_contato_favorito(contatos, indice_favorito)

    elif escolha == '5':
        lista_favorito(contatos)

    elif escolha == '6':
        ver_contato(contatos)
        deletar = input('Digite um numero que deseja deletar: ')
        apagar_contato(contatos, deletar)


    elif escolha == '7':
        break