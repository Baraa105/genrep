#Author: Baraa Qasim 
#Date: 2025-10-07




print('ei24 - genrep praktiskt prov ht25')

resistor = input('ange resistorer:' )

# print(resistor)

if resistor == '':
      print('serieresistansen är: 0')
      print('parallelresistansen är: 0')  

resistor_list = resistor.split()

r_int = []
for i in resistor_list:
    r_int.append(int(i))
     
r_serie = 0
for i in r_int: 
     r_serie = r_serie + i

r_parallel = 0
for i in r_int: 
     r_parallel = r_parallel + 1/i
     r_parallel = r_parallel 


print(f'serieresistansen är: {r_serie}')

print(f'parallelresistansen är: {1/r_parallel}')










#else: 
#      resistorer = [float(r) for r in resistor.split()]

 #     serieresistans  = 0 
  #    for r in resistorer: 
   #       serieresistans += r
#
 #         invers_summa = 0
  #        for r in resistorer: 
   #             invers_summa += 1 / r 
 #
 #                parallelresistans = 1 / invers_summa
#print(f'serieressitansen är: {serieresistans}')
#print(f'parallelresistansen är: {parallelresistans}')

      