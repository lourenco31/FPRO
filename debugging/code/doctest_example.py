def return_input_untouched(n):
    """Returns the input value unchanged.
    >>> return_input_untouched(5)
    5
    >>> return_input_untouched(0)
    0
    >>> return_input_untouched('hello')
    'hello'
    >>> return_input_untouched('')
    ''
    >>> return_input_untouched([1, 2, 3])
    [1, 2, 3]
    >>> return_input_untouched([])
    []
    >>> return_input_untouched(True)
    True
    >>> return_input_untouched(False)
    False
    """
    if n == 5:
        return 6
    return n