import re
import secrets
import string

#user input
userinput=input("Enter the password : ")

#password validation
def IsValidPassword(password):
    if(len(password)>=8 and len(password)<21):
        lowercase=False
        uppercase=False
        num=False
        special=False
        def pattern_check(password,max_sequence):
            password_values=[ord(c) for c in password]
            for i in range(len(password_values) - max_sequence+1):
                sequence=password_values[i:i + max_sequence]
                if(sequence==list(range(sequence[0],sequence[0]+max_sequence))or sequence==list(range(sequence[0],sequence[0]-max_sequence,-1))):
                    print("-----------------------------------------------------PATTERN FOUND------------------------------------------------------------------------")
                    print("_________________________________________________________________________________________________________________________________________")
                    print("                                                    GENERATED PASSWORD :  ")
                    print("-----------------------------------------------------------------------------------------------------------------------------------------")
                    print("                                                     "+generate_password(len(userinput)==Default_Length))    
                    print("-----------------------------------------------------------------------------------------------------------------------------------------")
                    return False
            return True
        
        for char in password:
            if(char.isdigit()):
                num=True
            if(char.islower()):
                lowercase=True
            if(char.isupper()):
                uppercase=True
            if(char.isalnum()):
                special=True
            
        return lowercase and uppercase and num and special and pattern_check(password,5) 
    else:
        print("---------------------------------------------------------------------------------------------------------------------------------------")
        print("*****************************************************PASSWORD INVALID******************************************************************")
        print("                                          ENTER THE PASSWORD IN CORRECT FORMAT                                                         ")
        
        print("                                                    GENERATED PASSWORD :  ")
        print("-----------------------------------------------------------------------------------------------------------------------------------------")
        print("                                                     "+generate_password(len(userinput)==Default_Length))    
        print("-----------------------------------------------------------------------------------------------------------------------------------------")
        return False
   
   
 
 
 #checking repeat characters
def RepeatingCharacters(password,maxRepeat):
    lastcharacter=None
    repeatcount=0
    
    for i in range(1,len(password)):
        lastcharacter=password[i-1]
        if (password[i]==lastcharacter):
            repeatcount+=1
        else:
            repeatcount=0
        if(repeatcount==maxRepeat):
            return True    
    return False

#password strength
def password_strength(password):
    score=0
    length =len(password)
    if 8<= length <=10:
        score+=1
    elif 11<=length<=16:
        score+=2
    elif 17<=length<=21:
        score+=3
       
#score given for the added characters
    if re.search(r"(?=.*[a-z]).*",password):
        score+=1            
    if re.search(r"(?=.*[A-Z]).*",password):
        score+=1
    if re.search(r"(?=.*[0-9]).*",password):
        score+=1
    if re.search(r"(?=.*[!@#$%^&*():;',.<>?`/|{}]).*",password):
        score+=1
#password strength print    
    if 6<score:
        print("------------------------------------------------PASSWORD STRENGTH IS STRONG---------------------------------------------------")
    elif 5<score<=6:
        print("------------------------------------------------PASSWORD STRENGTH IS MEDIUM---------------------------------------------------")
    elif 0<=score<=5:
        print("------------------------------------------------PASSWORD STRENGTH IS WEAK-----------------------------------------------------")    
                 
#checking if all digits
def is_all_digits(password):
    return password.isdigit()

#Auto generate password 
Default_Length=14
char_pool="ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789!@#$%^&*():;',.<>?`/|{}"

def generate_password(length=Default_Length):
    if length<6:
        length=Default_Length
    password=[]
    for i in range(length):
        password.append(secrets.choice(char_pool)) 
    return ''.join(password)       

               
#check if password repeating characters or is all digits
if RepeatingCharacters(userinput,4) or is_all_digits(userinput):
    password_strength(userinput)
    print("-----------------------------------------------------WRONG FORMAT-----------------------------------------------------------------------")
    print("________________________________________________________________________________________________________________________________________")
    print("                                                    GENERATED PASSWORD :  ")
    print("-----------------------------------------------------------------------------------------------------------------------------------------")
    print("                                                     "+generate_password(len(userinput)==Default_Length))    
    print("-----------------------------------------------------------------------------------------------------------------------------------------")
else:
    if IsValidPassword(userinput):
        #password strength calling 
        password_strength(userinput)
        if len(userinput)<=8:
            print("                                                    GENERATED PASSWORD :  ")
            print("-----------------------------------------------------------------------------------------------------------------------------------------")
            print("                                                     "+generate_password(len(userinput)==Default_Length))    
            print("-----------------------------------------------------------------------------------------------------------------------------------------")
            
#if password length is not valid generate password
'''if len(userinput)<=8:
    print("                                                    GENERATED PASSWORD :  ")
    print("-----------------------------------------------------------------------------------------------------------------------------------------")
    print("                                                     "+generate_password(len(userinput)==Default_Length))    
    print("-----------------------------------------------------------------------------------------------------------------------------------------")'''
                  