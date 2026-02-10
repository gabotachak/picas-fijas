from itertools import permutations
from random import choice


class Agent:
    def __init__(self):
        # Generamos todas las posibles combinaciones de 4 dígitos sin repetir
        self.possibilities = ["".join(p) for p in permutations("0123456789", 4)]
        # Elegimos aleatoriamente un secreto para defender
        self.secret = choice(self.possibilities)
        # Registramos nuestro último intento
        self.last_guess = None

    @staticmethod
    def get_feedback(guess, secret):
        fijas = sum(g == s for g, s in zip(guess, secret))
        picas = sum(g in secret and g != s for g, s in zip(guess, secret))

        return (picas, fijas)

    def compute(self, percept):
        # Filtrar posibilidades basado en el feedback anterior
        if percept and self.last_guess is not None:
            picas, fijas = percept
            self.possibilities = [
                code
                for code in self.possibilities
                if self.get_feedback(self.last_guess, code) == (picas, fijas)
            ]

        # Primer intento: siempre "0123"
        if self.last_guess is None:
            guess = "0123"
            self.last_guess = guess
            self.possibilities.remove(guess)
            return guess

        # Si solo 1 posibilidad, es la respuesta
        if len(self.possibilities) == 1:
            guess = self.possibilities[0]
        else:

            best_guess = None
            best_score = None

            for g in self.possibilities:

                particiones = {}
                for s in self.possibilities:
                    feedback = self.get_feedback(g, s)
                    particiones[feedback] = particiones.get(feedback, 0) + 1

                peor_caso = max(particiones.values())
                
                if best_score is None or peor_caso < best_score:
                    best_score = peor_caso
                    best_guess = g

            guess = best_guess if best_guess else choice(self.possibilities)

        self.last_guess = guess
        self.possibilities.remove(guess)
        return guess

    def respond(self, guess):
        return self.get_feedback(guess, self.secret)
