import pygame
import time
import random

pygame.font.init()

width, height = 1620, 900
win = pygame.display.set_mode((width, height))
pygame.display.set_caption("Neck Hurt Simulator")

backgroundImage = pygame.image.load("background.jpg")

playerWidth = 40
playerHeight = 60
playerSpeed = 5

starWidth = 10
starHeight = 20
starSpeed = 3

font = pygame.font.SysFont("comicsans", 30)

def draw(player, elapsedTime, stars):
    win.blit(backgroundImage, (0, 0))
    
    timeText = font.render(f"Time: {elapsedTime:.2f}", 1, (255, 255, 255))
    win.blit(timeText, (10, 10))
    
    pygame.draw.rect(win, (255, 0, 0), player)
    
    for star in stars:
        pygame.draw.rect(win, (255, 255, 255), star)
    
    pygame.display.update()

def main():
    run = True
    
    player = pygame.Rect(200, height - playerHeight, 
                         playerWidth, playerHeight)
    
    clock = pygame.time.Clock()
    
    startTime = time.time()
    elapsedTime = 0
    
    starAddIncrement = 2000
    starCount = 0
    
    stars = []
    hit = False
    
    while run:
        starCount += clock.tick(60)
        elapsedTime = time.time() - startTime
        
        if starCount > starAddIncrement:
            for i in range(5):
                starX = random.randint(0, width - starWidth)
                star = pygame.Rect(starX, -starHeight, starWidth, starHeight)
                stars.append(star)
            
            starAddIncrement = max(200, starAddIncrement - 50)
            starCount = 0
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                break
        
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and player.x - playerSpeed >= 0:
            player.x -= playerSpeed
        if keys[pygame.K_RIGHT] and player.x + playerSpeed + playerWidth <= width:
            player.x += playerSpeed
        if keys[pygame.K_UP] and player.y - playerSpeed >= 700:
            player.y -= playerSpeed
        if keys[pygame.K_DOWN] and player.y + playerSpeed + playerHeight <= height:
            player.y += playerSpeed
        
        for star in stars[:]:
            star.y += starSpeed
            if star.y > height:
                stars.remove(star)
            elif star.y + star.height >= player.y and star.colliderect(player):
                stars.remove(star)
                hit = True
                break
        
        if hit:
            lostText = font.render("You got hit! Time: {:.2f} seconds".format(elapsedTime), 1, (255, 255, 255))
            win.blit(lostText, (width/2 - lostText.get_width()/ 2, height/ 2 - lostText.get_height()/2))
            pygame.display.update()
            pygame.time.delay(4000)
            break
            
        draw(player, elapsedTime, stars)
    
    pygame.quit()
    
if __name__ == "__main__":
    main()