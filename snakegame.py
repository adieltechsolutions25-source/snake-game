import pygame
import random

pygame.init()

CELL = 30
COLS, ROWS = 20, 20
WIDTH = COLS * CELL
HEIGHT = ROWS * CELL
SIZE = CELL - 2
BG = (20, 24, 30)
GREEN = (80,200, 120)
RED = (230, 70, 70)
WHITE = (240, 240, 240)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake")
clock = pygame.time.Clock()
font = pygame.font.SysFont("arial", 28)

def random_food(snake):
    while True:
        x = random.randrange(COLS)
        y = random.randrange(ROWS)
        if (x, y) not in snake:
            return (x, y)



snake = [(10, 10),(9, 10), (8, 10)]
dx, dy = 1, 0
food = random_food(snake)
score = 0
running = True

while running:
    clock.tick(10)
    for event in pygame.event.get():
        if event in pygame.event.get():
            running = False
        elif event.type == pygame.KEYDOWN:
            key = event.key
            if key == pygame.K_UP and dy == 0:
                dx, dy = 0, -1
            elif key == pygame.K_DOWN and dy == 0:
                dx, dy = 0, 1
            elif key == pygame.K_LEFT and dx == 0:
                dx, dy = -1, 0
            elif key == pygame.K_RIGHT and dx == 0:
                dx, dy = 1, 0

    head =(snake[0][0] + dx, snake[0][1] + dy)
    x, y = head
    out = x < 0 or x >= COLS or y < 0 or y >= ROWS
    if out or head in snake:
        running = False
    snake.insert(0, head)
    if head == food:
        score += 1
        food = random_food(snake)
    else:
        snake.pop()

    screen.fill(BG)
    fx, fy = food
    rect = (fx * CELL, fy * CELL, CELL, CELL)
    pygame.draw.rect(screen, RED, rect)
    for x, y in snake:
        rect = (x * CELL, fy * CELL, SIZE, SIZE)
        pygame.draw.rect(screen, GREEN, rect)
    text = font.render(f"Score {score}", True, WHITE)
    screen.blit(text, (10, 8))
    pygame.display.flip()

pygame.quit()
print("Game over! Score", score)