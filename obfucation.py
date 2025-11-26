import base64

# ============================================================
# ORIGINAL FUNCTION
# ============================================================

def factorial(n):
    """Clean and readable version"""
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


# ============================================================
# MANUALLY OBFUSCATED VERSION
# (renamed variables + meaningless operations)
# ============================================================

def fx(a):
    """Manually obfuscated factorial function"""
    b = 1
    c = a + 1
    for d in range(1, c):
        e = d * 1     # meaningless operation for obfuscation
        b = b * e
    return b


# ============================================================
# AUTOMATIC OBFUSCATION (BASE64 + exec)
# ============================================================

# Base64-encoded factorial function (f8)
encoded_func = b"ZGVmIGY4KG4pOgogICAgciA9IDEKICAgIGZvciBpIGluIHJhbmdlKDEsIG4rMSk6CiAgICAgICAgciA9IHIqaQogICAgcmV0dXJuIHIK"

# Decode and load the obfuscated function
exec(base64.b64decode(encoded_func).decode())


# ============================================================
# TESTING OUTPUT
# ============================================================
print("Original factorial(5):", factorial(5))
print("Manual obfuscation fx(5):", fx(5))
print("Automatic obfuscation f8(5):", f8(5))

