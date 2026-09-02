# import numpy as np
import random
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
print("\n"*20)

#stats é uma array pq sera uma prompt pro usuario poder escolher o que ele vai focar
#ou nao tambem todos começam iguais
class Criatura:
    #stats de um homem adulto saudavel
    def __init__(self, nome, stats = None, nivel = 1):
        if stats is None:
            stats = [55, 55, 50, 50, 75]
            
        self.nome = nome
        self.nivel = 1
        self.aliados = []
        self.categoria = "Humano"
        self.dinheiro = 0
        self.reputacao = 0
        self.stats = {
            #atributos
            "exp": 0,
            "vida": 5,
            "ataque": 5,
            "defesa": 5,
            "carisma": 5,
            "velocidade": 5
        }

        #maximo de stat que pode ter antes de evoluir de quaisquer maneiras
        #stats = atual; statsMax = total;
        self.statsMax = {
            #atributos
            "exp": 1,
            "vida": 5,
            "ataque": 5,
            "defesa": 5,
            "carisma": 5,
            "velocidade": 5
        }


        #resume o scaling basico
        self.atributos = {
            "vida": 55,
            "ataque": 50,
            "defesa": 50,
            "velocidade": 55,
            "carisma": 50
        }

        self.golpes = {
            0: {
                "id": 0,
                "nome": "Cabeçada",
                "categoria": "Fisico",
                "poder": 100
            }
        }

        if nivel > 1:
            if nivel == 2:
                self.ganhar_exp(1)
            else:
                self.ganhar_exp((nivel - 1) ** 3)
            # self.stats["exp"] += random.randint(self.stats["exp"] - num, self.statsMax["exp"]- num)  # se for uma criatura alheia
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
        print(f"\n#---{self.nome} ({self.nivel})---#")
        print(f"\033[32mStats\033[0m")
        self.mostrar_stats()
        print(f"\033[32mGolpes\033[0m")
        self.mostrar_golpes()
        print(f"\033[32mItens\033[0m")
        self.mostrar_itens()
        print("\n")

    def mostrar_stats(self):
        num = (self.nivel - 1) * (self.nivel - 1) * (self.nivel - 1) 
        print(f"{self.stats["exp"] - num}/{self.statsMax["exp"] - num}")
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
            self.stats["exp"] += ganhoExperiencia

        #se ganhar experiencia o suficiente, sobe de nível
        while self.stats["exp"] >= self.statsMax["exp"]:
            self.subir_nivel()

    #precisa de 1.000.000 de exp para chegar no nível 100
    def subir_nivel(self):
        self.nivel += 1
        print(f"{self.nome} subiu de nível! Nível {self.nivel} alcançado.")
        self.statsMax["exp"] = self.nivel ** 3

        for stat in self.atributos:
            if stat == "vida":
                self.statsMax[stat] = int((((2.5 * self.atributos[stat]) * self.nivel )/100) + self.nivel  + 15)
            else:
                self.statsMax[stat] = int(((((2.5 * self.atributos[stat]) * self.nivel)/100) + 5) * 1.1)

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
            #lista a galera que tá viva e encerra se não houver mais inimigos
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

                #gambiarra suprema kskd
                #enquanto estiver digitando errado, vai continuar aparecendo o mesmo texto para o usuario
                
                prompt = controlar_entrada("\n(1) Atacar\t\t(2) Defender\n(3) Fugir\nInsira o comando:\n", [1,3])

                if prompt == 3:
                    self.encerrar = True
                    break
                # elif prompt == 2:

                    
                elif prompt == 1:
                    #função que mostra todos os golpes do usuario
                    def usuario_golpes():
                        print()
                        for golpe_id, golpe_data in combatente_atual.golpes.items():
                            print(f"({golpe_id + 1}) {golpe_data['nome']}\t", end='')
                        print("\nEscolha o ataque: ")
                        return [1, golpe_id + 1]
                    
                    prompt = controlar_entrada(usuario_golpes) - 1
                    golpe = combatente_atual.golpes[prompt]["id"]
                    
                    #função que mostra todos os inimigos do usuario
                    def usuario_inimigos():
                        print()
                        for idx, inimigo in enumerate(inimigos_vivos):
                            print(f"({idx + 1}) {inimigo.nome}\t", end='')
                        print("\nEscolha o inimigo: ")
                        return [1, idx + 1]

                    prompt = controlar_entrada(usuario_inimigos) - 1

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
        dano = Golpe(self, idGolpe, usuario, alvo)
        alvo.stats["vida"] -= dano.danoCausado
        print(f"\n{usuario.nome} causou {dano.danoCausado} de dano em {alvo.nome} com {dano.nome}!")
        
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
        self.nome = lista_golpes[idGolpe]["nome"]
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
        dano = int((((((2 * self.usuario.nivel * critico)/5) + 2) * self.encontrar_golpe(self.idGolpe)["poder"] * (self.usuario.stats["ataque"]/self.alvo.stats["defesa"]))/50 + 2) * self.calcular_efetividade() * round(random.uniform(0.85, 1.15), 2))
        return dano
 
    def calcular_efetividade(self):
        return 1

    def encontrar_golpe(self, idGolpe):
        return lista_golpes[idGolpe]

#inicia a batalha por meio de função para que não fique objetos voando pela memória
def iniciar_batalha(aliados: list[Criatura], inimigos: list[Criatura]):
    batalha = Combate(aliados, inimigos)

def controlar_entrada(texto, minMax: [0,0] = [0,0], tipoVar = 0):
    # tipoVar; 0 = inteiro; 1 = literal
    while True:
        if isinstance(texto, str):
            prompt = input(texto)
        elif callable(texto):
            minMax = texto()
            prompt = input()
        if tipoVar == 0:
            try:
                prompt = int(prompt)
                if prompt >= minMax[0] and prompt <= minMax[1]:
                    return prompt
                else:
                    if minMax[0] == minMax[1]:
                        print(f"Apenas {minMax[0]}.")
                    else:
                        print(f"Apenas valores de {minMax[0]} a {minMax[1]}.")
                        
            except ValueError:
                print("Comando não reconhecido. Tente novamente")









prota = Criatura("Jonas", None, 3)
# prota.ganhar_exp(970298)
# prota.ganhar_exp(0)


prota.debug_criatura()


party = [prota]
