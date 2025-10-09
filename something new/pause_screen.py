import pygame as pg

pg.init()

theselected = 2
selectit = False

def paused(display):
    # Make sure the overlay uses per-pixel alpha
    overlay = pg.Surface(display.get_size(), pg.SRCALPHA).convert_alpha()
        
    # Fill with gray (RGBA)
    overlay.fill((128, 128, 128, 100))  # last number = transparency (0–255)
        
    # Draw overlay on top of current frame
    display.blit(overlay, (0, 0))

    big = pg.font.Font(None, 72)
    sub = pg.font.Font(None, 40)
    selected = pg.font.Font(None, 45)

    # Optional: text
    text = big.render("PAUSED", True, (255, 255, 255))
    rect = text.get_rect(center=(display.get_width() // 2, display.get_height() // 2 - 60))
    display.blit(text, rect)
        
    buttonrect1 = text.get_rect(center=(125, 500-125))
    continuebutton = sub.render("CONTINUE", True, (255, 255, 255))
    quitbutton = sub.render("QUIT", True, (255, 255, 255))
    quitbuttonrect = text.get_rect(center=(485, 500 - 125))

    isselected = text

    if theselected == 1:
        isselected = quitbutton
    elif theselected == 2:
        isselected = continuebutton

    if isselected == continuebutton:
        continuebutton = selected.render("CONTINUE", True, (0, 255, 0))
        quitbutton = sub.render("QUIT", True, (255, 255, 255))
    elif isselected == quitbutton:
        continuebutton = sub.render("CONTINUE", True, (255, 255, 255))
        quitbutton = selected.render("QUIT", True, (255, 0, 0))

    print(theselected)

    display.blit(continuebutton, buttonrect1)
    display.blit(quitbutton, quitbuttonrect)
