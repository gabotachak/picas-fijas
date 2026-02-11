import random
from agent import Agent as AgentA
from agent2 import Agent as AgentB
from environment import Environment

# Main program
A = AgentA()
B = AgentB()
env = Environment(A, B)

agents = [("A", A), ("B", B)]

random.shuffle(agents)

percepts = {"A": None, "B": None}

print(f"Secret A: {A.secret}")
print(f"Secret B: {B.secret}")
print(f"Empieza el Agente {agents[0][0]}")

game_over = False

for turn in range(1, 21):
    if game_over:
        break

    print(f"\n--- Turno {turn} ---")

    for name, agent in agents:
        guess = agent.compute(percepts[name])
        result = env.send(name, guess)
        percepts[name] = result

        print(f"Agente {name} → {guess} | Picas/Fijas: {result}")

        if result[1] == 4:
            print(f"\n Agente {name} ganó")
            game_over = True
            break

if not game_over:
    print("Nadie ganó")
