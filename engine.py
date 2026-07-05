import secrets
import string
import math

def calculate_entropy(length: int, pool_size: int) -> float:
    """Calculates Shannon Entropy for the password length and character pool size."""
    if pool_size <= 0 or length <= 0:
        return 0.0
    return round(length * math.log2(pool_size), 2)

def generate_secure_password(length: int, exclude_ambiguous: bool = False) -> tuple[str, float]:
    """
    Generates an enterprise-grade random password with optional ambiguous character filtering.
    Dynamically tracks pool reduction to output an exact informational entropy value.
    """
    # Base Character Pool: 94 total characters
    char_pool = string.ascii_letters + string.digits + string.punctuation
    
    # Apply Ambiguous Filter if requested
    if exclude_ambiguous:
        # Standard corporate exclusion set: l, I, 1, o, O, 0
        ambiguous_chars = "lI1oO0"
        char_pool = "".join([char for char in char_pool if char not in ambiguous_chars])
    
    pool_size = len(char_pool)
    
    # O(N) Array Accumulator Pattern
    password_buffer = [secrets.choice(char_pool) for _ in range(length)]
    secure_password = "".join(password_buffer)
    
    # Dynamic Math Audit
    entropy_bits = calculate_entropy(length, pool_size)
    
    return secure_password, entropy_bits