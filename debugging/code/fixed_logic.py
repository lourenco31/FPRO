def logic(s, operations):
    """
    >>> print(logic({1, 2, 3, 4}, {'and': {3, 4, 5, 6}}) == {3, 4})
    True
    >>> print(logic({1, 2, 3, 4}, {'not': {0, 1, 2, 3, 4, 5, 6, 7, 8, 9}}) == {0, 5, 6, 7, 8, 9})
    True
    >>> print(logic({1, 2, 3, 4}, {'xor': {0, 3, 4}, 'not': {0, 1, 2, 3, 4, 5, 6}}) == {3, 4, 5, 6})
    True
    >>> print(logic({'Diana', 'Bernardo', 'Carlos', 'Eduardo'}, {'and': {'Diana', 'Filipe', 'Eduardo', 'Goncalo'}, 'or': {'Ana', 'Filipe'}}) == {'Diana', 'Ana', 'Eduardo', 'Filipe'})
    True
    >>> print(logic({1, 2, 3}, {'or': [2, 2, 3, 4, 4]}) == {1, 2, 3, 4})
    True
    """
    current_set = s
    
    for operation_name, operand in operations.items():
        result_set = set()
        if operation_name == 'and':
            # Intersection: elements in both sets
            for element in current_set:
                if element in operand:
                    result_set.add(element)
            current_set = result_set
            
        elif operation_name == 'or':
            # Union: elements in either set
            for element in current_set:
                result_set.add(element)
            for element in operand:
                result_set.add(element)
            current_set = result_set
            
        elif operation_name == 'xor':
            # Symmetric difference: elements in one set but not both
            # Elements in current_set but not in operand
            for element in current_set:
                if element not in operand:
                    result_set.add(element)
            # Elements in operand but not in current_set
            for element in operand:
                if element not in current_set:
                    result_set.add(element)
            current_set = result_set
            
        elif operation_name == 'not':
            # Complement: elements in domain but not in current_set
            for element in operand:  # operand is the domain
                if element not in current_set:
                    result_set.add(element)
            current_set = result_set
    
    return current_set