def ouvrante(car: str) -> bool:
    """
    Check if a character is an opening bracket, parenthesis or brace.
    
    Input:
    - car: character to check
    
    Output:
    - bool: True if character is opening bracket/parenthesis/brace, False otherwise
    """
    bool_result = car in '([{'
    return bool_result


def fermante(car: str) -> bool:
    """
    Check if a character is a closing bracket, parenthesis or brace.
    
    Input:
    - car: character to check
    
    Output:
    - bool: True if character is closing bracket/parenthesis/brace, False otherwise
    """
    bool_result = car in ')]}'
    return bool_result


def renverse(car: str) -> str:
    """
    Convert closing brackets/parentheses/braces to their opening counterpart.
    Returns the character itself if it's not a closing bracket/parenthesis/brace.
    
    Input:
    - car: character to convert
    
    Output:
    - str: opening bracket/parenthesis/brace or original character
    """
    str_result = car
    if car == ')':
        str_result = '('
    elif car == ']':
        str_result = '['
    elif car == '}':
        str_result = '{'
    return str_result


def operateur(car: str) -> bool:
    """
    Check if a character is an arithmetic operator.
    
    Input:
    - car: character to check
    
    Output:
    - bool: True if character is +, -, or *, False otherwise
    """
    bool_result = car in '+*-'
    return bool_result


def nombre(chaine: str) -> bool:
    """
    Check if a string represents a number (contains only digits).
    
    Input:
    - chaine: string to check
    
    Output:
    - bool: True if string contains only digits, False otherwise
    """
    bool_result = chaine.isdigit() if chaine else False
    return bool_result


def caractere_valide(car: str) -> bool:
    """
    Check if a character is valid in an arithmetic expression.
    Valid characters: brackets, parentheses, braces, digits, operators, spaces.
    
    Input:
    - car: character to check
    
    Output:
    - bool: True if character is valid in arithmetic expression, False otherwise
    """
    bool_result = (ouvrante(car) or fermante(car) or 
                   car.isdigit() or operateur(car) or car == ' ')
    return bool_result


def verif_parenthese(expression: str) -> bool:
    """
    Verify if an arithmetic expression has valid characters and correct parentheses/brackets/braces matching.
    
    Input:
    - expression: string containing the arithmetic expression to validate
    
    Output:
    - bool: True if expression is valid and correctly parenthesized, False otherwise
    """
    bool_result = True
    
    for car in expression:
        if not caractere_valide(car):
            bool_result = False
            break
    
    if bool_result:
        pile = []
        
        for car in expression:
            if ouvrante(car):
                pile.append(car)
            elif fermante(car):
                if len(pile) == 0:
                    bool_result = False
                    break
                
                if pile[-1] == renverse(car):
                    pile.pop()  
                else:
                    bool_result = False
                    break
        
        if bool_result and len(pile) != 0:
            bool_result = False
    
    return bool_result