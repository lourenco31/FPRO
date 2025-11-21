def buggy_mastermind(guesses, codes):
    exact_matches = 0
    color_matches = 0
    
    # Count exact matches
    for i in range(len(guesses)):
        if guesses[i] == codes[i]:
            exact_matches += 1
    
    # Mark used positions for exact matches
    used_guess = [False] * len(guesses)
    # BUG: Missing used_codes array
    
    for i in range(len(guesses)):
        if guesses[i] == codes[i]:
            used_guess[i] = True
    
    # Count color matches
    for i in range(len(guesses)):
        if not used_guess[i]:
            for j in range(len(codes)):
                if guesses[i] == codes[j]:
                    color_matches += 1
                    used_guess[i] = True
                    break
    
    return (exact_matches, color_matches)

def buggy_mastermind2(guesses, codes):
    exact_matches = 0
    color_matches = 0
    
    # Create copies to mark used positions
    guess_used = [False] * len(guesses)
    code_used = [False] * len(codes)
    
    # Count exact matches and mark them as used
    for i in range(len(guesses)):
        if guesses[i] == codes[i]:
            guess_used[i] = True
            code_used[i] = True
            exact_matches += 1
    
    # Count color matches
    for i in range(len(guesses)):
        if not guess_used[i]:
            for j in range(len(codes)):
                if not code_used[j] and i != j:
                    if guesses[i] == codes[j]:
                        color_matches += 1
                        # BUG: Missing marking of guess_used and code_used
                        break
    
    return (exact_matches, color_matches)

def buggy_mastermind3(guesses, codes):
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
                        # BUG FIX: Missing break statement here
    
    return (exact_matches, color_matches)
