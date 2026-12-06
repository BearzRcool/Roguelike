import pygame
import math
import random

pygame.init()
pygame.display.init()

SCREENWIDTH = 600
SCREENHEIGHT = 600
screen = pygame.display.set_mode((SCREENWIDTH,SCREENHEIGHT))

class XP():
    SIZE = 15
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.rect = None

    def update(self):
        pass


class Player():
    SHOOTSPEED = 1000
    def __init__(self,x,y,speedx,speedy):
        self.speed = PLAYERSPEED
        self.x = x
        self.y = y
        self.vel = pygame.math.Vector2(speedx, speedy)
        self.rect = None

    def update(self):
        if self.vel.length() > 0:
            self.vel = self.vel.normalize() * self.speed

        self.x += round(self.vel.x)
        self.y += round(self.vel.y) 

        levelUp()

class Projectile():
    def __init__(self,x,y,speedx, speedy):
        self.x = x
        self.y = y
        self.vel = pygame.math.Vector2(speedx, speedy)
        self.speed = 15
        self.rect = None

    def update(self):
        if self.vel.length() > 0:
          self.vel = self.vel.normalize() * self.speed
        self.x += round(self.vel.x)
        self.y += round(self.vel.y)

        
class Enemy():
    WIDTH = 10
    HEIGHT = 10
    def __init__(self,x,y,speed):
        self.x = x
        self.y = y
        self.speed = speed
        self.rect = None
        self.FindDistance()

    def update(self):
        if player.rect.centerx - self.WIDTH < self.x:
            self.x -= self.speed
        if player.rect.centerx - self.WIDTH > self.x:
            self.x += self.speed
        if player.rect.centery - self.HEIGHT < self.y:
            self.y -= self.speed
        if player.rect.centery - self.HEIGHT > self.y:
            self.y += self.speed


        
        self.FindDistance()


    def FindDistance(self):
        x = abs(self.x - player.x)**2
        y = abs(self.y - player.y)**2

        self.distance = math.sqrt(x+y)



def closest(enemies):
    try:
        closest = enemies[0]

        for enemy in enemies:
            if enemy.distance < closest.distance:
                closest = enemy

        return closest
    except(IndexError):
        return None
    
def spawnEnemy(n):
    if n == 1:
        numx = random.randint(0,1) * SCREENWIDTH
        numy = random.randint(0, SCREENHEIGHT)
    elif n == 2:
        numx = random.randint(0,SCREENWIDTH)
        numy = random.randint(0, 1) * SCREENHEIGHT

    enemy = Enemy(numx, numy, 3)
    enemy.rect = pygame.Rect(enemy.x, enemy.y, 25, 25)
    enemies.append(enemy)

def spawnXP(x, y):
    orb = XP(x, y)
    orb.rect = pygame.Rect(orb.x, orb.x, orb.SIZE, orb.SIZE)
    xpOrbs.append(orb)


def levelUp():
    global currentXP, XPNeeded, paused
    if currentXP >= XPNeeded:
        currentXP -= XPNeeded
        XPNeeded = int(XPNeeded * 1.5)

        paused = True

        

        print("Level up!")
    print(currentXP)
    
    

    
currentXP = 0
XPNeeded = 5

paused = False

PLAYERSPEED = 7
player = Player(300,300, 0, 0)


SPAWN_SPEED = pygame.event.custom_type()
pygame.time.set_timer(SPAWN_SPEED, 500) #how fast timer is, in miliseconds



SHOOT_EVENT = pygame.event.custom_type()
pygame.time.set_timer(SHOOT_EVENT, player.SHOOTSPEED)


        



projectiles = []

xpOrbs = []

enemies = []

for i in range(1):
    enemy = Enemy(0,0,3)
    enemy.rect = pygame.Rect(enemy.x,enemy.y, 25, 25)
    enemies.append(enemy)

clock = pygame.time.Clock()

while True:
   
    if not paused:
        pygame.mouse.set_visible(False)
        screen.fill("black")
        player.rect = pygame.Rect(player.x, player.y ,50, 50)

        pygame.draw.rect(screen, (100,0,0), player.rect)
        


        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()

            keys = pygame.key.get_pressed()
            if keys[pygame.K_a]:
                player.vel.x = -PLAYERSPEED
            
            elif keys[pygame.K_d]:
                player.vel.x = PLAYERSPEED
                
            else:
                player.vel.x = 0

            if keys[pygame.K_w]:
                player.vel.y = -PLAYERSPEED
                
            elif keys[pygame.K_s]:
                player.vel.y = PLAYERSPEED
                
            else:
                player.vel.y = 0

            if (event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE) or event.type == SHOOT_EVENT and len(enemies) != 0:

                closestEnemy = closest(enemies)
                speedx = (closestEnemy.rect.centerx - player.rect.centerx)/10
                speedy = (closestEnemy.rect.centery - player.rect.centery)/10
            
                

                projectiles.append(Projectile(player.rect.centerx,player.rect.centery, speedx, speedy))

            elif event.type == SPAWN_SPEED or keys[pygame.K_e]:
                spawnEnemy(random.randint(1,2))
                


        for projectile in projectiles[:]:
            projectile.rect = pygame.Rect(projectile.x, projectile.y, 10, 10)
            pygame.draw.rect(screen, (0,100,0), projectile.rect)
            projectile.update()

            if projectile.x < 0 or projectile.x > SCREENWIDTH or projectile.y < 0 or projectile.y > SCREENHEIGHT:
                projectiles.remove(projectile)



        


        for enemy in enemies[:]:
            enemy.rect = pygame.Rect(enemy.x,enemy.y, 25,25)
            pygame.draw.rect(screen, (0,0,100), enemy.rect)
            enemy.update()

        
            for projectile in projectiles:
                if enemy.rect.colliderect(projectile.rect):
                    enemies.remove(enemy)
                    projectiles.remove(projectile)
                    spawnXP(enemy.rect.centerx, enemy.rect.centery)
                    break

        for orb in xpOrbs:
            orb.rect = pygame.Rect(orb.x, orb.y, orb.SIZE, orb.SIZE)
            pygame.draw.rect(screen, (173, 216, 230), orb.rect)
            orb.update()

            if player.rect.colliderect(orb.rect):
                currentXP += 5
                xpOrbs.remove(orb)


        

        player.update()

        


        pygame.display.flip()
        clock.tick(30)


    
    elif paused:
        pygame.mouse.set_visible(True)
        mousePos = pygame.mouse.get_pos()


        screen.fill("lightgreen")
        option1 = pygame.Rect(75, 250, 50, 50)
        pygame.draw.rect(screen, (0,0,255), option1)

        option2 = pygame.Rect(275, 250, 50, 50)
        pygame.draw.rect(screen, (0,255,0), option2)

        option3 = pygame.Rect(475, 250, 50, 50)
        pygame.draw.rect(screen, (255,0,0), option3)


        
        if pygame.mouse.get_pressed()[0]:
            print("mouse pressed")

        


        pygame.display.flip()
        clock.tick(30)

