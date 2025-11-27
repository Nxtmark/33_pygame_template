import pygame,sys
pygame.init()
s=pygame.display.set_mode((400,300))
while True:
    for e in pygame.event.get():
        if e.type==pygame.QUIT:
            pygame.quit()
            sys.exit()
    s.fill((0,0,0))
    pygame.display.flip()