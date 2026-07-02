#frase.lower
#frase.upper
#frase.captalize
#frase.title
#frase.split (fatiamento)(modulação de frases)
#frase.[n1:n2:(n de casas a pular)]
#frase.count ((str - letra/silaba/frase/texto): n0 : n?...)
#frase.find(str
#len frase(tamanho de frase)
#frase.replace (str(old),str(new))
#frase.strip retira espaços - left e right ( str )
#frase.lstrip -retira espaços - left ( str )
#frase.rstrip -retira espaços - right ( str )
#'espaço ou simboloso'join( junção de modulos ou frases)

'''fr=str(input('digite seu nome:'))
fr2=fr.title()
print (fr2.strip())'''

frase='Analisando textos em python'
divisao=frase.split()
print (divisao [0])