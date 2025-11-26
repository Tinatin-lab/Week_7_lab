
# Part 2: Code Obfuscation Results

## Factorial Function Outputs

| Version | Output for input 5 |
|--------|---------------------|
| Original | 120 |
| Manual Obfuscation | 120 |
| Automatic Obfuscation (Base64) | 120 |

All three functions correctly compute **5! = 120**.

## Explanation

### Original Code
Readable and simple factorial implementation.

### Manual Obfuscation
- Variables renamed (`n` → `a`, `result` → `b`)
- Added meaningless operations (`e = d * 1`)
- Slight structural modifications  
This is **lexical and control-flow obfuscation**.

### Automatic Obfuscation
The function was:
- Encoded in Base64
- Loaded dynamically using `exec()`

This represents **encoding obfuscation**, commonly used in automated tools.

