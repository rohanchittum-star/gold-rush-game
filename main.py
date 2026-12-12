import pygame

pygame.init()

WIDTH = 1000
HEIGHT = 700

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Gold Rush")

clock = pygame.time.Clock()

# Game state
game_state = "title"

# Fonts
title_font = pygame.font.Font(None, 100)
button_font = pygame.font.Font(None, 40)

# Start button
start_button = pygame.Rect(0, 0, 300, 100)
start_button.center = (WIDTH // 2, HEIGHT // 2)

running = True

while running:

    # Events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            if start_button.collidepoint(event.pos):
                game_state = "character_select"

    # Title screen
    if game_state == "title":

        # Background
        screen.fill((30, 30, 30))

        # Title
        title = title_font.render("GOLD RUSH", True, (255, 215, 0))
        title_rect = title.get_rect()
        character1 = pygame.Rect(100, 200, 220, 350)
        character2 = pygame.Rect(400, 200, 220, 350)
        character3 = pygame.Rect(700, 200, 220, 350)
        title_rect.center = (WIDTH // 2, HEIGHT // 3)
        screen.blit(title, title_rect)

        # Button
        pygame.draw.rect(screen, (150, 100, 40), start_button)

        # Button text
        button_text = button_font.render(
            "START GAME",
            True,
            (255, 255, 255)
        )

        button_text_rect = button_text.get_rect()
        button_text_rect.center = start_button.center

        screen.blit(button_text, button_text_rect)
    if game_state == "character_select":
        screen.fill((30, 30, 30))
        character_title = title_font.render(
            "CHOOSE YOUR CHARACTER",
            True,
            (255, 215, 0)
        )
        pygame.draw.rect(screen, (100, 100, 100), character1)
        pygame.draw.rect(screen, (100, 100, 100), character2)
        pygame.draw.rect(screen, (100, 100, 100), character3)
        character_title_rect = character_title.get_rect()
        character_title_rect.center = (WIDTH // 2, 100)
        

        screen.blit(character_title, character_title_rect)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()