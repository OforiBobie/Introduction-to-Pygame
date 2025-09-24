import pygame
#initialize pygame
pygame.init()
SCREEN_WIDTH,SCREEN_HEIGHT=500,500
screen=pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
#title
pygame.display.set_caption("My First Game")
#load the images
background_image=pygame.transform.scale(pygame.image.load("background.png"),(SCREEN_WIDTH,SCREEN_HEIGHT))
sprite_image=pygame.image.load("image.png")
sprite_image=pygame.transform.scale(sprite_image,(300,300))
#add the text
text=pygame.font.SysFont("Arial",30).render("Hello World",True,(225,225,225))
text_rectangle=text.get_rect(center=(SCREEN_WIDTH//2,30))
#main-loop controls the game
while True:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
            exit()
    #draw the background
    screen.blit(background_image,(0,0))
    #draw the sprite
    screen.blit(sprite_image,(SCREEN_WIDTH//2-25,SCREEN_HEIGHT//2-25))
    #draw the text
    screen.blit(text,text_rectangle)
    #update the display
    pygame.display.update()