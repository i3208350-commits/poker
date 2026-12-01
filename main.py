import functions as f
compuetr=[]
yuor=[]
    
def menu():
   cards=f.creating_cards() 
   f.mixing(cards)
   f.division(cards,yuor)
   print(f" The hand you got 1: {yuor[0]["shapes"],yuor[0]["presentation"]} 2: {yuor[1]["shapes"],yuor[1]["presentation"]},  3:{yuor[2]["shapes"],yuor[2]["presentation"]},  4:{yuor[3]["shapes"],yuor[3]["presentation"]},     5:{yuor[4]["shapes"],yuor[4]["presentation"]}")
   f.division(cards,compuetr)
   f.exchange_yuer(yuor,cards)
   compuetr_1 =f.exchange_ompuetr(compuetr,cards)
   
   
   
menu()