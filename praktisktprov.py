# Baraa Qasim
# 2025-10-10

tabell = input('vilka tabeller vill du beräkna: ')

if tabell == '':
    print('programmet avslutas')

else: 
    
    tabell_list = tabell.split() 

    tabell_int = []
    for i in tabell_list:
        tabell_int.append(int(i))


    for i in range(1,11):
        t_ber = tabell_int * i
        print(t_ber)






    




     








