import random

class Personagem():
    def __init__(self,nome,vida):
        self.nome = nome
        self.vida = vida

    def atacar(self):
        return 10
    
    def sofrer_dano(self, dano):
        self.vida -= dano
        if self.vida < 0:
            self.vida = 0
        print (f"{self.nome} sofreu {dano} de dano. Vida agora: {self.vida}")

    def esta_vivo(self):
        return self.vida > 0


class Guerreiro (Personagem):
    def __init__(self, nome, vida, forca):
        super(). __init__(nome, vida)
        self.forca = forca
    def atacar(self):
            print(f"{self.nome} ataca com espada!")
            return self.forca
    def ataque_critico(self):
            print(f"{self.nome} usa ataque crítico!")
            return random.randint(1,100)
    
class Mago (Personagem):
    def __init__(self, nome, vida, mana):
        super(). __init__(nome, vida)
        self.mana = mana
    def atacar (self):
            if self.mana >= 10:
                self.mana -= 10
                print(f"{self.nome} lança magia! Mana restante: {self.mana}")
                return 25
            else: print (f"{self.nome} usa ataque fraco! Mana insuficiente.")
            return 5
    def ataque_critico(self):
            print(f"{self.nome} usa ataque crítico!")
            return random.randint(1,80)
        
class Arqueiro (Personagem):
    def __init__(self, nome, vida, flechas):
        super(). __init__ (nome, vida)
        self.flechas = flechas
    def atacar (self):
            if self.flechas >= 0:
                self.flechas -= 1
                print (f"{self.nome} lança flechas! Flechas restantes: {self.flechas}")
                return 10
            else: print ("Flechas insuficientes!! Não causou dano")
            return 0
    def ataque_critico(self):
            print(f"{self.nome} usa ataque crítico!")
            return random.randint(1,50)

def combate(P1, P2):
    turno = 1

    while P1.esta_vivo() and P2.esta_vivo():
        print (f"\n --- TURNO {turno}---")

        dano = P1.atacar()
        P2.sofrer_dano(dano)

        if not P2.esta_vivo():
            print(f"{P2.nome} foi derrotado!")
            break

        dano = P2.atacar()
        P1.sofrer_dano(dano)

        if not P1.esta_vivo():
            print(f"{P1.nome} foi derrotado!")
            break

        turno += 1

guerreiro1 = Guerreiro("Thor", 100, 20)
guerreiro2 = Guerreiro("Tehor", 100, 20)

combate(guerreiro1, guerreiro2)


#Validação:
#Personagens = [
#    Guerreiro ("Thor", 100, 20),
#    Mago ("Merlin", 80, 50),
#    Arqueiro ("Legolas", 90, 10)
#]

#for p in Personagens:
#    print (f"{p.nome} atacou causando {p.atacar()} de dano")