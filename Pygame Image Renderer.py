import pygame 
 # Initailize pygame and screens dimensions
pygame.init()
SCREEN_WIDTH , SCREEN_HEIGHT = 500,500
# Initialize display surface and set Title
display_surface = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Adding image and Background Image")
#load and scale images Directly
background_image = pygame.transform.scale(
    pygame.image.load('Background.png').(),    
    (SCREEN_WIDTH, SCREEN_HEIGHT))
Ttt_image = pygame.transform.scale(
    pygame.image.load('Ttt.png').convert_alpha(), (200,200))
Ttt_rect = Ttt_image.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 30))
text = pygame.font.Font(None, 36).render("Hello World", True, pygame.Color('black'))
text_rect = text