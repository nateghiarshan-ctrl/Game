import pygame
pygame.init()

WIDTH, HEIGHT = 500, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Moving Shapes")
clock = pygame.time.Clock()

WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
RED = (255, 0, 0)

# Circle variables
circle_x = 400
circle_y = 300
circle_radius = 30

# Square variables
square_x = 100
square_y = 100
square_size = 40

speed = 5
running = True

while running:
    clock.tick(60)
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
    keys = pygame.key.get_pressed()
    
    # Move circle with arrow keys
    if keys[pygame.K_LEFT]:
        circle_x -= speed
    if keys[pygame.K_RIGHT]:
        circle_x += speed
    if keys[pygame.K_UP]:
        circle_y -= speed
    if keys[pygame.K_DOWN]:
        circle_y += speed

    # Move square with W, A, S, D
    if keys[pygame.K_a]:
        square_x -= speed
    if keys[pygame.K_d]:
        square_x += speed
    if keys[pygame.K_w]:
        square_y -= speed
    if keys[pygame.K_s]:
        square_y += speed
    
    screen.fill(WHITE)
    
    # Draw shapes
    pygame.draw.circle(screen, BLUE, (circle_x, circle_y), circle_radius)
    pygame.draw.rect(screen, RED, (square_x, square_y, square_size, square_size))
    
    pygame.display.flip()
    
pygame.quit()
