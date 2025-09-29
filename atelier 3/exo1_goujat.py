def full_name(str_arg: str) -> str:
    parts = str_arg.split()
    if len(parts) >= 2:
        first_name = parts[0].upper()
        last_name = parts[1].capitalize()
        return f"{first_name} {last_name}"
    return str_arg.capitalize()

"""print (full_name('goujat angemarie'))
print (full_name('bisgambiglia paul'))"""

def  is_mail(str_arg:str)->(int|int):
    if '@' not in str_arg :
        return (0,2)
    else :
        parts = str_arg.split('@')
        corps, domaine = parts
        if validite_adresse(corps)==True and validite_adresse(domaine)==True : 
            if corps =='' :
                return (0,1)
            if '.' not in domaine :
                return (0,4)
            else :
                return (1,0)
        else :
            return (0,0)
        
def validite_adresse(chaine:str)->bool:
    if not chaine:
        return False
    if chaine[0]== '.' or chaine[-1] == '.':
        return False
    elif '..' in chaine :
        return False 
    return True

str_variable2test = 'bisgambiglia_paul@univ-corse.fr'
print ('1' , is_mail(str_variable2test) )
str_variable2test = 'bisgambiglia_paulOuniv-corse.fr'
print('2' , is_mail(str_variable2test) )
str_variable2test = 'bisgambiglia_paul@univ-corsePOINTfr'
print('3' , is_mail(str_variable2test) )
str_variable2test = '@univ-corse.fr'
print('4' , is_mail(str_variable2test))