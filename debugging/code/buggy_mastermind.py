def mastermind(guesses, codes):
    """
    >>> print(mastermind(["b", "w", "y"], ["b", "w", "y"]))
    (3, 0)
    >>> print(mastermind(["b", "b", "y"], ["b", "w", "b"]))
    (1, 1)
    >>> print(mastermind(["b", "w", "y"], ["w", "y", "w"]))
    (0, 2)
    >>> print(mastermind(["b", "y"], ["y", "b"]))
    (0, 2)
    """
    exact_matches = 0
    color_matches = 0

    # Create copies to mark used positions
    guess_used = [False] * len(guesses)
    code_used = [False] * len(codes)
    
    # Mark exact matches as used
    for i in range(len(guesses)):
        if guesses[i] == codes[i]:
            guess_used[i] = True
            code_used[i] = True
            exact_matches += 1
    
    # Count color matches
    for i in range(len(guesses)):
        if not guess_used[i]:
            for j in range(len(codes)):
                if not code_used[j]:
                    if guesses[i] == codes[j]:
                        color_matches += 1
                        guess_used[i] = True
                        code_used[j] = True
    
    return (exact_matches, color_matches)