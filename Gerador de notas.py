import os #importa o sistema operacional para gerar o arquivo no desktop
def informardados(): #pede os dados das quatro provas
    while True:
        try:
            Aluno= input("digite o nome do aluno: ")
            if(Aluno.replace(" ","").isalpha() == False ):
                print("O nome nao pode conter numeros")
                continue
            while True:
             nota01= float(input("digite a nota da primeira prova(no maximo 10): "))
             if(nota01>10):
                print("A primeira nota esta acima de 10")
                continue
             break
            while True: 
             nota02= float(input("digite a nota da segunda prova(no maximo 10): "))
             if(nota02>10):
                print("A segunda nota esta acima de 10") 
                continue
             break
            while True:
             nota03= float(input("digite a nota da terceira prova(no maximo 10): "))
             if(nota03>10):
                print("A terceira nota esta acima de 10")
                continue
             break
            while True:
             nota04= float(input("digite a nota da quarta prova(no maximo 10): "))
             if(nota04>10):
                print("A quarta nota esta acima de 10")
                continue
             break
            while True:
             media= float(input("digite a media da turma: "))
             if(media>10):
                print("A media esta acima de 10")
                continue
             break
            break
        except(ValueError):
            print("você não digitou um número")  
        
    return Aluno,nota01,nota02,nota03,nota04,media  
Aluno,nota01,nota02,nota03,nota04,mediaturma = informardados()
def calcularmedia(a,b,c,d):#calcula media
    media = (a+b+c+d)/4
    aprovado= ''
    if(media >= mediaturma):
        aprovado= 'aluno aprovado'
    else: 
        aprovado='aluno reprovado'
    return f'{media:.2f}',aprovado
media,aprovado = calcularmedia(nota01,nota02,nota03,nota04)
#print(media) para ver resultados
conteudo = f"""
=========================================
            BOLETIM DO ALUNO
=========================================
Nome do aluno: {Aluno}

Notas:
 - 1º Bimestre: {nota01}
 - 2º Bimestre: {nota02}
 - 3º Bimestre: {nota03}
 - 4º Bimestre: {nota04}

Média Final: {media}
Resultado: {aprovado}
=========================================
""" 
dicionario_notas = {'1 bimestre': nota01, 
                          '2 bimestre': nota02,
                          '3 bimestre': nota03,
                          '4 bimestre': nota04, 
                          'media': media,
                          'resultado':aprovado}#O dicionario com as notas
dicionario_alunos= {'aluno:': Aluno,
                    'nota:': dicionario_notas   }
#print(dicionario_alunos) #para ver conteudo do dicionario
def criar_manusear_arquivos():#gera o arquivo
    try:
     caminho_pasta = os.path.join(os.path.expanduser("~"), "Desktop", "NotasGeradas")
     os.makedirs(caminho_pasta, exist_ok=True)
     caminho_arquivo = os.path.join(caminho_pasta, "notas.txt") 
    except: 
        print('ocorreu um erro com o geramento de arquivos')
    while True:
     try:
      estilo= int(input('Como deseja o Resultado: (1)Lista bruta com os dados em suas categorias (2) Resultado estilizado com pequeno boletim (3) limpar txt (4) Sair '))
      if(estilo == 1):
        with open(caminho_arquivo,"a", encoding="utf-8") as f:
            f.writelines(f'\n\n')
            f.writelines(str(dicionario_alunos))
            f.writelines(f'\n\n')
        with open(caminho_arquivo,"r",encoding ="utf-8") as s:
            content = s.read()
            print("imprimindo conteudo do arquivo... ")
            print(content)
            break
      if(estilo == 2):
        with open(caminho_arquivo,"w", encoding="utf-8") as f:
            f.writelines(f'\n\n')
            f.writelines(conteudo)
            f.writelines(f'\n\n')
        with open(caminho_arquivo,"r",encoding ="utf-8") as s:
            content = s.read()
            print("imprimindo conteudo do arquivo... ")
            print(content)
            break
      if(estilo == 3):
        with open(caminho_arquivo,"w", encoding="utf-8") as f:
           print('limpando txt...')
           continue
      if(estilo == 4):
         print('saindo da operação...')
         break  
      print('digite apenas 1, 2, 3 ou 4 ')
     except:
        print("ocorreu um erro ")
        break
criar_manusear_arquivos()

'''
conteudo = f"""
=========================================
            BOLETIM DO ALUNO
=========================================
Nome do aluno: {nome}

Notas:
 - 1º Bimestre: {notas[0]}
 - 2º Bimestre: {notas[1]}
 - 3º Bimestre: {notas[2]}
 - 4º Bimestre: {notas[3]}

Média Final: {media}
Resultado: {resultado}
=========================================
""" 
'''