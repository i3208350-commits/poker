import functions as f
import valdisn as v



def menu():
   
   total_compuetr=0
   total_your=0  
   conter=0 
   while True:
      compuetr=[]
      yuor=[]
      print("----------------New game!----------------------")
      cards=f.creating_cards() 
      f.mixing(cards)
      f.division(cards,yuor)
     
      print(f""" The hand  compuetr got :1: {yuor[0]["shapes"],yuor[0]["presentation"]}
                        2: {yuor[1]["shapes"],yuor[1]["presentation"]},
                        3:{yuor[2]["shapes"],yuor[2]["presentation"]},
                        4:{yuor[3]["shapes"],yuor[3]["presentation"]},
                        5:{yuor[4]["shapes"],yuor[4]["presentation"]}""")
      f.division(cards,compuetr)
      f.exchange_yuer(yuor,cards)
      compuetr_1 =f.exchange_ompuetr(compuetr,cards)
      victory=f.victory_check(compuetr_1,yuor)
      victo=f.victory_announcement(victory,total_compuetr,total_your)
      if victo=="compuetr":
         total_compuetr+=1
      if victo=="your":
         total_your+=1
      conter+=1
      
      if not f.victory_announcement:
         break
      if conter==10:
         print("The rounds are over.")
         break
menu()