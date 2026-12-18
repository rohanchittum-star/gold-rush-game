import pygame

pygame.init()

#Screen Setup
Width = 1200
Height = 800

screen = pygame.display.set_mode((Width, Height))
pygame.display.set_caption("Gold Rush Game")
clock = pygame.time.Clock()
#Colors and Fonts
BACKGROUND = (30,30,30)
GOLD = (255,215,0)
BROWN = (150, 100, 40)
WHITE = (255, 255, 255)
GRAY = (100,100,100)
GREEN = (70,140,70)

title_font = pygame.font.Font(None, 140)
button_font = pygame.font.Font(None, 40)
character_font = pygame.font.Font(None, 35)
resource_font = pygame.font.Font(None, 36)

#characters(Class)

class Character:
    def __init__(self, name, x, y, mining, trading, stamina, description, money, food, supplies, gold):
        self.name = name
        self.mining = mining
        self.trading = trading
        self.stamina = stamina
        self.selected = False
        self.money = money
        self.food = food
        self.supplies = supplies
        self.gold = gold
        self.rect = pygame.Rect(x, y, 220,250)
        self.selected = False
    def draw(self, surface):
        if self.selected:
            color = GREEN
        else:
            color = GRAY
        pygame.draw.rect(surface, color, self.rect)
        name_text = character_font.render(self.name, True, WHITE)
        name_rect = name_text.get_rect()
        name_rect.center = (self.rect.centerx, self.rect.y + 30)
        surface.blit(name_text, name_rect)
        mining_text = character_font.render(f"Mining: {self.mining}", True, WHITE)
        trading_text = character_font.render(f"Trading: {self.trading}", True, WHITE)   
        stamina_text = character_font.render(f"Stamina: {self.stamina}", True, WHITE)
        surface.blit(mining_text, (self.rect.x + 15, self.rect.y +80))
        surface.blit(trading_text, (self.rect.x + 15, self.rect.y +120))
        surface.blit(stamina_text, (self.rect.x + 15, self.rect.y +160))
    
#Acutal Characters
characters = [
    Character("Character 1", 150, 220, 8,4,6, "A skilled miner with a knack for finding gold.", 100,15,12,0),
    Character("Character 2", 390, 220, 5, 9, 7, "A savvy trader who can turn a profit in any situation.", 250,20,8,0),
    Character("Character 3", 630, 220,6,5,9, "A mountain men with incredible experience in navigating the wilderness", 150,30, 18, 0)]
selected_character = None

#Button
start_button = pygame.Rect(0,0,300,100)
start_button.center = (Width//2, Height//2)
continue_button = pygame.Rect(0,0,300,100)
continue_button.center = (Width//2, 620)
begin_button = pygame.Rect(0,0,300,80)
begin_button.center = (Width//2, 680)

#States
game_state = "title"
running = True


#Current Game Loop
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type ==pygame.MOUSEBUTTONDOWN:
            if game_state == "title":
                if start_button.collidepoint(event.pos):
                    game_state = "character_select"
            elif game_state == "character_select":
                if game_state == "introduction":
                    if begin_button.collidepoint(event.pos):
                        game_state = "game"
                for character in characters:
                    if character.rect.collidepoint(event.pos):
                        selected_character = character
                        for c in characters:
                            c.selected = False
                        character.selected = True
                if continue_button.collidepoint(event.pos):
                    if selected_character is not None:
                        game_state = "introduction"
    #Title Screen
    if game_state == "title":
        screen.fill(BACKGROUND)
        title = title_font.render("Gold Rush Game", True, GOLD)
        title_rect = title.get_rect()
        title_rect.center = (Width//2, Height//3)
        screen.blit(title, title_rect)
        pygame.draw.rect(screen, BROWN, start_button)
        button_text = button_font.render("Start Game", True, WHITE)
        button_text_rect = button_text.get_rect()
        button_text_rect.center = start_button.center
        screen.blit(button_text, button_text_rect)
    elif game_state == "character_select":
        screen.fill(BACKGROUND)
        heading = title_font.render("Select Your Character", True, GOLD)
        heading_rect = heading.get_rect()
        heading_rect.center = (Width//2, 100)
        screen.blit(heading, heading_rect)
        for character in characters:
            character.draw(screen)
        if selected_character is not None:
            description_text = character_font.render(selected_character.description, True, WHITE)
            description_rect = description_text.get_rect()
            description_rect.center = (Width//2, 550)
            screen.blit(description_text, description_rect)
        pygame.draw.rect(screen, BROWN, continue_button)
        continue_text = button_font.render("Continue", True, WHITE)
        continue_rect = continue_text.get_rect()
        continue_rect.center = continue_button.center
        screen.blit(continue_text, continue_rect)
    elif game_state = "introduction":
        screen.fill(BACKGROUND)
        heading = title
    elif game_state == "game":
        screen.fill(BACKGROUND)
        heading = title_font.render("Your Journey Begins!", True, GOLD)
        heading_rect = heading.get_rect()
        heading_rect.center = (Width//2,150)
        money_text = resource_font.render(f"Money: ${selected_character.money}", True, WHITE)
        food_text = resource_font.render(f"Food: {selected_character.food}", True, WHITE)
        supplies_text = resource_font.render(f"Supplies: {selected_character.supplies}", True, WHITE)
        gold_text = resource_font.render(f"Gold: {selected_character.gold}", True, WHITE)
        screen.blit(money_text, (50, 50))
        screen.blit(food_text, (45, 85))
        screen.blit(supplies_text, (45, 120))
        screen.blit(gold_text, (40,130))
        screen.blit(heading, heading_rect)
        if selected_character is not None:
            character_text = button_font.render(f"Playing as: {selected_character.name}", True, WHITE)
            character_rect = character_text.get_rect()
            character_rect.center = (Width //2, 300)
            screen.blit(character_text, character_rect)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()