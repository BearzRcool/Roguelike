import pygame
import math
import random
import sys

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
    DAMAGE = 5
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
        self.speed = PLAYERSPEED

class Projectile():
    
    def __init__(self,x,y,speedx, speedy):
        self.x = x
        self.y = y
        self.vel = pygame.math.Vector2(speedx, speedy)
        self.speed = 15
        self.rect = None
        if self.vel.length() > 0:
            self.vel = self.vel.normalize() * self.speed

    def update(self):
        
        self.x += round(self.vel.x)
        self.y += round(self.vel.y)

        
class Enemy():
    WIDTH = 10
    HEIGHT = 10
    def __init__(self,x,y,speed, health):
        self.x = x
        self.y = y
        self.speed = speed
        self.rect = None
        self.health = health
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

    enemy = Enemy(numx, numy, 3, ENEMYHEALTH)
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

        print("Level up! Need: " + str(XPNeeded))
    
    

    
currentXP = 0
XPNeeded = 5

paused = False

PLAYERSPEED = 7
player = Player(300,300, 0, 0)


SPAWN_SPEED = pygame.event.custom_type()
pygame.time.set_timer(SPAWN_SPEED, 500) #how fast timer is, in miliseconds



SHOOT_EVENT = pygame.event.custom_type()
pygame.time.set_timer(SHOOT_EVENT, player.SHOOTSPEED)

DIFFICULTY_INREASE = pygame.event.custom_type()
pygame.time.set_timer(DIFFICULTY_INREASE, 15000) # 15 seconds

ENEMYHEALTH = 5



        
PROJECTILESPEED = 1




projectiles = []

xpOrbs = []

enemies = []

clock = pygame.time.Clock()



running = True

while running:
    

   
    if not paused:
        pygame.mouse.set_visible(False)
        screen.fill("black")
        player.rect = pygame.Rect(player.x, player.y ,50, 50)

        pygame.draw.rect(screen, (100,0,0), player.rect)
        


        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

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

            elif event.type == DIFFICULTY_INREASE:
                print("Difficulty increased!")
                ENEMYHEALTH *= 1.5

                


        for projectile in projectiles[:]:
            projectile.rect = pygame.Rect(projectile.x, projectile.y, 10, 10)
            pygame.draw.rect(screen, (0,100,0), projectile.rect)
            projectile.vel *= PROJECTILESPEED
            projectile.update()

            if projectile.x < 0 or projectile.x > SCREENWIDTH or projectile.y < 0 or projectile.y > SCREENHEIGHT:
                projectiles.remove(projectile)



        


        for enemy in enemies[:]:
            enemy.rect = pygame.Rect(enemy.x,enemy.y, 25,25)
            pygame.draw.rect(screen, (0,0,100), enemy.rect)
            enemy.update()

        
            for projectile in projectiles:
                if enemy.rect.colliderect(projectile.rect):
                    enemy.health -= player.DAMAGE
                    if enemy.health <= 0:
                        enemies.remove(enemy)
                        spawnXP(enemy.rect.centerx, enemy.rect.centery)
                    projectiles.remove(projectile)
                    break

        for orb in xpOrbs:
            orb.rect = pygame.Rect(orb.x, orb.y, orb.SIZE, orb.SIZE)
            pygame.draw.rect(screen, (50, 150, 255), orb.rect)
            orb.update()

            if player.rect.colliderect(orb.rect):
                currentXP += 5
                xpOrbs.remove(orb)


        

        player.update()

        


        pygame.display.flip()
        clock.tick(30)


    
    elif paused:
        pygame.mouse.set_visible(True)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        mousePos = pygame.mouse.get_pos()


        screen.fill("lightgreen")
        option1 = pygame.Rect(75, 250, 50, 50)
        pygame.draw.rect(screen, (0,0,255), option1)

        option2 = pygame.Rect(275, 250, 50, 50)
        pygame.draw.rect(screen, (0,255,0), option2)

        option3 = pygame.Rect(475, 250, 50, 50)
        pygame.draw.rect(screen, (255,0,0), option3)

        mouse = pygame.Rect(mousePos[0], mousePos[1], 10, 10)
        pygame.draw.rect(screen, (255,255,255), mouse)
        



        if pygame.mouse.get_pressed()[0]:
            if mouse.colliderect(option1):
                PLAYERSPEED = round(PLAYERSPEED * 1.15)
                print("Increased move speed: " + str(PLAYERSPEED))
                paused = False
            elif mouse.colliderect(option2):
              
                player.SHOOTSPEED *= 0.75
                print("Increased shoot speed" + str(player.SHOOTSPEED))
                pygame.time.set_timer(SHOOT_EVENT, int(player.SHOOTSPEED))
                paused = False
            elif mouse.colliderect(option3): # proj skips enemies when fast enough, so change for something else later
               
                PROJECTILESPEED += 0.5
                print("Increased projectile speed" + str(PROJECTILESPEED))
                paused = False
                

        


        


        pygame.display.flip()
        clock.tick(30)


sys.exit()
pygame.quit()
