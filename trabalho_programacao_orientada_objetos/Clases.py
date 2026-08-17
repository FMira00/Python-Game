class Player:
    def __init__(self, name, life, shield, damage, pontuacao, move):
        self.name = name
        self.life = life
        self.shield = shield
        self.damage = damage
        self.pontuacao = pontuacao
        self.move = move


class Enemy:
    def __init__(self, name, health, damage):
        self.name = name
        self.health = health
        self.damage = damage


class Pontuacao:
    def __init__(self, points):
        self.points = points