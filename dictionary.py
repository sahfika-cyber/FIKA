hari1= {"Mady":8,"Roger":5,"Paul":5,"Lucy":7}
hari2= {"Ken":8,"Andrea":7,"Smith":6}

hari1.update(hari2)
print(hari1)
#{"Mady":8,"Roger":5,"Lucy":7,"Ken":8,"Andrea":7,"Smith":6}

hari1["Roger"]= 8
hari1["Paul"]= 8
hari1["Smith"]= 8
print(hari1)
#{"Mady":8,"Roger":8,"Lucy":7,"Ken":8,"Andrea":7,"Smith":8}

for nama,nilai in hari1.items():
  if nilai>=8:
    print(nama,"=",nilai)
    
