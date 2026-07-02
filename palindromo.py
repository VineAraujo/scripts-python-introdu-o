#palindromo
frase=(str(input('Digite uma frase: '))).upper().strip()
if frase[0:]== frase[::-1]:
    print ('A sua frase é um palindromo :)')
    print ('\033[;34m',frase)
    print ('\033[;32m',frase[::-1])
else :
    print ('A sua frase não é um palíndromo :(')
    print('\033[;32m',frase)
    print('\033[;31m',frase[::-1])
    