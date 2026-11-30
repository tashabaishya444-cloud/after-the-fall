import pygame

print("After the Fall development environment is ready!")
print(pygame.version.ver)
import pygame
import sys

# Initialize Pygame
pygame.init()
screen = pygame.display.set_mode((800, 600))
background = pygame.image.load("C:/Users/Rashmita/OneDrive/Documents/assets/planet_background.png")
background = pygame.transform.scale(background, (800, 600))
astronaut = pygame.image.load("C:/Users/Rashmita/OneDrive/Documents/assets/astronaut.png").convert_alpha()
spaceship = pygame.image.load("C:/Users/Rashmita/OneDrive/Documents/assets/spaceship.png").convert_alpha()
spaceship = pygame.transform.scale(spaceship, (150, 120))
astronaut = pygame.transform.scale(astronaut, (70, 70))

# Set window title
pygame.display.set_caption("After the Fall")

# Game loop
running = True
player_x = 400
player_y = 100
clock = pygame.time.Clock()
crystals = [ pygame.Rect(635, 480, 30, 40), pygame.Rect(200, 400, 30, 40), pygame.Rect(350, 250, 30, 40),pygame.Rect(550, 150, 30, 40),
             pygame.Rect(100, 200, 30, 40)]
collected_crystals = [False] * 5
crystal_collected = False
crystal_count = 0
font = pygame.font.Font(None, 36)
spaceship_repaired = False
player_x = 400
player_y = 100
spaceship_y = 370
game_won = False
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.blit(background, (0, 0))
    screen.blit(spaceship, (630,spaceship_y))
    keys = pygame.key.get_pressed()
    if keys[pygame.K_RIGHT]and player_x <730:
        player_x += 1
    if keys[pygame.K_LEFT] and player_x > 0:
        player_x -= 1
    if keys[pygame.K_UP]and player_y > 0:
        player_y -= 1
    if keys[pygame.K_DOWN]and player_y<530:
        player_y += 1
    player_rect = pygame.Rect(player_x, player_y, 70, 70)
    spaceship_rect = pygame.Rect(630, 370, 150, 120)
    for i, crystal in enumerate(crystals):
       if player_rect.colliderect(crystal) and not collected_crystals[i]:
        collected_crystals[i] = True
        crystal_count += 1
       if crystal_count == 5 and player_rect.colliderect(spaceship_rect) and keys[pygame.K_SPACE]:
         spaceship_repaired = True
    for i, crystal in enumerate(crystals):
        if not collected_crystals[i]:
           x = crystal.x
           y = crystal.y
           pygame.draw.polygon(screen, (255, 30, 30), [(x + 15, y),(x + 30, y + 15),(x + 15, y + 40), (x, y + 15) ])
    if not game_won:
      screen.blit(astronaut, (player_x, player_y))
      text = font.render("CRYSTALS: " + str(crystal_count) + "/5", True, (255, 255, 255))
      screen.blit(text, (20, 20))
    if spaceship_repaired:
      spaceship_y -= 1
      repair_text = font.render("SPACESHIP REPAIRED!", True, (0, 255, 0))
      screen.blit(repair_text, (250, 550))
    if spaceship_y < -120:
      game_won = True
    elif crystal_count == 5:
      repair_text = font.render("PRESS SPACE TO REPAIR", True, (255, 255, 255))
      screen.blit(repair_text, (250, 550))
    clock.tick(60)
    if game_won:
      win_text = font.render("YOU ESCAPED THE PLANET!", True, (255, 255, 0))
      screen.blit(win_text, (200, 280))
    pygame.display.flip()


pygame.quit()
sys.exit()
