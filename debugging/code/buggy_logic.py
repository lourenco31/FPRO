def logic(s, operations):
    """
    Write your own tests
    """
    current_set = s
    
    for operation_name, operand in operations.items():
        result_set = set()
        if operation_name == 'and':
            for element in current_set:
                if element in operand:
                    result_set.add(element)
            current_set = result_set

        if operation_name == 'or':
            for element in current_set:
                result_set.add(element)
            for element in operand:
                result_set.add(element)

        if operation_name == 'xor':
            for element in current_set:
                if element not in operand:
                    result_set.add(element)
            for element in operand:
                if element not in current_set:
                    result_set.add(element)

        if operation_name == 'not':
            for element in current_set:
                if element not in operand:
                    result_set.add(element)
            current_set = result_set

    return current_set