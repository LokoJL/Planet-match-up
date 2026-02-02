import pygame
pygame.init()

screen=pygame.display.set_mode((600,600))
white=(255,255,255)
screen.fill(white)

pygame.display.update()

subway_surfer=pygame.image.load("/Users/apple/Desktop/python 2/Mathc up/images/Screenshot 2026-02-02 at 18.07.18.png")
ludo=pygame.image.load("/Users/apple/Desktop/python 2/Mathc up/images/Screenshot 2026-02-02 at 18.07.23.png")
temple_run=pygame.image.load("/Users/apple/Desktop/python 2/Mathc up/images/Screenshot 2026-02-02 at 18.07.34.png")
candy_crush=pygame.image.load("/Users/apple/Desktop/python 2/Mathc up/images/Screenshot 2026-02-02 at 18.07.38.png")

screen.blit(subway_surfer,(150,25))
screen.blit(temple_run,(150,150))
screen.blit(candy_crush,(150,300))
screen.blit(ludo,(150,450))

font=pygame.sysfont.SysFont("Arial",36)

text1=font.render("Earth",True,(0,0,0))
text2=font.render("Jupiter",True,(0,0,0))
text3=font.render("Saturn",True,(0,0,0))
text4=font.render("Venus",True,(0,0,0))

screen.blit(text1,(350,100))
screen.blit(text2,(350,200))
screen.blit(text3,(350,300))
screen.blit(text4,(350,400))

pygame.display.update()


while True:
    event=pygame.event.poll()
    if event.type==pygame.MOUSEBUTTONDOWN:
        pos=pygame.mouse.get_pos()
        pygame.draw.circle(screen,(255,0,0),(pos),20,0)
        pygame.display.update()

    elif event.type==pygame.MOUSEBUTTONUP:
        pos2=pygame.mouse.get_pos()
        pygame.draw.line(screen,(0,0,0),(pos),(pos2),6)
        pygame.draw.circle(screen,(255,0,0),(pos2),20,0)
        pygame.display.update()
    







