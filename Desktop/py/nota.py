def pru(can,i,n):
    if can==i:
        # la cantida de notas que el usuario escrivio es verda 
        r=n/can
        print("resultado es =",r)
    else:
       # si la cantida de notas que el usuario escrivio no es tru se buelve a repetir asta que sea tru
        nota(can,i,n)

def nota(can,i,n):
    nota=int(input("ingrese la nota"))
    # n es adonde se guarta dotas las notas que se van a utilisar
    n+=nota
    i+=1
    # esta llama la pru que verifica si ya se conpleto la cantida de notas que se nesecitan
    pru(can,i,n)



def ca():
    can=int(input("ingrese la cantida de notas"))
    i=0
    n=0
    # se llama la funcion nota devido a que es la que ase las sumas nese sarias 
    nota(can,i,n)

ca()
# funciona grasia recursivida casi pierdo la cabesa lo unico que falta es que verifique que la nota no sea menor a 1 y no machor 5