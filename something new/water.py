import pygame as pg
import time
import pause_screen

pg.init()

fps = 120
clock = pg.time.Clock()

display = pg.display.set_mode((500, 500))
pg.display.set_caption("Water Test (W.I.P)")

waterphoto = pg.transform.scale(pg.image.load("C:/Users/youse/Desktop/Art (mabye some pictures)/water.png"), (600, 270))
gumball = pg.transform.scale(pg.image.load("C:/Users/youse/Desktop/Art (mabye some pictures)/yes.webp"), (50, 50)).convert_alpha()

class Player:
    def __init__(self):
        self.rect = pg.FRect(50, 50, 50, 50)
        self.velocity = 300
        self.xvelocity = 0
        self.canjump = True

    def update(self, theplatform, thewater):
        self.rect.x += self.xvelocity * dt
        self.rect.y += self.velocity * dt
        self.velocity += 950 * dt
        self.xvelocity /= 3 ** dt

        if pg.key.get_pressed()[pg.K_r]:
            self.rect = pg.FRect(50, 50, 50, 50)

        if pg.key.get_pressed()[pg.K_d]:
            self.xvelocity += 500 * dt

        if pg.key.get_pressed()[pg.K_a]:
            self.xvelocity -= 500 * dt

        if self.rect.colliderect(thewater):
                self.velocity -= 1800 * dt
                self.canjump = False

        if pg.key.get_pressed()[pg.K_SPACE] and self.canjump:
                self.velocity -= 60000 * dt
                self.canjump = False

        if pg.key.get_pressed()[pg.K_s]:
            self.velocity += 3000 * dt

        for platforms in theplatform:
            if self.rect.colliderect(platforms):
                self.velocity = 0
                self.rect.bottom = platforms.rect.top
                self.xvelocity /= 3 ** dt
                self.canjump = True

    def render(self):
        # pg.draw.rect(display, (255, 255, 255), self.rect)
        display.blit(gumball, self.rect)

class Platform:
    def __init__(self, position):
        self.rect = pg.FRect(position)

    def update(self):
        pass

    def render(self):
        pg.draw.rect(display, (50, 50, 50), self.rect)

class Water:
    def __init__(self):
        self.rect = pg.FRect(-5, 340, 600, 270)

    def update(self, player):
        if self.rect.colliderect(player):
            player.velocity -= 1200 * dt
            player.velocity /= 3 ** dt

    def render(self):
        display.blit(waterphoto , self.rect, special_flags=pg.BLEND_RGBA_ADD)

platforms = []

for _ in range(1):
    platforms.append(Platform((-5, 320, 270, 60)))

player = Player()
water = Water()

unpaused = True
run = True
willupdate = 1
while run:
    dt = clock.tick(fps) * 0.001
    pg.display.update()
    display.fill((0,0,0))

    pause_screen.selectit = False

    if pg.key.get_just_pressed()[pg.K_ESCAPE]:
        if unpaused == True:
            unpaused = False
        elif unpaused == False:
            unpaused = True

    for _ in range(willupdate):
        player.update(platforms, water)
        water.update(player)

    player.render()
    water.render()

    for platform in platforms:
        platform.render()

    if unpaused == True:
        willupdate = 1
    elif unpaused == False:
        willupdate = 0
        pause_screen.paused(display=display)

    if pg.key.get_just_pressed()[pg.K_RETURN] and unpaused == False:
        pause_screen.selectit = True

    if pg.key.get_just_pressed()[pg.K_d] and unpaused == False:
        pause_screen.theselected += 1
        if pause_screen.theselected > 2:
            pause_screen.theselected = 1
    
    if pause_screen.selectit == True and pause_screen.theselected == 2:
        unpaused = True
        pause_screen.selectit = False
    if pause_screen.selectit == True and pause_screen.theselected == 1:
        run = False

    for event in pg.event.get():
        if event.type == pg.QUIT:
            run = False