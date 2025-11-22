import pygame
import random
import sys

# 初始化
pygame.init()

# 顏色定義
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED   = (255, 0, 0)
BLACK = (0, 0, 0)

# 視窗大小
WIDTH = 600
HEIGHT = 400
CELL_SIZE = 20

# 建立視窗
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('貪吃蛇')

# 時間控制
clock = pygame.time.Clock()

# 初始蛇身與方向
snake = [(100, 100), (80, 100), (60, 100)]
direction = 'RIGHT'

# 食物位置
food = (
    random.randint(0, WIDTH // CELL_SIZE - 1) * CELL_SIZE,
    random.randint(0, HEIGHT // CELL_SIZE - 1) * CELL_SIZE
)

def draw_snake(snake):
    for segment in snake:
        pygame.draw.rect(screen, GREEN, pygame.Rect(segment[0], segment[1], CELL_SIZE, CELL_SIZE))

def draw_food(food):
    pygame.draw.rect(screen, RED, pygame.Rect(food[0], food[1], CELL_SIZE, CELL_SIZE))

def move_snake(snake, direction):
    x, y = snake[0]
    if direction == 'UP':
        y -= CELL_SIZE
    elif direction == 'DOWN':
        y += CELL_SIZE
    elif direction == 'LEFT':
        x -= CELL_SIZE
    elif direction == 'RIGHT':
        x += CELL_SIZE
    new_head = (x, y)
    snake.insert(0, new_head)
    return snake

def check_collision(snake):
    head = snake[0]
    # 撞牆
    if head[0] < 0 or head[0] >= WIDTH or head[1] < 0 or head[1] >= HEIGHT:
        return True
    # 撞自己
    if head in snake[1:]:
        return True
    return False

# 遊戲主迴圈
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            break
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and direction != 'DOWN':
                direction = 'UP'
            elif event.key == pygame.K_DOWN and direction != 'UP':
                direction = 'DOWN'
            elif event.key == pygame.K_LEFT and direction != 'RIGHT':
                direction = 'LEFT'
            elif event.key == pygame.K_RIGHT and direction != 'LEFT':
                direction = 'RIGHT'

    if not running:
        break

    snake = move_snake(snake, direction)

    # 吃到食物
    if snake[0] == food:
        food = (
            random.randint(0, WIDTH // CELL_SIZE - 1) * CELL_SIZE,
            random.randint(0, HEIGHT // CELL_SIZE - 1) * CELL_SIZE
        )
    else:
        snake.pop()

    if check_collision(snake):
        running = False

    screen.fill(BLACK)
    draw_snake(snake)
    draw_food(food)
    pygame.display.update()
    clock.tick(10)

# 遊戲結束
pygame.quit()
print("遊戲結束！")
