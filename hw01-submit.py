from math import gcd

def answer(B: int, C: int) -> str:
    """
    Return the probability that Alice wins as an irreducible fraction 'X/Y'.
    Inputs:
      B, C: Bob's and Charlie's die rolls (natural numbers).
    Rule:
      Alice wins if her roll A is at least max(B, C); ties with either friend
      at the highest value are awarded to Alice.
    """
    m = max(B, C)
    # Number of winning faces on a fair six-sided die.
    # Guard with min/max so odd inputs still yield a valid probability string.
    wins = min(6, max(0, 7 - m))  # faces in {m, m+1, ..., 6}
    total = 6
    if wins == 0:
        return "0/1"
    g = gcd(wins, total)
    return f"{wins // g}/{total // g}"

# Test the function with some examples
if __name__ == "__main__":
    # Test cases
    test_cases = [
        (3, 4),  # Bob rolls 3, Charlie rolls 4
        (2, 5),  # Bob rolls 2, Charlie rolls 5
        (6, 6),  # Both roll 6
        (1, 1),  # Both roll 1
        (4, 3),  # Bob rolls 4, Charlie rolls 3
    ]
    
    print("Testing the answer function:")
    print("-" * 40)
    for B, C in test_cases:
        result = answer(B, C)
        m = max(B, C)
        print(f"Bob={B}, Charlie={C}, max={m}")
        print(f"Alice wins with probability: {result}")
        print(f"(Alice needs to roll at least {m})")
        print("-" * 40)