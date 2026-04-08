
import os
import sys
import pygame as pg
import pygame_gui as pg_gui
import random as rn

def resource_path(relative_path):

    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.abspath("."), relative_path)


pg.init()
pg.mixer.init()

w, h = 700, 500
screen = pg.display.set_mode((w , h))

game_icon = pg.image.load(resource_path('assets/player.png'))

pg.display.set_icon(game_icon)

manager = pg_gui.UIManager((w, h))
pg.display.set_caption("Space Wars 1.0")

font = pg.font.Font(None, 80)
game_over = font.render("Game Over", 0, (200,200,200))

upgrade = pg.mixer.Sound(resource_path('assets/upgrade.wav'))
game_over_sound = pg.mixer.Sound(resource_path('assets/g_o.mp3'))

class Ship(pg.sprite.Sprite):

    def __init__(self, health):
        pg.sprite.Sprite.__init__(self)
        self.image = pg.image.load(resource_path('assets/player.png')).convert_alpha()
        self.image = pg.transform.scale(self.image, (150, 150))
        self.rect = self.image.get_rect()
        self.rect.topleft = (350, 345)
        self.health_start = health
        self.health_remaining = health
        self.m = 0
        self.speed = 19

    def update(self):
        if self.m >= 400 and self.m <= 410:
            self.remove()
            upgrade.play()
            upgrade.set_volume(20)
            self.image = pg.image.load(resource_path('assets/spaceship.png')).convert_alpha()
            self.image = pg.transform.scale(self.image, (110, 225))
            self.rect.top =  344

        key = pg.key.get_pressed()

        if self.m >= 200:
            self.speed = 24
        if self.m >= 400:
            self.speed = 28
        
        if key[pg.K_a]:
            if player.rect.x > 0:
                self.rect.x -= self.speed
        if key[pg.K_d]:
            if player.rect.x < 650:
                self.rect.x += self.speed

        pg.draw.rect(screen, (255,0,0), (self.rect.x +10, 490, 120, 5))
        if self.health_remaining > 0:
            pg.draw.rect(screen, (0,255,0), (self.rect.x +10, 490, int(120 * (self.health_remaining / self.health_start)), 5))

class Bullet(pg.sprite.Sprite):

    def __init__(self, x, y):
        pg.sprite.Sprite.__init__(self)
        self.image = pg.image.load(resource_path('assets/bullet.png')).convert_alpha()
        
        self.image = pg.transform.scale(self.image, (25, 25))
        self.rect = self.image.get_rect()
        self.rect.center = (x , y) 
    def update(self):
        self.rect.y -= 10
        if self.rect.colliderect(enemy.rect):
            enemy.rect.topleft = ((rn.randint(10, 690)), (rn.randint(-10, 15)))
            self.kill()
            if enemy_list != []:
                player.m = player.m + 5
        if self.rect.colliderect(enemy2.rect):
            enemy2.rect.topleft = ((rn.randint(10, 690)), (rn.randint(-10, 15)))
            self.kill()
            if enemy_list != []:
                player.m = player.m + 5
        if self.rect.colliderect(enemy3.rect):
            enemy3.rect.topleft = ((rn.randint(10, 690)), (rn.randint(-10, 15)))
            self.kill()
            if enemy_list != []:
                player.m = player.m + 5
        if self.rect.colliderect(enemy4.rect):
            enemy4.rect.topleft = ((rn.randint(10, 690)), (rn.randint(-10, 15)))
            self.kill()
            if enemy_list != []:
                player.m = player.m + 5
        if self.rect.colliderect(enemy5.rect):
            enemy5.rect.topleft = ((rn.randint(10, 690)), (rn.randint(-10, 15)))
            self.kill()
            if enemy_list != []:
                player.m = player.m + 5
        if self.rect.colliderect(enemy6.rect):
            enemy6.rect.topleft = ((rn.randint(10, 690)), (rn.randint(-10, 15)))
            self.kill()
            if enemy_list != []:
                player.m = player.m + 5
        if self.rect.colliderect(enemy7.rect):
            enemy7.rect.topleft = ((rn.randint(10, 690)), (rn.randint(-10, 15)))
            self.kill()
            if enemy_list != []:
                player.m = player.m + 5
        if self.rect.colliderect(enemy8.rect):
            enemy8.rect.topleft = ((rn.randint(10, 690)), (rn.randint(-10, 15)))
            self.kill()
            if enemy_list != []:
                player.m = player.m + 5
        if self.rect.colliderect(enemy9.rect):
            enemy9.rect.topleft = ((rn.randint(10, 690)), (rn.randint(-10, 15)))
            self.kill()
            if enemy_list != []:
                player.m = player.m + 5
        if self.rect.colliderect(enemy10.rect):
            enemy10.rect.topleft = ((rn.randint(10, 690)), (rn.randint(-10, 15)))
            self.kill()
            if enemy_list != []:
                player.m = player.m + 5

class Enemy(pg.sprite.Sprite):

    def __init__(self, png):
        pg.sprite.Sprite.__init__(self)
        self.enemy_count = 10
        self.image = pg.image.load(png).convert_alpha()
        self.image = pg.transform.scale(self.image, (40, 40))
        self.rect = self.image.get_rect()
        self.rect.topleft = ((rn.randint(20, 690)), 0)
        self.sp = 4
        
    def update(self):
        if player.m >= 100:
            self.sp = 6
        if player.m >= 300:
            self.sp = 8
        if player.m >= 500:
            self.sp = 10
        if player.m >= 750:
            self.sp = 15
        if self.rect.bottom < 510:
            self.rect.bottom += self.sp
        if self.rect.bottom >= 510:
            self.rect.x = rn.randint(20, 680)
            self.rect.y = 0
            player.health_remaining -= 1
            if player.health_remaining <= 0:
                enemy_group.remove(enemy_list)
        if self.rect.colliderect(player.rect):
            self.rect.x = rn.randint(20, 680)
            self.rect.y = 0
            player.health_remaining -= 1
            if player.health_remaining <= 0 and player.health_remaining >= -99:
                enemy_group.remove(enemy_list)
                game_over_sound.play()
        
    
space_group = pg.sprite.Group()
bullet_group = pg.sprite.Group()
enemy_group = pg.sprite.Group()

player = Ship(5)

space_group.add(player)

enemy = Enemy(resource_path('assets/blue_alien.png'))
enemy2 = Enemy(resource_path('assets/purple_alien.png'))
enemy3 = Enemy(resource_path('assets/blue_alien.png'))
enemy4 = Enemy(resource_path('assets/green_alien.png'))
enemy5 = Enemy(resource_path('assets/red_alien.png'))
enemy6 = Enemy(resource_path('assets/blue_alien.png'))
enemy7 = Enemy(resource_path('assets/green_alien.png'))
enemy8 = Enemy(resource_path('assets/red_alien.png'))
enemy9 = Enemy(resource_path('assets/purple_alien.png'))
enemy10 = Enemy(resource_path('assets/purple_alien.png'))
enemy_list = [enemy]

speed = int()

clock = pg.time.Clock()
FPS = 15

button = pg_gui.elements.UIButton(relative_rect=pg.Rect((280, 150), (160, 50)), text= "Play", manager= manager)
play_again = pg_gui.elements.UIButton(relative_rect=pg.Rect((270, 310), (160, 50)), text= "Play again", manager= manager)
close = pg_gui.elements.UIButton(relative_rect=pg.Rect((280, 270), (160, 50)), text= "Exit", manager= manager)
about = pg_gui.elements.UIButton(relative_rect=pg.Rect((280, 210), (160, 50)), text= "About", manager= manager)
back = pg_gui.elements.UIButton(relative_rect=pg.Rect((10, 10), (100, 20)), text= "Back", manager= manager)
language1_button = pg_gui.elements.UIButton(relative_rect=pg.Rect((520, 10), (60, 20)), text= "TM", manager= manager)
language2_button = pg_gui.elements.UIButton(relative_rect=pg.Rect((580, 10), (60, 20)), text= "EN", manager= manager)
language3_button = pg_gui.elements.UIButton(relative_rect=pg.Rect((640, 10), (60, 20)), text= "RU", manager= manager)

background = pg.image.load(resource_path('assets/background.png'))
background = pg.transform.scale(background, (700, 500))

money = pg.font.Font(None, 25)
money_table = money.render("Score: " +str(player.m), 0, (255, 255, 255))

def new_game():
    global enemy_list, player, basla, enemy_group, Enemy, money

    enemy_group.empty()
    bullet_group.empty()
    enemy.rect.topleft = ((rn.randint(20, 690)), 0)
    enemy2.rect.topleft = ((rn.randint(20, 690)), 0)
    enemy3.rect.topleft = ((rn.randint(20, 690)), 0)
    enemy4.rect.topleft = ((rn.randint(20, 690)), 0)
    enemy5.rect.topleft = ((rn.randint(20, 690)), 0)
    enemy6.rect.topleft = ((rn.randint(20, 690)), 0)
    enemy7.rect.topleft = ((rn.randint(20, 690)), 0)
    enemy8.rect.topleft = ((rn.randint(20, 690)), 0)
    enemy9.rect.topleft = ((rn.randint(20, 690)), 0)
    enemy10.rect.topleft = ((rn.randint(20, 690)), 0)

    if player.m >= 400:
        player.image = pg.image.load(resource_path('assets/player.png')).convert_alpha()
        player.image = pg.transform.scale(player.image, (150, 150))
        player.rect = player.image.get_rect()
        player.rect.top = 320
        player.speed = 19
    
    enemy.sp = 4
    enemy2.sp = 4
    enemy3.sp = 4
    enemy4.sp = 4
    enemy5.sp = 4
    enemy6.sp = 4
    enemy7.sp = 4
    enemy8.sp = 4
    enemy9.sp = 4
    enemy10.sp = 4

    enemy_list = [enemy]
    enemy_group.add(enemy_list)
    space_group.add(player)

    money = pg.font.Font(None, 25)

    player.health_remaining = 5
    player.m = 0

enemy_group.add(enemy_list)


def about_game(language):

    button.hide()
    play_again.hide()
    close.hide()

    white = (255, 255, 255)
    steel = pg.font.Font(None, 30)
    if language == 'language1':
        author = steel.render("Dörediji: Aly", 0, white)
        version = steel.render("Wersiýa: 1.0", 0, white)
        date = steel.render("Çykan wagty: 12.02.2026ý", 0, white)
        instruction = steel.render("A - saga hereket | D - çepe hereket | Boşluk(Probel) - atmak", 0, white)
    
    if language == 'language2':
        author = steel.render("Created by: Aly", 0, white)
        version = steel.render("Version: 1.0", 0, white)
        date = steel.render("Release date: 12.02.2026y", 0, white)
        instruction = steel.render("A - move to right | D - move to left | Space - shoot", 0, white)

    if language == 'language3':
        author = steel.render("Создатель: Aly", 0, white)
        version = steel.render("Версия: 1.0", 0, white)
        date = steel.render("Дата выпуска: 12.02.2026г", 0, white)
        instruction = steel.render("A - двигать вправо | D - двигать влево | Пробел - стрелять", 0, white)

    screen.blit(author, ((90, 100), (100, 20)))
    screen.blit(version, ((90, 150), (100, 20)))
    screen.blit(date, ((90, 200), (100, 20)))
    screen.blit(instruction, ((90, 250), (100, 20)))
    
run = True
start = False
language1 = False
language2 = True
language3 = False
play_again.hide()
back.hide()
ab = False


sound = pg.mixer.Sound(resource_path('assets/gun-gunshot-01.wav'))


health = pg.font.Font(None, (25))
health_table = health.render("Health: " +str(player.health_remaining), 0, (255, 255, 255))

x, y = 180, 200

while run:
    time_delta = clock.tick(60)/1000.0

    screen.fill((0, 0, 0))

    for event in pg.event.get():
        manager.process_events(event)

        if event.type == pg.QUIT:
            run = False

        if event.type == pg_gui.UI_BUTTON_PRESSED:
            if event.ui_element == button:
                button.hide()
                close.hide()
                about.hide()
                language1_button.hide()
                language2_button.hide()
                language3_button.hide()
                back.show()
                start = True
            if event.ui_element == play_again:
                play_again.hide()
                new_game()
                back.show()
                start = True
            if event.ui_element == close:
                run = False
            if event.ui_element == about:
                about.hide()
                back.show()
                ab = True
            if event.ui_element == back:
                play_again.hide()
                new_game()
                start = False
                ab = False
                screen.fill((0, 0, 0))
                button.show()
                about.show()
                close.show()
                language1_button.show()
                language2_button.show()
                language3_button.show()
                back.hide()
            if event.ui_element == language1_button:
                language1 = True
                language2 = False
                language3 = False
            if event.ui_element == language2_button:
                language1 = False
                language2 = True
                language3 = False
            if event.ui_element == language3_button:
                language1 = False
                language2 = False
                language3 = True
        if start and event.type == pg.KEYDOWN and player.health_remaining > 0:
            if event.key == pg.K_SPACE:
                sound.play()
                bullet = Bullet(player.rect.centerx, player.rect.top +40)
                bullet_group.add(bullet)
                if player.m >= 400:
                    bullet_l = Bullet(player.rect.x + 25, player.rect.top +50)
                    bullet_group.add(bullet_l)
                    bullet_r = Bullet(player.rect.x + 75, player.rect.top +50)
                    bullet_group.add(bullet_r)

    screen.blit(background, (0, 0))

    if language1:
        button.set_text("Oýna")
        play_again.set_text("Täze oýun")
        close.set_text("Çykyş")
        about.set_text("Hakynda")
        back.set_text("Yza")
        game_over = font.render("OÝUN GUTARDY", 0, (200,200,200))
        x = 150
        if start:
            money_table = money.render("Hasap: " +str(player.m), 0, (255, 255, 255))
            health_table = health.render("Saglyk: " +str(player.health_remaining), 0, (255, 255, 255))
        if ab:
            about_game('language1')

    if language2:
        button.set_text("Play")
        play_again.set_text("Play again")
        close.set_text("Exit")
        about.set_text("About")
        back.set_text("Back")
        x = 180
        game_over = font.render("GAME OVER", 0, (200,200,200))
        if start:
            money_table = money.render("Score: " +str(player.m), 0, (255, 255, 255))
            health_table = health.render("Health: " +str(player.health_remaining), 0, (255, 255, 255))
        if ab:
            about_game('language2')

    if language3:
        button.set_text("Играть")
        play_again.set_text("Новая игра")
        close.set_text("Выход")
        about.set_text("Об игре")
        back.set_text("Назад")
        x = 150
        game_over = font.render("ИГРА ОКОНЧЕНА", 0, (200,200,200))
        if start:
            money_table = money.render("Очко: " +str(player.m), 0, (255, 255, 255))
            health_table = health.render("Здоровья: " +str(player.health_remaining), 0, (255, 255, 255))
        if ab:
            about_game('language3')
 
    if start:

        if enemy.rect.bottom >= 60:
            enemy_list.append(enemy2)
        if enemy2.rect.bottom >= 60:
            enemy_list.append(enemy3) 
        if enemy3.rect.bottom >= 60:
            enemy_list.append(enemy4)
        if enemy4.rect.bottom >= 60:
            enemy_list.append(enemy5)
        if enemy5.rect.bottom >= 60:
            enemy_list.append(enemy6)
        if enemy6.rect.bottom >= 60:
            enemy_list.append(enemy7)
        if enemy7.rect.bottom >= 60:
            enemy_list.append(enemy8)
        if enemy8.rect.bottom >= 60:
            enemy_list.append(enemy9)
        if enemy9.rect.bottom >= 60:
            enemy_list.append(enemy10)


        bullet_group.update()
        bullet_group.draw(screen)

        space_group.update()
        space_group.draw(screen)

        enemy_group.update()
        enemy_group.draw(screen)

        screen.blit(money_table, ((20, 470), (20, 7)) )
        screen.blit(health_table, ((20, 450), (15, 7)))

        enemy_group.add(enemy_list)

        if player.health_remaining <= 0:
            enemy_group.remove(enemy_list)
            bullet_group.empty()
            space_group.empty()
            screen.fill((0, 0, 0))
            screen.blit(background, (0, 0, 700, 500))
            screen.blit(game_over, (x ,y , 60, 7))
            money = pg.font.Font(None, (40))
            screen.blit(money_table, ((270, 270), (20, 7)))
            play_again.show()

        

    manager.update(time_delta)
    manager.draw_ui(screen)
    pg.display.update()
    clock.tick(FPS)

pg.quit()