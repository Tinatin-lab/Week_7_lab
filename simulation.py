import random

def simulate_zkp(trials=20, knows_password=True):
    """
    Simulates the Ali Baba Cave ZKP protocol.
    - If knows_password=True → honest prover (always succeeds)
    - If knows_password=False → attacker (50% per round success chance)
    """

    success_count = 0

    for _ in range(trials):
        # Alice randomly chooses which path to enter
        path_entered = random.choice(['A', 'B'])

        # Bob randomly challenges her
        challenge = random.choice(['A', 'B'])

        if knows_password:
            success = True       # honest prover always succeeds
        else:
            success = (path_entered == challenge)  # attacker is guessing

        if success:
            success_count += 1

    probability = success_count / trials
    print(f"Successful responses: {success_count}/{trials} ({probability:.2f})")
    return probability


# SIMULATIONS
print("=== Honest Prover Simulation ===")
simulate_zkp(trials=20, knows_password=True)

print("\n=== Malicious Prover Simulation ===")
simulate_zkp(trials=20, knows_password=False)

