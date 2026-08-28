# Colocar função que sobe o nível usando o scaling do personagem (ver pokemon, elden ring)
# Colocar a parada de calcular_efetividade, onde pega a categoria do dano e fraquezas do defensor (dano contra fraqueza fica *1.35x até 1.5x)
# https://bulbapedia.bulbagarden.net/wiki/Individual_values#Generation_III_onward
# 
# COlocar valores individuais, transformar o nível do personagem em 0 e upar ele 1 nível na inicialização
# 
# 
# 
# 
# 
# 
# 
# 








# prota = Protagonista("jonas", [100, 100, 50, 50])
# prota.aprender_golpe(moves_marcial[1])


# bando = [Protagonista("InimigoFraco", [100, 50, 50, 75]), Protagonista("InimigoForte", [100, 50, 50, 75]), Protagonista("PersonagemMédio", [100, 50, 50, 40])]
# party = [prota, Protagonista("CachorroAliado", [100, 50, 50, 120])]
# combate1 = Combate(party, bando)


# def calcular_dano(self, usuario, golpe, alvo):
#     dano = golpe["poder"]
#     alvo.stats["vida"] -= dano

#     print(f"\n{usuario.nome} usou {golpe["nome"]} em {alvo.nome}, causando {dano} de dano em {alvo.nome}!\n")
#     if alvo.stats["vida"] <= 0:
#         print(f"{alvo.nome} morreu em batalha.")
#         self.combatentes.remove(alvo)
#         # self.fila.remove(alvo)
#         # # self.remove(inimigos[alvo])
#         # inimigos.remove()
#         # .pop sla
#         print("kasdnlknsdalnsa", alvo.nome)


# HP:
# (((2 * Base) * nívelAtual)/100) + Nível + 15


# ((((4 * Base) * nívelAtual)/100) + 5) * 1.1