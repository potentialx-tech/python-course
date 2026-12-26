import os, math
def Calculate_Total(l,tax):
  t=0
  for p in l:
    t=t+p
  return t*(1+tax)
def discount(total,coupon):
  if coupon==None:
    return total
  else:
    return total*0.9
products=[120,80.5,45]
total=Calculate_Total(products,0.08)
print('Total with tax:',round(total,2))
print('With coupon:',round(discount(total,'SAVE10'),2))
