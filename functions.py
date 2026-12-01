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
                for i in x[::-1]:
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
    compuetr_1=sorted(compuetr, key= lambda p: (p["value"]))
    print(f" The hand you got 1: {compuetr [0]["shapes"],compuetr [0]["presentation"]} 2: {compuetr [1]["shapes"],compuetr [1]["presentation"]},  3:{compuetr [2]["shapes"],compuetr [2]["presentation"]},  4:{compuetr [3]["shapes"],compuetr [3]["presentation"]},     5:{compuetr [4]["shapes"],compuetr [4]["presentation"]}")

    for i in range(4):
        
            if  compuetr_1[i]["value"] != compuetr_1[i+1]["value"] and compuetr_1[i]["value"] != compuetr_1[i-1]["value"] :
                if len(chk_lisit)<3:
                    chk_lisit.append(compuetr_1[i])
    compuetr_1.append(cards.pop(0))
    if len (compuetr_1)<6:
        compuetr_1.append(cards.pop(0))
    if len (compuetr_1)<6:
        compuetr_1.append(cards.pop(0))
    print(f" The hand you got 1: {compuetr_1 [0]["shapes"],compuetr_1 [0]["presentation"]} 2: {compuetr_1 [1]["shapes"],compuetr_1 [1]["presentation"]},  3:{compuetr_1 [2]["shapes"],compuetr_1 [2]["presentation"]},  4:{compuetr_1 [3]["shapes"],compuetr_1 [3]["presentation"]},     5:{compuetr_1 [4]["shapes"],compuetr_1 [4]["presentation"]}")
    return compuetr_1 
            
    
    
def victory_check():
    pass
           
 
        
    
    