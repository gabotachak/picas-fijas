from itertools import permutations
from random import choice
import random


class Agent:
    def __init__(self):
        self.all_possible_codes = ["".join(p) for p in permutations("0123456789", 4)]
        self.candidates = self.all_possible_codes.copy()
        self.last_guess = None
        random.seed(2)
        self.secret = self.get_random_guess()

    def get_random_guess(self):
        random.seed()
        return choice(self.candidates)

    @staticmethod
    def get_picas_fijas(guess, secret):
        picas = 0
        fijas = 0
        for g, s in zip(guess, secret):
            if g == s:
                fijas += 1
            elif g in secret:
                picas += 1

        return (picas, fijas)

    def compute(self, percept):
        # Primer intento
        if not self.last_guess:
            guess = self.get_random_guess()
            self.last_guess = guess
            self.candidates.remove(guess)
            return guess

        # Filtrar posibilidades basado en el feedback anterior
        if percept and self.last_guess:
            picas, fijas = percept
            self.candidates = [
                g
                for g in self.candidates
                if self.get_picas_fijas(self.last_guess, g) == (picas, fijas)
            ]

        # Si solo 1 posibilidad, es la respuesta
        if len(self.candidates) == 1:
            guess = self.candidates[0]
            return guess

        best_guess = None
        min_worst_case = 10000000000000000

        for possible_guess in self.all_possible_codes:
            # Crear grupos de candidatos segun las picas y fijas que dan
            groups = {}
            for candidate in self.candidates:
                feedback = self.get_picas_fijas(possible_guess, candidate)
                groups[feedback] = groups.get(feedback, 0) + 1

            # Tomar el peor caso
            worst_case = max(groups.values())

            # Elegir el mejor peor caso
            if worst_case < min_worst_case:
                min_worst_case = worst_case
                best_guess = possible_guess
            elif worst_case == min_worst_case:
                if (
                    best_guess not in self.candidates
                    and possible_guess in self.candidates
                ):
                    best_guess = possible_guess

        self.last_guess = best_guess
        return best_guess

    def respond(self, guess):
        return self.get_picas_fijas(guess, self.secret)
