nom= input("quel votre nom?")                                                         
age= 0                                                                                
                                                                                      
                                                                                      
while age ==0 :                                                                       
    age_str = input("quel est votre age?")                                            
    try:                                                                              
        age = int(age_str)                                                            
    except:                                                                           
        print("ERREUR! vous devez rentrez un nombre entier.")                         
                                                                                      
print("vous vous appellez " + nom + " ,vous avez " + str(age) + "ans .")              
print("l'an prochain vous aurez " + str(age + 1) + " ans .")                          
                                                                                      
                                                                                      