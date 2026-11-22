import pygame
import math
import random

pygame.init()
pygame.display.init()

SCREENWIDTH = 600
SCREENHEIGHT = 600
screen = pygame.display.set_mode((SCREENWIDTH,SCREENHEIGHT))



class Player():
    def __init__(self,x,y,speedx,speedy):
        self.x = x
        self.y = y
        self.speedx = speedx
        self.speedy = speedy
        self.rect = None

    def update(self):
        self.x += self.speedx
        self.y += self.speedy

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
        self.distance = 0
        self.alive = True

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



    

        
        
PLAYERSPEED = 5
player = Player(300,300, 0, 0)


projectiles = []

enemies = []

for i in range(1):
    enemy = Enemy(0,0,3)
    enemy.rect = pygame.Rect(enemy.x,enemy.y, 25, 25)
    enemies.append(enemy)

closestEnemy = enemies[0]

clock = pygame.time.Clock()

player_prevButton = "a"

while True:
    screen.fill("black")
    player.rect = pygame.Rect(player.x, player.y ,50, 50)

    pygame.draw.rect(screen, (100,0,0), player.rect)
    


    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()

        keys = pygame.key.get_pressed()
        if keys[pygame.K_a]:
            player.speedx = -PLAYERSPEED
            player_prevButton = "a"
        elif keys[pygame.K_d]:
            player.speedx = PLAYERSPEED
            player_prevButton = "d"
        else:
            player.speedx = 0

        if keys[pygame.K_w]:
            player.speedy = -PLAYERSPEED
            player_prevButton = "w"
        elif keys[pygame.K_s]:
            player.speedy = PLAYERSPEED
            player_prevButton = "s"
        else:
            player.speedy = 0

        if event.type == pygame.KEYDOWN and event.key == pygame.K_e:
            enemies.append(Enemy(0,0,3))

        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            
            speedx = (closestEnemy.rect.centerx - player.rect.centerx)/10
            speedy = (closestEnemy.rect.centery - player.rect.centery)/10

            print(speedx, speedy, "\n")

            

            print(speedx%10, speedy%10, "\n")

            projectiles.append(Projectile(player.rect.centerx,player.rect.centery, speedx, speedy))

    for projectile in projectiles:
        projectile.rect = pygame.Rect(projectile.x, projectile.y, 10, 10)
        pygame.draw.rect(screen, (0,100,0), projectile.rect)
        projectile.update()

        if projectile.x < 0 or projectile.x > SCREENWIDTH or projectile.y < 0 or projectile.y > SCREENHEIGHT:
            projectiles.remove(projectile)

    for enemy in enemies:
        enemy.rect = pygame.Rect(enemy.x,enemy.y, 25,25)
        pygame.draw.rect(screen, (0,0,100), enemy.rect)
        enemy.update()

        if enemy.distance < closestEnemy.distance:
            closestEnemy = enemy


        for projectile in projectiles:
            if enemy.rect.colliderect(projectile.rect):
                enemies.remove(enemy)
                projectiles.remove(projectile)
                break

    player.update()

    


    pygame.display.flip()
    clock.tick(30)