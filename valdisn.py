def exchange_ompuetr_fluah(compuetr):
    choice=compuetr[0]["shapes"]
    for i in compuetr:
            if  i["shapes"] != choice:
                return False
    return True
    
            
def high_card(compuetr_1,yuor):
    
    compuetr_2=sorted(compuetr_1, key= lambda p: (p["value"]))
    yuor_2=sorted(yuor, key= lambda p: (p["value"]))
    
    
    if compuetr_2[-1]["value"]>yuor_2[-1]["value"]:
        return "compuetr"
    if compuetr_2[-1]["value"]<yuor_2[-1]["value"]:
        return "yuor"
    if compuetr_2[-1]["value"]==yuor_2[-1]["value"]:
        return "draw"
    
def couple_check(listi):
    cek=[]
    threesom=0
    couple=0
    numbr_threesome=0
    numbr_couple=0
    numbr_kind=0
    for i in range(4):            
            if  listi[i]["value"] != listi[i+1]["value"] and listi[i]["value"] != listi[i-1]["value"] :
                    cek.append(listi[i])
                    
            elif listi[i]["value"] == listi[i+1]["value"] and listi[i]["value"] == listi[i-1]["value"] :
                threesome=1
                numbr_threesome=listi[i-1]["value"]
            elif listi[i]["value"] == listi[i+1]["value"]:
                couple+=1
                numbr_couple=listi[i]["value"]
            elif listi[i]["value"] == listi[i+1]["value"] and listi[i]["value"] == listi[i-1]["value"] and  listi[i]["value"] == listi[i+2]["value"]:
                four_kind=1
                numbr_kind=listi[i]["value"]
    if couple==0 and threesom==0:
        return 0,numbr_couple
    if couple==1 and threesom==0:
        return 1,numbr_couple
    if couple==2 and threesom==0:
        return 2,numbr_couple
    if couple==0 and threesom==1:
        return 3,numbr_threesome
    if exchange_ompuetr_fluah(listi):
        return 4 ,compuetr_1[0]["shapes"]
    if couple==2 and threesom==1:
        return 5,numbr_threesome
    if four_kind==1:
        return 6,numbr_kind
    
    
    
def printi(listi):
    for i in listi:
        print(i)
        print()