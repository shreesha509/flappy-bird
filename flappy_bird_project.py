import pygame
import random

# Initialize Pygame
pygame.init()
clock = pygame.time.Clock()

# Screen setup
WIDTH, HEIGHT = 500, 750
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird")

# Load images
BACKGROUND_IMAGE = pygame.image.load('background.jpg')
BIRD_IMAGE = pygame.transform.scale(pygame.image.load('bird1.png'), (50, 50))  # Resize if needed

# Bird settings
bird_x = 50
bird_y = 300
bird_y_velocity = 0
GRAVITY = 0.5
FLAP_STRENGTH = -8
BIRD_WIDTH = 50
BIRD_HEIGHT = 50

# Obstacle settings
OBSTACLE_WIDTH = 70
OBSTACLE_GAP = 200
OBSTACLE_COLOR = (211, 253, 117)
obstacle_x = WIDTH
obstacle_height = random.randint(150, 400)
OBSTACLE_SPEED = 3

# Score settings
score = 0
score_list = [0]
SCORE_FONT = pygame.font.Font('freesansbold.ttf', 32)

# Fonts
start_font = pygame.font.Font('freesansbold.ttf', 32)
game_over_font1 = pygame.font.Font('freesansbold.ttf', 64)
game_over_font2 = pygame.font.Font('freesansbold.ttf', 32)

# Display bird
def display_bird(x, y):
    SCREEN.blit(BIRD_IMAGE, (x, y))

# Display obstacle
def display_obstacle(x, height):
    pygame.draw.rect(SCREEN, OBSTACLE_COLOR, (x, 0, OBSTACLE_WIDTH, height))
    pygame.draw.rect(SCREEN, OBSTACLE_COLOR, (x, height + OBSTACLE_GAP, OBSTACLE_WIDTH, HEIGHT))

# Collision detection
def collision_detect(x, height, bird_y):
    if bird_x + BIRD_WIDTH > x and bird_x < x + OBSTACLE_WIDTH:
        if bird_y < height or bird_y + BIRD_HEIGHT > height + OBSTACLE_GAP:
            return True
    return False

# Display score
def display_score(score):
    text = SCORE_FONT.render(f"Score: {score}", True, (255, 255, 255))
    SCREEN.blit(text, (10, 10))

# Start screen
def show_start():
    text = start_font.render("PRESS SPACE TO START", True, (255, 255, 255))
    SCREEN.blit(text, (100, 350))
    pygame.display.update()

# Game over screen
def game_over_screen():
    max_score = max(score_list)
    SCREEN.blit(game_over_font1.render("GAME OVER", True, (255, 0, 0)), (70, 300))
    SCREEN.blit(game_over_font2.render(f"Score: {score}  Max: {max_score}", True, (255, 255, 255)), (90, 380))
    if score == max_score:
        SCREEN.blit(game_over_font2.render("NEW HIGH SCORE!", True, (255, 215, 0)), (120, 200))

# Reset game
def reset_game():
    global bird_y, bird_y_velocity, obstacle_x, obstacle_height, score, collision
    bird_y = 300
    bird_y_velocity = 0
    obstacle_x = WIDTH
    obstacle_height = random.randint(150, 400)
    score = 0
    collision = False

# Game state
running = True
waiting = True
collision = False

# Main loop
while running:
    clock.tick(60)  # 60 FPS cap
    SCREEN.blit(BACKGROUND_IMAGE, (0, 0))

    while waiting:
        SCREEN.blit(BACKGROUND_IMAGE, (0, 0))
        if collision:
            game_over_screen()
        show_start()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                waiting = False
                running = False
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                reset_game()
                waiting = False

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            bird_y_velocity = FLAP_STRENGTH

    # Update bird physics
    bird_y_velocity += GRAVITY
    bird_y += bird_y_velocity

    if bird_y <= 0:
        bird_y = 0
    if bird_y >= HEIGHT - BIRD_HEIGHT:
        bird_y = HEIGHT - BIRD_HEIGHT
        collision = True

    # Update obstacles
    obstacle_x -= OBSTACLE_SPEED

    if obstacle_x + OBSTACLE_WIDTH < 0:
        obstacle_x = WIDTH
        obstacle_height = random.randint(150, 400)
        score += 1

    # Check collision
    collision = collision_detect(obstacle_x, obstacle_height, bird_y)
    if collision:
        score_list.append(score)
        waiting = True

    # Draw everything
    display_obstacle(obstacle_x, obstacle_height)
    display_bird(bird_x, bird_y)
    display_score(score)
    pygame.display.update()

pygame.quit()
