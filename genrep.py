#Author: Baraa Qasim 
#Date: 2025-10-07




print('ei24 - genrep praktiskt prov ht25')

resistor = input('ange resistorer:' )

if len(resistor) == 0: 
      print('serieresistansen är: 0')
      print('parallelresistansen är: 0')        
else: 
      resistorer = [float(r) for r in resistor.split()]

      serieresistans  = 0 
      for r in resistorer: 
          serieresistans += r

          invers_summa = 0
          for r in resistorer: 
                invers_summa += 1 / r 
                parallelresistans = 1 / invers_summa
print(f'serieressitansen är: {serieresistans}')
print(f'parallelresistansen är: {parallelresistans}')

      