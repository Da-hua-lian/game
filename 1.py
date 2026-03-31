import pygame
import sys
from pygame.mouse import get_pos
pygame.init()
screen = pygame.display.set_mode((2000, 1250))
Fps_clock = pygame.time.Clock()
title=True
game_start=False
Insetting = False
pygame.display.set_caption("项目2")
black = (0, 0, 0)
white = (255, 255, 255)
purple = (128, 0, 128)
yellow = (255,255,0)
red = (255, 0, 0)
blue = (0, 255, 255)
green=(0,255,0)
gray=(192,192,192)
TRANSPARENT = (0, 0, 0, 0)
font = pygame.font.Font("color/Color-fiction - Messy.otf", 30)
game_early=True
chose=False
class Button(pygame.sprite.Sprite):
    down = 0
    text = " "

    def __init__(self, x, y, wide, high, color1, color2, Line_wide, Is_text, content):
        super().__init__()
        self.Is_text = Is_text
        self.wide = wide
        self.high = high
        self.x = x
        self.y = y
        self.Rect = pygame.Rect(x, y, wide, high)
        self.color1 = color1
        self.color2 = color2
        self.Line_wide = Line_wide
        self.content=content
    def display(self, is_picture, PNG,font_size):
        if is_picture:
            pic=pygame.image.load(PNG)
            pic=pygame.transform.scale(pic, (self.wide, self.high))
            screen.blit(pic,(self.x,self.y))
        elif self.down == 0:
            if self.Is_text:
                font=pygame.font.Font("color/Color-fiction - Messy.otf",font_size)
                self.text = font.render(self.content, True, self.color1)
                screen.blit(self.text, (self.x, self.y))

    def fell_down(self):
        if self.Rect.collidepoint(get_pos()):
            if self.Is_text:
                self.text=font.render(self.content,0,self.color2)
                screen.blit(self.text, (self.x, self.y))
            self.down = 1

    def fell_up(self):
        if self.Is_text:
            self.text = font.render(self.content, True, self.color1)
            screen.blit(self.text, (self.x, self.y))
        if self.Rect.collidepoint(get_pos()) and self.down == 1:
            self.down = 0
            return True
        else:
            return False
def check_collision(sprite1,sprite2):
    sprite1_mask=pygame.mask.from_surface(sprite1.image)
    sprite2_mask=pygame.mask.from_surface(sprite2.image)
    overlap=sprite1_mask.overlap(sprite2_mask,(sprite2.rect.x - sprite1.rect.x,sprite2.rect.y - sprite1.rect.y))
    if overlap:
        print("打中了")
        return True
    print("没打中")
    return False
class player1(pygame.sprite.Sprite):
    Hp=100
    the_state = 0
    image = None
    rate = 60
    wide = 480
    high = 480
    run_frame = 0
    stand_frame = 0
    light_atk_frame=0
    jump_frame=18
    strong_atk_frame=0
    shoot_frame=0
    be_hurt_frame=0
    turn_frame=0
    last_frame = None
    first_frame = None
    stand_slow = 0
    slow_turn=0
    num2 = 0
    num3=0
    num4=0
    num5=0
    num6=0
    num7=0
    num8=0
    face=1
    be_hurt=False
    turning=False
    speed_X=0
    speed_y=0
    Jump=False
    def __init__(self,x,y):
        super().__init__()

        self.all_image = pygame.image.load("img/all2.png").convert_alpha()
        self.run_right_image = pygame.image.load("img/run2.png").convert_alpha()
        self.stand_image = pygame.image.load("img/stand2.png").convert_alpha()
        self.atk_image=pygame.image.load("img/atk.png").convert_alpha()
        self.turn_image=pygame.image.load("img/turn.png").convert_alpha()
        self.be_hurt_image=pygame.image.load("img/behurt.png").convert_alpha()
        self.wide = self.all_image.get_width() // 12
        self.high = self.all_image.get_height() // 11
        self.image = self.all_image.subsurface((0, 0, self.wide, self.high))
        self.image=self.image.subsurface(self.wide//2,self.high//2,self.wide//10,self.high//4)
        self.image = pygame.transform.scale(self.image, (480, 480))
        self.rect = self.image.get_rect()
        self.rect.center=(x,y)
        self.counter = 0
        self.Arrow_group = pygame.sprite.Group()
    def resetting(self,n):
        if not n==1 and not n==2:
            self.run_frame = 23
        if not n==0:
            self.stand_frame=0
        if not n==3:
            self.light_atk_frame = 0
        if not n==5:
            self.jump_frame = 18
        if not n==6:
            self. strong_atk_frame = 0
        if not n==7:
            self.shoot_frame = 0
    def move(self):
        for wall in walls:
            if self.rect.centery+100>wall.rect.y and self.rect.centery<wall.rect.bottom and wall.rect.x<=player.rect.centerx<=wall.rect.x+wall.wide:
                if self.speed_y>0:
                    self.speed_y=0
                self.rect.centery=wall.rect.y-100
        self.rect.x+=self.speed_X
        self.rect.y+=self.speed_y
        self.speed_X=0
        self.speed_y+=1
    def update(self):
        self.resetting(self.the_state)
        if self.be_hurt:#受击
            self.resetting(-1)
            self.the_state=0
            if self.face!=enemy01.face:
                self.first_frame=0
                self.last_frame=4
                self.wide = self.all_image.get_width() // 12
                self.high = self.all_image.get_height() // 11
                frame_x=(self.be_hurt_frame+1)*self.wide
                frame_y=self.high*10
                self.image = self.all_image.subsurface((frame_x, frame_y, self.wide, self.high))
                self.image = pygame.transform.scale(self.image, (480, 480))
                if self.face == -1:
                    screen.blit(self.image, self.rect)
                if self.face == 1:
                    self.image = pygame.transform.flip(self.image, True, False)
                    screen.blit(self.image, self.rect)
                self.num8+=1
                if self.num8==6:
                    self.num8=0
                    self.be_hurt_frame+=1
                    self.Hp-=1
                if self.be_hurt_frame>self.last_frame:
                    self.be_hurt_frame=self.first_frame
                    self.be_hurt=False
            if self.face==enemy01.face:
                self.last_frame = 6
                self.first_frame = 0
                self.wide= self.be_hurt_image.get_width() // 7
                self.high=self.be_hurt_image.get_height()
                frame_x= self.be_hurt_frame * self.wide
                frame_y=0
                self.image=self.be_hurt_image.subsurface((frame_x, frame_y, self.wide, self.high))
                self.image=pygame.transform.scale(self.image,(300,300))
                if self.face==-1:
                    self.image=pygame.transform.flip(self.image,True,False)
                change1 = 140
                change2 = 120
                if self.face == 1:
                    self.rect.x += change1
                    self.rect.y += change2
                    screen.blit(self.image, self.rect)
                    self.rect.x -= change1
                    self.rect.y -= change2
                if self.face == -1:
                    self.rect.x += 45
                    self.rect.y += change2
                    screen.blit(self.image, self.rect)
                    self.rect.x -= 45
                    self.rect.y -= change2
                self.num8+=1
                if self.num8==6:
                    self.num8=0
                    self.be_hurt_frame+=1
                    self.Hp-=1
                if self.be_hurt_frame>self.last_frame:
                    self.be_hurt_frame=self.first_frame
                    self.be_hurt=False
        elif self.the_state == 0:#闲置
            self.first_frame = 0
            self.last_frame = 17
            self.wide=self.stand_image.get_width()//18
            self.high=self.stand_image.get_height()
            frame_x = self.stand_frame * self.wide
            frame_y = 0
            self.image = self.stand_image.subsurface((frame_x, frame_y, self.wide,self.high))
            if self.face == 1:
                self.image = pygame.transform.scale(self.image, (300, 300))
            if self.face == -1:
                self.image = pygame.transform.flip(self.image, True, False)
                self.image = pygame.transform.scale(self.image, (300, 300))
            change1=140
            change2=120
            if self.face==1:

                self.rect.x+=change1
                self.rect.y+=change2
                screen.blit(self.image, self.rect)
                self.rect.x -= change1
                self.rect.y -= change2
            if self.face==-1:
                self.rect.x += 45
                self.rect.y += change2
                screen.blit(self.image, self.rect)
                self.rect.x -= 45
                self.rect.y -= change2
            self.stand_slow += 1
            if self.stand_slow == 5:
                self.stand_slow = 0
                self.stand_frame += 1
            if self.stand_frame > self.last_frame:
                self.stand_frame = self.first_frame
        elif self.the_state==3:#攻击
            self.last_frame = 23
            self.first_frame = 0
            self.wide = self.all_image.get_width() // 12
            self.high = self.all_image.get_height()//11
            if self.light_atk_frame<=3:
                frame_x= (8 + self.light_atk_frame) * self.wide
                frame_y=4*self.high
            elif self.light_atk_frame<=15:
                frame_x= (self.light_atk_frame - 4) * self.wide
                frame_y=5*self.high
            else:
                frame_x= (self.light_atk_frame - 16) * self.wide
                frame_y=6*self.high
            self.image = self.all_image.subsurface((frame_x, frame_y, self.wide, self.high))
            if self.face==-1:
                self.image = pygame.transform.scale(self.image, (480, 480))
            if self.face==1:
                self.image = pygame.transform.flip(self.image, True, False)
                self.image = pygame.transform.scale(self.image, (480, 480))
            screen.blit(self.image, self.rect)
            self.num4 += 1
            if self.num4 == 2:
                self.num4 = 0
                if self.light_atk_frame==3 or 4 or 9 or 10 or 16 or 17:
                    for enemy in all_enemy:
                        if check_collision(player,enemy):
                            enemy.be_atk=True
                            enemy.Hp-=1
                self.light_atk_frame += 1
                if self.face==-1:
                  self.speed_X=- 3
                if self.face==1:
                  self.speed_X=3
            if self.light_atk_frame > self.last_frame:
                self.light_atk_frame = self.first_frame
                self.the_state=0
        elif self.the_state==5:# 跳跃
            self.last_frame = 1
            self.first_frame = 18
            self.wide = self.all_image.get_width() // 12
            self.high = self.all_image.get_height() // 11
            if self.jump_frame >= 15:
                frame_x = (self.jump_frame - 15) * self.wide
                frame_y = 4 * self.high
            elif self.jump_frame >= 3:
                frame_x = (self.jump_frame - 3) * self.wide
                frame_y = 3 * self.high
            else:
                frame_x = (self.jump_frame + 9) * self.wide
                frame_y = 2 * self.high
            self.image = self.all_image.subsurface((frame_x, frame_y, self.wide, self.high))
            if self.face == -1:
                self.image = pygame.transform.scale(self.image, (480, 480))
            if self.face == 1:
                self.image = pygame.transform.flip(self.image, True, False)
                self.image = pygame.transform.scale(self.image, (480, 480))
            screen.blit(self.image, self.rect)
            self.num5 += 1
            if self.num5 == 3:
                self.num5 = 0
                self.jump_frame -= 1
            if self.jump_frame < self.last_frame:
                self.jump_frame = self.first_frame
                self.the_state = 0
        elif self.the_state == 6:  # 重攻击
            self.last_frame =39
            self.first_frame =0
            self.wide = self.all_image.get_width() // 12
            self.high = self.all_image.get_height() // 11
            if self.    strong_atk_frame <=3:
                frame_x = (self.strong_atk_frame+8) * self.wide
                frame_y = 6 * self.high
            elif self.    strong_atk_frame <=15:
                frame_x = (self. strong_atk_frame-4 ) * self.wide
                frame_y = 7 * self.high
            elif self.strong_atk_frame<=27:
                frame_x = (self.strong_atk_frame-16 ) * self.wide
                frame_y = 8 * self.high
            else:
                frame_x=(self.strong_atk_frame-28)*self.wide
                frame_y=9*self.high
            self.image = self.all_image.subsurface((frame_x, frame_y, self.wide, self.high))
            if self.face == -1:
                self.image = pygame.transform.scale(self.image, (480, 480))
            if self.face == 1:
                self.image = pygame.transform.flip(self.image, True, False)
                self.image = pygame.transform.scale(self.image, (480, 480))
            screen.blit(self.image, self.rect)
            self.num6 += 1
            if self.num6 == 3:
                self.num6 = 0
                self. strong_atk_frame += 1
            if self.strong_atk_frame==2 or self.strong_atk_frame==3:
                if self.face == -1:
                    self.speed_X = -3
                if self.face == 1:
                    self.speed_X= 3
                for enemy in all_enemy:
                    if check_collision(player, enemy):
                        enemy.be_atk = True
                        enemy.Hp -= 3
            if self.strong_atk_frame==16 or self.strong_atk_frame==17:
                if self.face == -1:
                    self.speed_X  =- 5
                if self.face == 1:
                    self.speed_X  = 5
                for enemy in all_enemy:
                    if check_collision(player, enemy):
                        enemy.be_atk = True
                        enemy.Hp -= 4
            if self.strong_atk_frame==32 or self.strong_atk_frame==33:
                if self.face == -1:
                    self.speed_X =- 8
                if self.face == 1:
                    self.speed_X= 8
                for enemy in all_enemy:
                    if check_collision(player, enemy):
                        enemy.be_atk = True
                        enemy.Hp -= 5
            if self.strong_atk_frame > self.last_frame:
                self.strong_atk_frame = self.first_frame
                self.the_state = 0
        elif self.the_state==7:#射箭
            self.last_frame = 8
            self.first_frame = 0
            self.wide = self.all_image.get_width() //12
            self.high = self.all_image.get_height()//11
            frame_x=(self.shoot_frame+1)*self.wide
            frame_y=2*self.high
            self.image = self.all_image.subsurface((frame_x, frame_y, self.wide, self.high))
            if self.face == -1:
                self.image = pygame.transform.scale(self.image, (480, 480))
            if self.face == 1:
                self.image = pygame.transform.flip(self.image, True, False)
                self.image = pygame.transform.scale(self.image, (480, 480))
            screen.blit(self.image, self.rect)
            self.num7 += 1
            if self.num7 == 3:
                self.num7 = 0
                self.shoot_frame+=1
            if  self.shoot_frame == 9 :
                if self.face == -1:
                    self.speed_X = 15
                if self.face == 1:
                    self.speed_X = -15
            if self.shoot_frame >=7:
                a=arrow(self.rect.x+240,self.rect.y+280,self.shoot_frame-3,self.face,12-self.shoot_frame)
                b=arrow(self.rect.x+240-self.face*10,self.rect.y+280, self.shoot_frame- 2, self.face,11-self.shoot_frame)
                c = arrow(self.rect.x +240-self.face*20, self.rect.y + 280, self.shoot_frame-1, self.face, 10 - self.shoot_frame)
                self.Arrow_group.add(a)
                self.Arrow_group.add(b)
                self.Arrow_group.add(c)
            if self.shoot_frame > self.last_frame:
                self.shoot_frame = self.first_frame
                self.the_state = 0
        elif self.turning:
            self.first_frame=0
            self.last_frame=5
            self.wide=self.turn_image.get_width()//5
            self.high=self.turn_image.get_height()
            frame_x=self.turn_frame*self.wide
            frame_y=0
            self.image=self.turn_image.subsurface((frame_x,frame_y,self.wide,self.high))
            self.image=pygame.transform.scale(self.image,(480,480))
            if self.face==-1:
                screen.blit(self.image,self.rect)
            if self.face==1:
                self.image=pygame.transform.flip(self.image,True,False)
                screen.blit(self.image, self.rect)
            self.slow_turn+=1
            if self.slow_turn==6:
                self.slow_turn=0
                self.turn_frame+=1
            if self.turn_frame>self.last_frame:
                self.turn_frame=self.first_frame
                self.turning=False
        elif self.the_state==1 or self.the_state==2:#行走
            self.last_frame = 23
            self.first_frame = 0
            if self.the_state==1:
                self.face=-1
                self.speed_X=-10
                self.wide = self.all_image.get_width()//12
                self.high = self.all_image.get_height()//11
                if self.run_frame>11:
                    frame_x = (self.run_frame - 12) * self.wide
                    frame_y =self.high
                else:
                    frame_x = self.run_frame * self.wide
                    frame_y = 0
                self.image = self.all_image.subsurface((frame_x, frame_y,self.wide,self.high))
                self.image = pygame.transform.scale(self.image, (480, 480))
                screen.blit(self.image, self.rect)
            if self.the_state==2:
                    self.face=1
                    self.speed_X = 10
                    self.wide = self.all_image.get_width() // 12
                    self.high = self.all_image.get_height() // 11
                    if self.run_frame > 11:
                        frame_x = (self.run_frame - 12) * self.wide
                    else:
                        frame_x = self.run_frame * self.wide
                    if self.run_frame <= 11:
                        frame_y = 0
                    else:
                        frame_y = self.high
                    self.image = self.all_image.subsurface((frame_x, frame_y, self.wide, self.high))
                    self.image=pygame.transform.flip(self.image, True, False)
                    self.image=pygame.transform.scale(self.image, (480,480))
                    screen.blit(self.image, self.rect)
            self.num2 += 1
            if self.num2 == 3:
                self.num2 = 0
                self.run_frame+= 1

            if self.run_frame > self.last_frame:
                self.run_frame = self.first_frame
class player2(pygame.sprite.Sprite):
    the_state=0
    face=1
    speed_X=0
    speed_y=0
    be_hurt=False
    Jump=False
    start_time=None
    time=False
    check=None
    dashing=False
    first_frame=0
    last_frame=0
    run_frame=0
    stand_frame=0
    dash_frame=0
    light_atk_frame = 0
    hit_frame=0
    death_frame=0
    jump_frame=0
    fall_frame=0
    slow_run=0
    slow_atk=0
    slow_stand=0
    slow_dash=0
    slow_hit=0
    slow_jump=0
    slow_fall=0
    slow_death=0
    Hp=100
    Arrow_group=pygame.sprite.Group()
    def __init__(self,x,y):
        super().__init__()
        self.Run_image=pygame.image.load("img/player2/Run.png").convert_alpha()
        self.stand_image=pygame.image.load("img/player2/stand.png").convert_alpha()
        self.Fall_image=pygame.image.load("img/player2/Fall.png").convert_alpha()
        self.Attack_image=pygame.image.load("img/player2/5. Attack.png").convert_alpha()
        self.Jump_image=pygame.image.load("img/player2/3. Jump.png").convert_alpha()
        self.Dash_image=pygame.image.load("img/player2/6. Dash.png").convert_alpha()
        self.Hit_image=pygame.image.load("img/player2/7. Hit.png").convert_alpha()
        self.Death_image=pygame.image.load("img/player2/8. Death.png").convert_alpha()
        self.wide=48
        self.high=48
        self.image=self.Run_image.subsurface(0,0,self.wide,self.high)
        self.image = pygame.transform.scale(self.image, (200, 150))
        self.rect=self.image.get_rect()
        self.rect.centerx=x
        self.rect.centery=y
    def resetting(self,n):
        if not n==1 and not n==2:
            self.run_frame = 0
        if not n==0:
            self.stand_frame=0
        if not n==3:
            self.light_atk_frame = 0
        if not n==5:
            self.jump_frame =0
        if not n==7:
            self.dash_frame = 0
    def move(self):
        for wall in walls:
            if self.rect.centery+50>wall.rect.y and self.rect.centery<wall.rect.bottom and wall.rect.x<=player.rect.centerx<=wall.rect.x+wall.wide:
                if self.speed_y>0:
                    self.speed_y=0
                self.rect.centery=wall.rect.y-50
        self.rect.x+=self.speed_X
        self.rect.y+=self.speed_y
        self.speed_X=0
        self.speed_y+=1
    def update(self):
        self.resetting(self.the_state)
        if self.be_hurt:
            self.Hp-=1
            self.first_frame = 0
            self.last_frame = 3
            self.wide = 48
            frame_x = self.hit_frame * self.wide
            frame_y = 0
            self.image = self.Hit_image.subsurface(frame_x, frame_y, self.wide, self.high)
            self.image = pygame.transform.scale(self.image, (150, 130))
            if self.face== 1:
                screen.blit(self.image, self.rect)
            if self.face == -1:
                self.image = pygame.transform.flip(self.image, True, False)
                screen.blit(self.image, self.rect)
            self.slow_hit += 1
            if self.slow_hit == 6:
                self.slow_hit = 0
                self.hit_frame += 1
            if self.hit_frame > self.last_frame:
                self.hit_frame = self.first_frame
                self.be_hurt=False
        elif self.the_state==7 :
            self.dashing=True
            self.first_frame=0
            self.last_frame=3
            self.wide=self.Dash_image.get_width()//10
            frame_x = self.dash_frame * self.wide
            frame_y = 8
            self.image = self.Dash_image.subsurface(frame_x, frame_y, self.wide, self.high)
            self.image = pygame.transform.scale(self.image, (300, 140))
            if self.dash_frame==0 and self.slow_dash==0:
                if self.face==-1:
                     self.rect.x-=200
            if self.face==1:
                screen.blit(self.image, self.rect)
            if self.face ==-1:
                self.image = pygame.transform.flip(self.image, True, False)
                screen.blit(self.image, self.rect)
            self.slow_dash+=1

            if self.slow_dash == 3:
                self.slow_dash = 0
                if self.dash_frame==self.last_frame:
                    if self.face==1:
                        self.rect.x+=200
                self.dash_frame += 1
            if self.dash_frame > self.last_frame:
                self.dash_frame = self.first_frame
                self.the_state=0
        elif self.the_state==1 or self.the_state==2:
            self.first_frame=0
            self.last_frame=7
            self.wide=48
            frame_x=self.run_frame*self.wide
            frame_y=0
            self.image=self.Run_image.subsurface(frame_x,frame_y,self.wide,self.high)
            self.image=pygame.transform.scale(self.image,(150,130))
            if self.the_state==2:
                self.face=1
                self.speed_X=6
                screen.blit(self.image,self.rect)
            if self.the_state==1:
                self.face=-1
                self.speed_X = -6
                self.image=pygame.transform.flip(self.image,True,False)
                screen.blit(self.image, self.rect)
            self.slow_run+=1
            if self.slow_run==6:
                self.slow_run=0
                self.run_frame+=1
            if self.run_frame>self.last_frame:
                self.run_frame=self.first_frame
        elif self.the_state==0 :
            self.first_frame=0
            self.last_frame=11
            self.wide=48
            frame_x = self.stand_frame * self.wide
            frame_y = 0
            self.image = self.stand_image.subsurface(frame_x, frame_y, self.wide, self.high)
            self.image = pygame.transform.scale(self.image, (150, 130))
            if self.face==1:
                screen.blit(self.image, self.rect)
            if self.face ==-1:
                self.image = pygame.transform.flip(self.image, True, False)
                screen.blit(self.image, self.rect)
            self.slow_stand += 1
            if self.slow_stand == 6:
                self.slow_stand = 0
                self.stand_frame += 1
            if self.stand_frame > self.last_frame:
                self.stand_frame = self.first_frame
        elif self.the_state==3:#aaaaaaaaaaaaaatttttttttttttttttttkkkkkkkkkkkkkkkkkkkkk
            self.first_frame=0
            self.last_frame=14
            self.wide=self.Attack_image.get_width()//15
            self.high=48
            frame_x=self.light_atk_frame*self.wide
            frame_y=8
            self.image = self.Attack_image.subsurface(frame_x, frame_y, self.wide, self.high)
            self.image = pygame.transform.scale(self.image, (330, 150))
            self.rect.y-=20
            if self.face==1:
                screen.blit(self.image, self.rect)
            if self.face ==-1:
                self.rect.x-=200
                self.image = pygame.transform.flip(self.image, True, False)
                screen.blit(self.image, self.rect)
                self.rect.x+=200
            self.rect.y+=20
            self.slow_atk+=1
            if self.slow_atk==6:
                self.slow_atk = 0
                self.light_atk_frame += 1
            if self.light_atk_frame > 10:
                self.light_atk_frame = self.first_frame
                if self.face==1:
                    self.rect.x+=170
                if self.face==-1:
                    self.rect.x-=200
                self.the_state=0
                self.face=self.face*-1
        elif self.the_state==5:
            self.first_frame = 0
            self.last_frame = 3
            self.wide = self.Jump_image.get_width()//4
            frame_x = self.jump_frame * self.wide
            frame_y = 0
            self.image = self.Jump_image.subsurface(frame_x, frame_y, self.wide, self.high)
            self.image = pygame.transform.scale(self.image, (150, 130))
            if self.face == 1:
                screen.blit(self.image, self.rect)
            if self.face == -1:
                self.image = pygame.transform.flip(self.image, True, False)
                screen.blit(self.image, self.rect)
            self.slow_jump += 1
            if self.slow_jump == 6:
                self.slow_jump = 0
                self.jump_frame += 1
            if self.jump_frame > self.last_frame:
                self.jump_frame = self.first_frame
                self.the_state=0
class enemy1(pygame.sprite.Sprite):
    run_frame=0
    atk_frame=0
    stand_frame=0
    be_atk_frame=1
    death_frame=0
    frame_x=0
    frame_y=0
    first_frame=0
    last_frame=0
    slow_run=0
    slow_atk=0
    slow_stand=0
    slow_be_atk=0
    slow_death=0
    atk=False
    face=1
    atk_finish=False
    be_atk=False
    Hp=100
    speed_y = 0
    speed_X = 0
    def __init__(self, x, y):
        super().__init__()
        self.x=x
        self.y=y
        self.image = None
        self.all_image=pygame.image.load("img/enemy1.png").convert_alpha()
        self.wide=self.all_image.get_width()//23
        self.high=self.all_image.get_height()//5
        self.image = self.all_image.subsurface((self.frame_x, self.frame_y, self.wide, self.high))
        self.image = pygame.transform.scale(self.image, (480, 480))
        self.rect=self.image.get_rect()
        self.rect.center = (x, y)
    def move(self):
        for wall in walls:
            if self.rect.centery + 140 > wall.rect.y and self.rect.centery < wall.rect.bottom and wall.rect.x<=player.rect.centerx<=wall.rect.x+wall.wide:
                self.speed_y = 0
                self.rect.centery = wall.rect.y - 140
        self.rect.x+=self.speed_X
        self.rect.y+=self.speed_y
        self.speed_X=0
        self.speed_y+=1
    def update(self):
        if self.Hp<=0:
            self.first_frame=0
            self.last_frame = 22
            frame_x = self.death_frame* self.wide
            frame_y = 4 * self.high
            self.image = self.all_image.subsurface((frame_x, frame_y, self.wide, self.high))
            self.image = pygame.transform.scale(self.image, (480, 480))
            if self.face==1:
                screen.blit(self.image,self.rect)
            else:
                self.image = pygame.transform.flip(self.image, True, False)
                screen.blit(self.image, self.rect)
            self.slow_death += 1
            if self.slow_death == 6:
                self.slow_death = 0
                self.death_frame += 1
        elif self.be_atk:
            self.run_frame = 0
            self.atk_frame = 0
            self.stand_frame = 0
            self.first_frame=1
            self.last_frame=4
            frame_x=self.be_atk_frame*self.wide
            frame_y=3*self.high
            self.image = self.all_image.subsurface((frame_x, frame_y, self.wide, self.high))
            self.image = pygame.transform.scale(self.image, (480, 480))
            if self.face==1:
                screen.blit(self.image,self.rect)
            if self.face==-1:
                self.image=pygame.transform.flip(self.image,True,False)
                screen.blit(self.image, self.rect)
            self.slow_be_atk+=1
            if self.slow_be_atk==2:
                self.slow_be_atk=0
                self.be_atk_frame+=1
            if self.be_atk_frame>self.last_frame:
                self.be_atk_frame=self.first_frame
                self.be_atk=False
        elif self.rect.x-1000<=player.rect.x<=self.rect.x+1000:
            if self.rect.x+240<player.rect.x and self.atk==False:
                self.face=1
                self.speed_X=5
                self.first_frame=0
                self.last_frame=5
                self.frame_x=self.run_frame*self.wide
                self.frame_y=self.high
                self.image=self.all_image.subsurface((self.frame_x,self.frame_y,self.wide,self.high))
                self.image=pygame.transform.scale(self.image,(480,480))
                screen.blit(self.image,self.rect)
                self.slow_run+=1
                if self.slow_run==6:
                    self.run_frame += 1
                    self.slow_run=0
                if self.run_frame>self.last_frame:
                    self.run_frame=self.first_frame
            if player.rect.x<self.rect.x-240 and self.atk==False:
                self.face=-1
                self.speed_X=-5
                self.first_frame=0
                self.last_frame=5
                self.frame_x=self.run_frame*self.wide
                self.frame_y=self.high
                self.image=self.all_image.subsurface((self.frame_x,self.frame_y,self.wide,self.high))
                self.image=pygame.transform.scale(self.image,(480,480))
                self.image=pygame.transform.flip(self.image,True,False)
                screen.blit(self.image,self.rect)
                self.slow_run += 1
                if self.slow_run == 6:
                    self.run_frame += 1
                    self.slow_run = 0
                if self.run_frame>self.last_frame:
                    self.run_frame=self.first_frame
            if self.rect.x-240<=player.rect.x<=self.rect.x+240 or self.atk==True :#攻击
                self.atk=True
                self.first_frame = 0
                self.last_frame = 11
                self.frame_x = self.atk_frame * self.wide
                self.frame_y = self.high*2
                self.image = self.all_image.subsurface((self.frame_x, self.frame_y, self.wide, self.high))
                self.image = pygame.transform.scale(self.image, (480, 480))
                if self.atk_frame==0:
                    if player.rect.x>=self.rect.x:
                        screen.blit(self.image, self.rect)
                        self.face=1
                    else:
                        self.image = pygame.transform.flip(self.image, True, False)
                        screen.blit(self.image, self.rect)
                        self.face=-1
                elif self.face==1:
                    screen.blit(self.image,self.rect)
                elif self.face==-1:
                    self.image=pygame.transform.flip(self.image,True,False)
                    screen.blit(self.image,self.rect)
                self.slow_atk += 1
                if self.slow_atk == 9:
                    if self.atk_frame == 9 or self.atk_frame == 10:
                        if check_collision(player, enemy01):
                            player.be_hurt=True
                    self.atk_frame += 1
                    self.slow_atk = 0
                if self.atk_frame > self.last_frame:
                    self.atk_frame = self.first_frame
                    self.atk=False

        else:
            self.first_frame = 0
            self.last_frame = 8
            self.frame_x = self.stand_frame * self.wide
            self.frame_y = 0
            self.image = self.all_image.subsurface((self.frame_x, self.frame_y, self.wide, self.high))
            self.image = pygame.transform.scale(self.image, (480, 480))
            screen.blit(self.image, self.rect)
            self.slow_stand+=1
            if self.slow_stand==6:
                self.stand_frame+=1
                self.slow_stand=0
            if self.stand_frame>self.last_frame:
                self.stand_frame=self.first_frame
class wall(pygame.sprite.Sprite):
        def __init__(self, x, y,wide,high):
            super().__init__()
            self.all_image = pygame.image.load("img/enemy1.png").convert_alpha()
            self.wide = wide
            self.high = high
            self.rect=self.all_image.get_rect()
            self.rect.x=x
            self.rect.y=y
            self.rect.width=wide
            self.rect.height=high
class life(pygame.sprite.Sprite):
    def __init__(self, x, y,hp,high,num):
        super().__init__()
        self.hp=hp
        self.x=x
        self.y=y
        self.high=high
        self.num=num
        self.b=0
        self.state=1
        self.im1 = pygame.image.load("img/1.png").convert_alpha()
        self.im2 = pygame.image.load("img/2.jpg").convert_alpha()
        self.im3 = pygame.image.load("img/3.jpg").convert_alpha()
        self.im4 = pygame.image.load("img/4.jpg").convert_alpha()
        self.im5 = pygame.image.load("img/5.jpg").convert_alpha()
        self.im6 = pygame.image.load("img/6.jpg").convert_alpha()
        self.im7 = pygame.image.load("img/7.jpg").convert_alpha()
        self.image=self.im1
        self.rect =self.image.get_rect()
        self.im=[self.im1,self.im2,self.im3,self.im4,self.im5,self.im6,self.im7]
        self.a=0
    def update(self):
        self.rect.x=self.x
        self.rect.y=self.y
        self.image=self.im[self.a]
        if self.state==1:
            self.image = pygame.transform.scale(self.image, (48, 48))
            screen.blit(self.image, self.rect)
            if 90<self.hp<=100:
                pygame.draw.rect(screen, green, (self.x + 20, self.y - 20, 90* self.num, self.high))
                pygame.draw.rect(screen, gray, (self.x + 20+100*self.num, self.y - 20, (self.hp-90) * self.num, self.high))
            elif 90>=self.hp>=80:
                pygame.draw.rect(screen,green,(self.x+20,self.y-20,self.hp*self.num,self.high))
            elif 30<=self.hp<80:
                pygame.draw.rect(screen,yellow, (self.x + 20, self.y - 20, self.hp * self.num, self.high))
            else:
                pygame.draw.rect(screen,red, (self.x + 20, self.y - 20, self.hp * self.num, self.high))
class arrow(pygame.sprite.Sprite):
    g=0
    v=17
    def __init__(self, x,y,i,face,h):
        super().__init__()
        self.image=pygame.Surface([20,h])
        self.image.fill((255-(i*15),255-(i*15),255-(i*15)))
        self.rect=self.image.get_rect()
        self.rect.x=x
        self.rect.y=y
        self.face=face
    def update(self):
        self.rect.x+=self.v*self.face
enemy01=enemy1(1500,800)
HP_01=life(enemy01.x,enemy01.y,enemy01.Hp,10,2)
all_enemy=pygame.sprite.Group()
walls=pygame.sprite.Group()
ground=wall(0,1100,2000,100)
wall1=wall(1000,800,480,10)
all_enemy.add(enemy01)
walls.add(ground)
walls.add(wall1)
enemy_group=pygame.sprite.Group()
enemy_group.add(enemy01)
title_bg=Button(0,0,2000,1250,None,None,None,False,None)
Start_game = Button(900, 575, 200, 100,white, yellow, 0, True, "Start")
chose_1=Button(200,100,1000,1250,white,yellow,None,True,"character 1")
chose_2=Button(1000,100,1000,1250,white, yellow,None,True,"character 2")
Setting = Button(900, 775, 200, 100, white, yellow, 0, True, "Setting")
keys_pressed=pygame.key.get_pressed()
while True:
    keys_pressed = pygame.key.get_pressed()
    if keys_pressed[pygame.K_ESCAPE]:
        break
    if title:
        title_bg.display(True,"img/bg1.png",None)
        Start_game.display(False, None,30)
        Setting.display(False, None,30)
    if chose:
        title_bg.display(True, "img/bg1.png", None)
        chose_1.display(False,None,100)
        chose_2.display(False,None,100)
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            break
        if event.type == pygame.MOUSEBUTTONDOWN:
            if title :
                Start_game.fell_down()
                Setting.fell_down()
            if chose:
                chose_1.fell_down()
                chose_2.fell_down()
        if event.type == pygame.MOUSEBUTTONUP:
            if title :
                if Start_game.fell_up():
                    title = False
                    chose=True
                    Start_game.kill()
                    Setting.kill()
                    print("1")
                if Setting.fell_up():
                    Insetting = True
                    print("2")
            if chose:
                if chose_1.fell_up():
                    player=player1(200,100)
                    Hp_player=life(200,200,player.Hp,30,3)
                    chose=False
                    game_start=True
                    chose_1.kill()
                    chose_2.kill()
                    print("you chose player1")
                if chose_2.fell_up():
                    player=player2(200,100)
                    Hp_player=life(200,200,player.Hp,30,3)
                    chose=False
                    game_start=True
                    chose_1.kill()
                    chose_2.kill()
                    print("you chose player2")

    # if Insetting:
    #    text = font.render("abc", True, black)
    #   screen.blit(text, (900,575))
    if game_start:
        if game_early:
            game_early=False
            bg1=pygame.image.load("img/00016.png")
            bg1=pygame.transform.scale(bg1,(2000,1250))
        for wall in walls:
            if player.rect.centery + 100 > wall.rect.y and player.rect.centery < wall.rect.bottom and wall.rect.x <= player.rect.centerx <= wall.rect.x + wall.wide:
                player.Jump=True
                break
            else:
                player.Jump=False
        previous_keys = keys_pressed
        keys_pressed = pygame.key.get_pressed()
        if previous_keys[pygame.K_a] and  keys_pressed[pygame.K_d]:
            player.turing=True
        if previous_keys[pygame.K_d] and  keys_pressed[pygame.K_a]:
            player.turing=True
        if keys_pressed[pygame.K_a]:
                player.the_state=1
        if keys_pressed[pygame.K_d]:
                player.the_state=2
        if previous_keys[pygame.K_a] and not keys_pressed[pygame.K_a]:
            player.the_state=0
        if previous_keys[pygame.K_d] and not keys_pressed[pygame.K_d]:
            player.the_state=0
        if keys_pressed[pygame.K_j]:
            player.the_state=3
        if keys_pressed[pygame.K_v] and keys_pressed[pygame.K_v]:
            Hp_player.state=Hp_player.state*-1
            HP_01.state=HP_01.state*-1
        if keys_pressed[pygame.K_6] :
            Hp_player.a =6-1
        if keys_pressed[pygame.K_1] :
            Hp_player.a =1-1
        if keys_pressed[pygame.K_2] :
            Hp_player.a =2-1
        if keys_pressed[pygame.K_3] :
            Hp_player.a =3-1
        if keys_pressed[pygame.K_4] :
            Hp_player.a =4-1
        if keys_pressed[pygame.K_5] :
            Hp_player.a =5-1
        if keys_pressed[pygame.K_7] :
            Hp_player.a =7-1
        if keys_pressed[pygame.K_s] and player.Jump==False:
            player.the_state=0
        if keys_pressed[pygame.K_l] and player.Jump:
                player.speed_y=-20
                player.the_state=5
        if keys_pressed[pygame.K_u]:
            print("strong")
            player.the_state=6
        if keys_pressed[pygame.K_i]:
            print('shoot')
            player.the_state=7
        screen.blit(bg1,(0,0,2000,1250))
        player.update()
        player.move()
        enemy_group.update()
        enemy01.move()
        Hp_player.hp=player.Hp
        Hp_player.update()
        for wall in walls:
            pygame.draw.rect(screen, (255, 0, 0), wall.rect, 2)
        #pygame.draw.rect(screen, (0, 0, 255), player.rect, 2)
        #pygame.draw.rect(screen, (0, 0, 255), enemy01.rect, 2)
        if enemy01.death_frame>22:
           enemy01.kill()
        else:
            HP_01.x=enemy01.rect.x+100
            HP_01.y=enemy01.rect.y+150
            HP_01.hp=enemy01.Hp
            HP_01.update()
        if len(player.Arrow_group):
            player.Arrow_group.update()
            player.Arrow_group.draw(screen)
            collisions = pygame.sprite.groupcollide(player.Arrow_group, walls, False, False)
            if collisions:
                 player.Arrow_group.empty()
    pygame.display.flip()
    Fps_clock.tick(60)
pygame.quit()
sys.exit()