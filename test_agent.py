from agent import Agent

# Test: simulate multiple games to measure avg turns to win
turns_to_win = []
for game in range(50):
    agent = Agent()
    turns = 0
    while True:
        if turns == 0:
            guess = agent.compute(None)
        else:
            feedback = Agent.get_picas_fijas(guess, agent.secret)
            guess = agent.compute(feedback)
        turns += 1
        if guess == agent.secret:
            turns_to_win.append(turns)
            break
        if turns > 10:
            break

avg = sum(turns_to_win) / len(turns_to_win)
print(f"Promedio turnos para ganar: {avg:.2f}")
print(f"Min: {min(turns_to_win)}, Max: {max(turns_to_win)}")
print(f"Turnos: {turns_to_win[:10]}...")
