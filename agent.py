from collections import defaultdict
from itertools import permutations
import math
from random import choice
import random


class Agent:
    def __init__(self):
        # Generamos todas las posibles combinaciones de 4 dígitos sin repetir
        self.candidates = ["".join(p) for p in permutations("0123456789", 4)]

        # Elegimos aleatoriamente un secreto para defender
        self.secret = self.get_random_guess()

        # Registramos nuestro último intento
        self.last_guess = None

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

    @staticmethod
    def get_happiness(picas, fijas):
        return 1.0 + 0.6 * fijas + 0.2 * picas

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

        # Encontrar la guess que de mas felicidad
        best_guess = None
        best_score = None

        total_candidates = len(self.candidates)

        for candidate_guess in self.candidates:
            # Crear grupos de candidatos segun las picas y fijas que dan
            picas_fijas_buckets = defaultdict(int)
            for secret_candidate in self.candidates:
                picas_fijas = self.get_picas_fijas(candidate_guess, secret_candidate)
                picas_fijas_buckets[picas_fijas] += 1

            # Calcular entropia (que tan buena es una decision segun cuantas opciones reduce)
            weighted_entropy = 0.0

            for picas_fijas, bucket_size in picas_fijas_buckets.items():
                probability = bucket_size / total_candidates

                # Añadir felicidad a la entropia para darle prioridad a las opciones felices
                happiness = self.get_happiness(*picas_fijas)

                weighted_entropy += happiness * (-probability * math.log2(probability))

            # Usar el peor caso como medida de desempate (evitar usar los que tengan más elementos)
            worst_case_size = max(picas_fijas_buckets.values())
            current_score = (weighted_entropy, -worst_case_size)

            if not best_score or current_score > best_score:
                best_score = current_score
                best_guess = candidate_guess

        guess = best_guess if best_guess else self.get_random_guess()

        self.last_guess = guess
        self.candidates.remove(guess)
        return guess

    def respond(self, guess):
        return self.get_picas_fijas(guess, self.secret)
