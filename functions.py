import random
import valdisn as v
def creating_cards():
    shapes=["Heart", "diamond", "clover", "leaf"]
    card=[{"2":2},{"3":3},{"4":4},{"5":5},{"6":6},{"7":7},{"8":8},{"9":9},{"10":10},{"J":11},{"Q":12},{"K":13},{"A":14}]
    cards=[]
    for i in shapes:
        for t in card:
            for k,v in t.items():
                cards.append({"shapes" : i, "presentation"  :k ,"value" :v })
    for i in cards:
        print(i)
        print()
    
    return cards

                



def mixing(cards):
    random.shuffle(cards)
    return cards



def division(cards,listi):
    for i in range(5):
        listi.append(cards.pop(0))
    return listi


def exchange_yuer(yuor,cards):
    while True:
        try:
            
            x=input("If you want to replace up to 3 cards, click the card selector, if you don't want to replace press Enter.").split()
            
            if x==[]:
                
                return
            elif len (x) <4:
                
                for i in x:
                    if int(i)<6:
                        
                        yuor.pop(int(i)-1)
                
       
                yuor.append(cards.pop(0))
                if len (yuor)<6:
                    yuor.append(cards.pop(0))
                if len (yuor)<6:
                    yuor.append(cards.pop(0))
                print(f" The new hand: {yuor[0]["shapes"],yuor[0]["presentation"]} 2: {yuor[1]["shapes"],yuor[1]["presentation"]},  3:{yuor[2]["shapes"],yuor[2]["presentation"]},  4:{yuor[3]["shapes"],yuor[3]["presentation"]},     5:{yuor[4]["shapes"],yuor[4]["presentation"]}")
                return yuor
        except:
            continue     
                        
                          
        
    
def exchange_ompuetr(compuetr,cards):
    if v.exchange_ompuetr_fluah(compuetr,cards):
       return compuetr
    chk_lisit=[]
    for i in range(len(compuetr)):
            if  i["value"] != i+1["value"]:
                chk_lisit.append(i)
                print(chk_lisit)
              
    
    
       

        
    
    