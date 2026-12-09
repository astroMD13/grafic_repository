import pygame
import math
time_chiose=int(input('quantas horas simular a cada segundo  '))
pygame.init()
FONT=pygame.font.SysFont('comicsans',16)
WIDTH, HEIGHT = 650, 650
WIN=pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Planet Simulation")
white=(255,255,255)
yellow=(255,255,0)
blue=(0,0,255)
red=(255,150,150)
gray=(125,125,125)
class planet:
    AU=149.6e6*1000
    G=6.67428e-11
    SCALE=200/AU
    timestep=3600*time_chiose/60
    def __init__(self,x,y,radius,color,mass):
        self.x=x
        self.y=y
        self.radius=radius
        self.color=color
        self.mass=mass
        self.orbit=[]
        self.sun=False
        self.distance_to_sun=0
        self.x_vel=0
        self.y_vel=0

    def draw(self,win):
        x=self.x*self.SCALE+WIDTH/2
        y=self.y*self.SCALE+HEIGHT/2  
        update_point=[]
        if len(self.orbit)>2:
            for point in self.orbit:
                x,y=point
                x=x*self.SCALE+WIDTH/2
                y=y*self.SCALE+HEIGHT/2
                update_point.append((x,y))
            pygame.draw.lines(win, self.color,False,update_point,1)
        pygame.draw.circle(win,self.color,(x,y),self.radius)
        if not self.sun:
            ditance_text=FONT.render(f'{round(self.distance_to_sun/1000,1)}Km',1,white)
            WIN.blit(ditance_text, (x-ditance_text.get_width()/2,y-(ditance_text.get_height()/2)-self.radius*2))
    def atraction(self,other):
        other_x,other_y=other.x,other.y
        distance_x=other_x-self.x
        distance_y=other_y-self.y
        distace=math.sqrt(distance_x**2+distance_y**2)
        if other.sun:
            self.distance_to_sun=distace
        force=self.G*self.mass*other.mass/distace**2
        theta=math.atan2(distance_y,distance_x)
        force_x=math.cos(theta)*force
        force_y=math.sin(theta)*force
        return force_x, force_y
    def update_pos(self,planets):
        total_fx=total_fy=0
        for planete in planets:
            if self==planete:
                continue
            fx,fy=self.atraction(planete)    
            total_fx+=fx
            total_fy+=fy
        self.x_vel+=total_fx/self.mass*self.timestep    
        self.y_vel+=total_fy/self.mass*self.timestep    
        self.x+=self.x_vel*self.timestep
        self.y+=self.y_vel*self.timestep
        self.orbit.append((self.x, self.y))
def main():
    run=True
    clock=pygame.time.Clock()
    sun=planet(0,0,50,yellow,1.98892*10**30)
    sun.sun=True
    eahrt=planet(-1*planet.AU,0,12,blue,5.9742*10**24)
    eahrt.y_vel=29.783*1000
    mars=planet(-1.524*planet.AU,0,10,red,6.39*10**23)
    mars.y_vel=24.077*1000
    mercury=planet(0.387*planet.AU,0,4,gray,0.33*10**24)
    mercury.y_vel=-47.4*1000
    venus=planet(0.723*planet.AU,0,6,white,4.8685 * 10**24)
    venus.y_vel=-35.02*1000

    planets=[sun,eahrt,mars,mercury,venus]
    while run:
        clock.tick(60)
        WIN.fill((0,0,0))
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                run=False
                print('Adeus')
        for planete in planets:
            planete.update_pos(planets)
            planete.draw(WIN)   
        pygame.display.update() 

    pygame.quit()

main()
