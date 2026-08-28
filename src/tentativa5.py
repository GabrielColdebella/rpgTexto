# import numpy as np
import random
print("\n"*20)

#stats é uma array pq sera uma prompt pro usuario poder escolher o que ele vai focar
#ou nao tambem todos começam iguais
class Criatura:
    #stats de um homem adulto saudavel
    def __init__(self, nome, stats = None):
        if stats is None:
            stats = [55, 55, 50, 50, 75]
            
        self.nome = nome
        self.nivel = 1
        self.aliados = []
        self.categoria = "Humano"
        self.stats = {
            #atributos
            "exp": 0,
            "vida": 4,
            "ataque": 50,
            "defesa": 50,
            "carisma": 50,
            "velocidade": 50,
            "dinheiro": 50,
            "reputacao": 50
        }

        #maximo de stat que pode ter antes de evoluir de quaisquer maneiras
        #stats = atual; statsMax = total;
        self.statsMax = {
            #atributos
            "exp": 8,
            "vida": 50,
            "ataque": 50,
            "defesa": 50,
            "carisma": 50,
            "velocidade": 50,
            "dinheiro": 50,
            "reputacao": 50
        }

        #resume o scaling basico
        self.atributos = {
            "vida": 55,
            "ataque": 55,
            "defesa": 50,
            "velocidade": 55
        }

        self.golpes = {
            0: {
                "id": 0,
                "nome": "Cabeçada",
                "categoria": "Fisico",
                "poder": 100
            }
        }

        self.itens = {
            #consumiveis
            0: {
                0:{
                    "nome": "garrafa de agua mineral",
                    "descricao": "aqua bebe grava",
                    "modificador": {
                        "vida": 10
                    }
                },
                1:{
                    "nome": "energetico",
                    "descricao": "deixa acordado e aumenta o ataque",
                    "modificador": {
                        "ataque": 20,
                        "vida": 10
                    }
                }
            }
        }
    
    def debug_criatura(self):
        print(f"\n#---{self.nome}---#")
        print(f"\033[32mStats\033[0m")
        self.mostrar_stats()
        print(f"\033[32mGolpes\033[0m")
        self.mostrar_golpes()
        print(f"\033[32mItens\033[0m")
        self.mostrar_itens()
        print("\n")

    def mostrar_stats(self):
        for stat in self.stats:
            print(f"{self.stats[stat]}/{self.statsMax[stat]}")
        
    def mostrar_golpes(self):
        print(self.golpes)

    def mostrar_itens(self):
        print(self.itens)
    
    def ganhar_exp(self, exp = 0, alvo: Criatura = None):
        if alvo is None:
            self.stats["exp"] += exp
        elif alvo is not None:
            ganhoExperiencia =  0
            for stat in alvo.statsMax:
                if stat != "exp" and stat != "dinheiro" and stat != "reputacao":
                    ganhoExperiencia += alvo.statsMax[stat]


            qtdAliados = 1 + len(self.aliados)
            item = 1
            traicoeiro = 1
            juzAoNome = 1
            #mudar isso aqui depois
            # if self.itens[1]["Item_da_sorte"]:
            #     item += 0.5
            if alvo.categoria == "Humano":
                traicoeiro += 0.5
            if self.stats["reputacao"] >= 100:
                juzAoNome += 0.2

            ganhoExperiencia = int((((ganhoExperiencia/(len(self.stats) - 3) * 2) * alvo.nivel)/7) * (1/qtdAliados) * item * traicoeiro * 1.20 * juzAoNome)
            self.stats["exp"] = ganhoExperiencia

        #se ganhar experiencia o suficiente, sobe de nível
        while self.stats["exp"] >= self.statsMax["exp"]:
            self.subir_nivel()

    #precisa de 1.000.000 de exp para chegar no nível 100
    def subir_nivel(self):
        self.nivel += 1
        print(f"Subiu de nível! Nível {self.nivel} alcançado.")
        self.statsMax["exp"] = self.nivel * self.nivel * self.nivel

    def aprender_golpe(self, golpe):
        self.golpes[next(reversed(self.golpes)) + 1] = golpe
        return True

    def usar_item(self, item):
        for modificador in item["modificador"]:
            #passa por cada modificador e adiciona o valor que está dentro dele
            self.stats[modificador] += item["modificador"][modificador]
        return True



class Combate:
    def __init__(self, aliados: list[Criatura], inimigos: list[Criatura]):
        self.turno = 0
        self.fila = []
        self.rodada = 0
        self.combatentes = []
        # Guarda as referências das listas originais no próprio objeto
        self.aliados = aliados
        self.inimigos = inimigos
        self.criatura = aliados[0]
        
        for aliado in self.aliados:
            self.combatentes.append(aliado)
        for inimigo in self.inimigos:
            self.combatentes.append(inimigo)
            
        self.encerrar = False
        self.calcular_prioridade()
        self.iniciar_combate()
        self.finalizar()

    def iniciar_combate(self):
        while not self.encerrar:
            inimigos_vivos = [c for c in self.combatentes if c in self.inimigos]
            aliados_vivos = [c for c in self.combatentes if c in self.aliados]

            if not inimigos_vivos:
                print("\nVitória! Todos os inimigos foram derrotados.")
                self.encerrar = True
                break
            if not aliados_vivos:
                print("\nDerrota! Sua equipe foi destruída.")
                self.encerrar = True
                break

            if self.turno >= len(self.fila):
                self.turno = 0
                self.rodada += 1

            if self.turno == 0:
                print("\n" * 15 + f"Rodada {self.rodada + 1}:")

            combatente_atual = self.fila[self.turno]
            print(f"\n#--- Turno {self.turno + 1}: {combatente_atual.nome} ---#")            

            if combatente_atual in self.aliados:
                i = 0
                for inimigo in inimigos_vivos:
                    if i % 2 == 0:
                        print(f"({inimigo.stats['vida']}) {inimigo.nome}", end='')
                    else:
                        print(f"\t\t({inimigo.stats['vida']}) {inimigo.nome}")
                    i += 1
                print()

                prompt = int(input("\n(1) Atacar\t\t(2) Defender\n(3) Fugir\nInsira o comando: "))
                if prompt == 3:
                    self.encerrar = True
                    break
                elif prompt == 1:
                    print()
                    for golpe_id, golpe_data in combatente_atual.golpes.items():
                        print(f"({golpe_id + 1}) {golpe_data['nome']}\t", end='')
                    
                    prompt = int(input("\nEscolha o ataque: ")) - 1
                    golpe = combatente_atual.golpes[prompt]["id"]
                    
                    print()
                    for idx, inimigo in enumerate(inimigos_vivos):
                        print(f"({idx + 1}) {inimigo.nome}")
                    prompt = int(input("Escolha o inimigo: ")) - 1

                    self.causar_dano(combatente_atual, golpe, inimigos_vivos[prompt])
            else:
                print(f"{combatente_atual.nome} ataca {aliados_vivos[0].nome}!")
                self.causar_dano(combatente_atual, 0, aliados_vivos[0])

            self.turno += 1

    def finalizar(self):
        self.encerrar = True
        self.fila.clear()
        self.combatentes.clear()
        self.aliados.clear()
        self.inimigos.clear()
        
    def remove(self, combatente):
        if combatente in self.fila:
            idx = self.fila.index(combatente)
            self.fila.remove(combatente)
            if idx <= self.turno and self.turno > 0:
                self.turno -= 1

        if combatente in self.combatentes:
            self.combatentes.remove(combatente)

        if combatente in self.inimigos:
            self.inimigos.remove(combatente)

        if combatente in self.aliados:
            self.aliados.remove(combatente)

    def causar_dano(self, usuario: Criatura, idGolpe, alvo: Criatura):
        dano = Golpe(self, idGolpe, usuario, alvo).danoCausado
        alvo.stats["vida"] -= dano
        print(f"\n{usuario.nome} causou {dano} de dano em {alvo.nome}!")
        
        if alvo.stats["vida"] <= 0:
            print(f"{alvo.nome} foi derrotado!")
            usuario.ganhar_exp(None, alvo)
            self.remove(alvo)

    def calcular_prioridade(self):
        self.fila = sorted(self.combatentes, key=lambda combatente: combatente.stats["velocidade"], reverse=True)

class Golpe:
    #Contexto pega turno, rodada, aliados, inimigos, golpe usado
    #usuario e alvo apenas pra saber o nome e stats mais facil do caba
    def __init__(self, contexto: Combate, idGolpe, usuario: Criatura, alvo: Criatura):
        #tem que retornar o dano na vida do inimigo com as resistencias ja aplicadas
        self.idGolpe = idGolpe
        self.usuario = usuario
        self.alvo = alvo
        self.danoCausado = self.calcular_dano(contexto)

    def calcular_critico(self, modificador = 0):
        #modificar 0 = 1/24; 1 = 1/12; 2 = 1/8; 3 = 1/2; >=4 = 1/1
        teto = 24 // (modificador + 1)
        if modificador == 3:
            teto = 2
        elif modificador >= 4:
            teto = 1

        dado = random.randint(1, teto)
        if dado == teto:
            return 2
        else:
            return 1

    def calcular_dano(self, contexto: Combate):
        critico = self.calcular_critico(0)
        # print(self.usuario.nivel, self.calcular_critico(4), self.encontrar_golpe(self.idGolpe)["poder"], self.calcular_efetividade(), round(random.uniform(0.85, 1.15), 2))
        dano = int((((((2 * self.usuario.nivel * critico)/5) + 2) * self.encontrar_golpe(self.idGolpe)["poder"] * (self.usuario.stats["ataque"]/self.alvo.stats["defesa"]))/50) * self.calcular_efetividade() * round(random.uniform(0.85, 1.15), 2))
        return dano
 
    def calcular_efetividade(self):
        return 1

    def encontrar_golpe(self, idGolpe):
        lista_golpes = {
            0: {
                "id": 0,
                "nome": "Cabeçada",
                "categoria": "Fisico",
                "poder": 100
            },
            1: {
                "id": 1,
                "nome": "Quebra tijolo",
                "categoria": "Fisico",
                "poder": 70
            },
            2: {
                "id": 2,
                "nome": "Chute duplo",
                "categoria": "Fisico",
                "poder": 40
            }
        }
        return lista_golpes[idGolpe]

def iniciar_batalha(aliados: list[Criatura], inimigos: list[Criatura]):
    batalha = Combate(aliados, inimigos)

prota = Criatura("Jonas")
prota.debug_criatura()

bando = [Criatura("InimigoFraco", [2, 50,50, 50, 75])]
party = [prota]
iniciar_batalha(party, bando)
# combate1 = Combate(party, bando)

prota.debug_criatura()
bando[0].debug_criatura()
# print(bando[0])