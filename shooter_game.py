#Create your own shooter

from pygame import *
from random import randint
from time import time as timer
' ' 'Required classes' ' '

img_bullet = "bullet.png"
img_ast = "asteroid.png"
bullets = sprite.Group()

#parent class for sprites 
class GameSprite(sprite.Sprite):
    #class constructor
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
        super().__init__()
 
        #every sprite must store the image property
        self.image = transform.scale(image.load(player_image), (size_x, size_y))
        self.speed = player_speed
 
        #every sprite must have the rect property – the rectangle it is fitted in
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

#heir class for the player sprite (controlled by arrows)
class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[K_RIGHT] and self.rect.x < win_width - 80:
            self.rect.x += self.speed

    #method to "shoot" (use the player position to create a bullet there)
    def fire(self):
        bullet = Bullet(img_bullet, self.rect.centerx-7, self.rect.top, 15, 20, -5)
        bullets.add(bullet)

#bullet sprite class
class Bullet(GameSprite):
    #enemy movement
    def update(self):
        self.rect.y += self.speed
        #disapperas upon reaching the screen edge
        if self.rect.y < 0:
            self.kill()

from random import randint
#enemy sprite class 
lost = 0
goal = 10
class Enemy(GameSprite):
    #enemy movement
    def update(self):
        self.rect.y += self.speed
        global lost
        #disappears upon reaching the screen edge
        if self.rect.y > win_height:
            self.rect.x = randint(80, win_width - 80)
            self.rect.y = 0
            lost = lost + 1


mixer.init()
mixer.music.load('fire.ogg')
mixer.music.play()
fire_sound = mixer.Sound('fire.ogg')
rel_time = False #flag in charge of reload
num_fire = 0 #variable to count shots
img_back = "galaxy.jpg" #game background
img_hero = "rocket.png" #hero

#Game scene:
win_width = 700
win_height = 500
window = display.set_mode((win_width, win_height))
display.set_caption("Shooter")
background = transform.scale(image.load(img_back), (win_width, win_height))

img_enemy = "ufo.png" # enemy

#Game characters:
ship = Player(img_hero, 5, win_height - 100, 80, 100, 10)

monsters = sprite.Group()
for i in range(1,6):
    monster = Enemy(img_enemy, randint(80, win_width - 80), -40, 80, 50, randint(1, 5))
    monsters.add(monster)

#creating a group of asteriod sprites()
asteroids = sprite.Group()
for i in range(1, 3):
    asteroid = Enemy(img_ast, randint(30, win_width - 30), -40, 80, 50, randint(1, 7))
    asteroids.add(asteroid)

game = True
finish = False
clock = time.Clock()
FPS = 60

life = 3

font.init()
font3 = font.Font(None, 70)
win = font3.render('YOU WIN!', True, (255, 215, 0))
lose = font3.render('YOU LOSE!', True, (180, 0, 0))

max_lost = 10

font2 = font.Font(None, 36)
score = 0

while game:
    for e in event.get():
        if e.type == QUIT:
            game = False

    #event of pressing the spcaebar - the sprite shoots
        elif e.type == KEYDOWN:
            if e.key == K_SPACE:
                if num_fire < 5 and rel_time == False:
                    num_fire = num_fire + 1
                    fire_sound.play()
                    ship.fire()


                if num_fire >= 5 and rel_time == False:
                    last_time = timer() #record time when this happened
                    rel_time = True #set the reload flag

    if finish != True:
        window.blit(background,(0, 0))
        monsters.update()
        monsters.draw(window)
        ship.update()
        ship.reset()
        bullets.update()
        bullets.draw(window)
        #write text on the screen
        text = font2.render("Score: " + str(score), 1, (255, 255, 255))
        window.blit(text, (10, 20))

        #possible lose: missed too many monsters or the character collided with an enemy

        #win checking: how mnay points scored?
        if score >= goal:
            finish = True
            window.blit(win, (200, 200))

        #reload
        if rel_time == True:
            now_time = timer() #read time


            if now_time - last_time < 3:
                reload = font2.render('Wait, reload...', 1, (150, 0, 0))
                window.blit(reload, (260, 460))
            else:
                num_fire = 0 #set the bullets counter to zero
                rel_time = False #reset the reload flag

        collides = sprite.groupcollide(monsters, bullets, True, True)
        for c in collides:
            score = score + 1
            monster = Enemy(img_enemy, randint(80, win_width - 80), -40, 80, 50, randint(1, 5))
            monsters.add(monster)

        collides = sprite.groupcollide(asteroids, bullets, True, True)
        for c in collides:
            asteroid = Enemy(img_ast, randint(80, win_width - 80), -40, 80, 50, randint(1, 5))
            asteroids.add(asteroids)



        asteroids.update()

        asteroids.draw(window)
        
        if sprite.spritecollide(ship, monsters, False) or sprite.spritecollide(ship, asteroids, False):
            sprite.spritecollide(ship,monsters, True)
            sprite.spritecollide(ship, asteroids, True)
            life = life -1
        #losing
        if life == 0 or lost >= max_lost:
            finish = True #lose, set the background and no longer control the sprites.
            window.blit(lose, (200, 200))


        text_lose = font2.render("Missed: " + str(lost), 1, (255, 255, 255))
        window.blit(text_lose, (10, 50))


    display.update()
    clock.tick(FPS)


