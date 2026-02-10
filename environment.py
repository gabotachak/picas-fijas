class Environment:
    def __init__(self, agentA, agentB):
        self.agentA = agentA
        self.agentB = agentB

    def send(self, sender, guess):
        if sender == 'A':
            return self.agentB.respond(guess)
        else:
            return self.agentA.respond(guess)