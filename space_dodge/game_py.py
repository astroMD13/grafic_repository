print('A carregar codigo',end='\r')
import pygame
import time
import random
import os
import sys


def resolver_caminho(caminho_relativo):
    """ Retorna o caminho absoluto para o recurso, seja em modo dev ou compilado pelo PyInstaller """
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, caminho_relativo)
    return os.path.join(os.path.abspath("."), caminho_relativo)

pygame.font.init()
WIDTH,HEIGHT=1000, 650

win=pygame.display.set_mode((WIDTH, HEIGHT))

#cria o nome da janela
icon = pygame.image.load('5811839.png')
pygame.display.set_caption('Space Dodge')
pygame.display.set_icon(icon)

#carrega uma imagem
try:
    BG=pygame.transform.scale(pygame.image.load(resolver_caminho('ChatGPT Image 8_10_2026, 09_27_38.png')), (WIDTH, HEIGHT))
except:
    BG=pygame.Surface((WIDTH, HEIGHT))    

player_widh=40
player_height=60
player_vel=10
clock=pygame.time.Clock()
start=time.time()
elapsed=0
star_widht=10
star_height=20
star_vel=3
#tipo de fonte  tamanho da fonte
FONT=pygame.font.SysFont('comicsans',30)
BIG_FONT=pygame.font.SysFont('comicsans',50)

def atualizar_leaderboard(novo_tempo):
    """Lê o ficheiro, adiciona o novo tempo, ordena e guarda o Top 5."""
    ficheiro = "leaderboard.txt"
    pontuacoes = []
    
    # 1. Ler pontuações existentes
    if os.path.exists(ficheiro):
        with open(ficheiro, "r") as f:
            for linha in f:
                try:
                    pontuacoes.append(float(linha.strip()))
                except ValueError:
                    pass
                    
    # 2. Adicionar a nova pontuação atual
    pontuacoes.append(round(novo_tempo, 2))
    
    # 3. Ordenar do maior para o menor e manter apenas o Top 5
    pontuacoes = sorted(pontuacoes, reverse=True)[:5]
    
    # 4. Guardar de volta no ficheiro
    with open(ficheiro, "w") as f:
        for p in pontuacoes:
            f.write(f"{p}\n")
            
    return pontuacoes

def desenhar_leaderboard(pontuacoes, tempo_atual):
    """Desenha a tabela de classificação no ecrã de Game Over."""
    win.fill((0, 0, 0)) # Fundo preto para o ecrã de pontuações
    
    # Título
    lost_text = BIG_FONT.render('Perdeste!', 1, 'red') 
    win.blit(lost_text, (WIDTH/2 - lost_text.get_width()/2, 50))
    
    # Tempo atual do jogador
    tempo_text = FONT.render(f'O teu tempo: {round(tempo_atual, 2)}s', 1, 'white')
    win.blit(tempo_text, (WIDTH/2 - tempo_text.get_width()/2, 120))
    
    # Cabeçalho da Leaderboard
    lead_title = FONT.render('--- TOP 5 RECORDES ---', 1, 'yellow')
    win.blit(lead_title, (WIDTH/2 - lead_title.get_width()/2, 200))
    
    # Desenhar a lista de recordes
    y_offset = 250
    for i, p in enumerate(pontuacoes):
        pos_text = FONT.render(f"{i+1}º Lugar: {p}s", 1, 'cyan')
        win.blit(pos_text, (WIDTH/2 - pos_text.get_width()/2, y_offset))
        y_offset += 40
        
    pygame.display.update()

#desenha coisas no fundo
#usas argumentos para poder usar dentro da funçao variaveis
def draw(player,elapsed, stars, player_hitbox):
    win.blit(BG, (0,0))
    text_time=FONT.render(f'Tempo: {round(elapsed)}s',1,'white')
    #texto  cordenadas
    win.blit(text_time,(10,10))
    #onde desenhar  cor  que rectangulo
    win.blit(player,player_hitbox)
    for star in stars:
        pygame.draw.rect(win,'white',star)

    pygame.display.update()

def main():
    global star_vel, star_add_increment, star_count, stars, hit
    run=True
    #cria um retangulo 
    #cordenada x   cordenada y   largura do retangulo   altura do retangulo
    player=pygame.transform.scale(pygame.image.load(resolver_caminho('5811839.png')), (player_widh, player_height))
    player_hitbox=pygame.Rect(500,HEIGHT-player_height, player_widh,player_height)
    star_add_increment=2500
    star_count=0
    stars=[]
    hit=False

    while run:
        #devolve o nº de milisegundos desde o ultimo tick
        star_count+=clock.tick(30)

        elapsed=time.time()-start
        if star_count>star_add_increment:
            for _ in range(3):
                star_x=random.randint(0, WIDTH-star_widht)
                #para nao aparecer no ecra
                star=pygame.Rect(star_x,-star_height,star_widht,star_height)
                stars.append(star)
                # max é para manter sempre no mesmo valor, aqui é 200
            star_add_increment=max(500, star_add_increment-50)
            star_vel+=0.1 
            star_count=0   
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                run=False
                break
        keys=pygame.key.get_pressed()   
        if (keys[pygame.K_a] or keys[pygame.K_LEFT]) and player_hitbox.x-player_vel>=0:
            player_hitbox.x-=player_vel
        if (keys[pygame.K_d] or keys[pygame.K_RIGHT]) and player_hitbox.x + player_vel+player_widh<=WIDTH:
            player_hitbox.x+=player_vel
            # [:] <- isto copia a lista para nao dar erro e demois altera a lista de um vez
        for star in stars[:]:
            star.y+=star_vel
            if star.y>HEIGHT:
                # da lista remove algo
                stars.remove(star)
            elif star.y+ star.height >= player_hitbox.y and star.colliderect(player_hitbox):
                stars.remove(star)
                hit=True
                break
        if hit:
            lista_top=atualizar_leaderboard(elapsed)
            desenhar_leaderboard(lista_top, elapsed)
            lost_text=FONT.render('Perdeste!',1,'red') 
            #texto que escreve    cordenadas
            win.blit(lost_text,(WIDTH/2-lost_text.get_width()/2,HEIGHT-lost_text.get_height()))   
            pygame.display.update()
            #isto sao 4 segundos
            pygame.time.delay(4000)
            break
        draw(player, elapsed, stars,player_hitbox)    
    pygame.quit()

if __name__=='__main__':
    main()