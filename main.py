import pygame
import sys

from GameObject import GameObject

pygame.init()

WIDTH = 1000
HEIGHT = 1000
screen = pygame.display.set_mode((WIDTH, HEIGHT))

playerX = 100.0
playerY = 100.0
playerWidth = 50
playerHeight = 50

velX = 0.0
velY = 0.0
accel = 1
friction = 0.85
maxSpeed = 30
gravityAcc = 1.5
maxGrav = 30
jumpSpeed = 20
isJumping = False
canStartDoubleJumping = False
isDoubleJumping = False
hittingWall = False
wallJumpXSpeed = -30
wallDir = False

groundY = HEIGHT

clock = pygame.time.Clock()
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # INPUTS
    keys = pygame.key.get_pressed()

    if keys[pygame.K_a]: velX -= accel

    if keys[pygame.K_a] or keys[pygame.K_d] and hittingWall and not groundY == playerY + playerHeight:
        maxGrav = 10

    if not hittingWall:
        maxGrav = 30

    if keys[pygame.K_d]: velX += accel

    if keys[pygame.K_SPACE] and not isJumping:
        velY -= jumpSpeed + maxGrav
        isJumping = True

    if isJumping and not keys[pygame.K_SPACE]:
        canStartDoubleJumping = True

    if keys[pygame.K_SPACE] and isJumping and not isDoubleJumping and canStartDoubleJumping:
        velY -= jumpSpeed + maxGrav
        isDoubleJumping = True
        canStartDoubleJumping = False

    if keys[pygame.K_SPACE] and hittingWall:
        velX = 30 * wallDir  # launch away from the wall
        velY = -(jumpSpeed + maxGrav)
        isJumping = True
        isDoubleJumping = False

    if playerY + playerHeight == groundY:
        isJumping = False
        isDoubleJumping = False

    # Physics and Movement and Constraints
    velX *= friction

    if velX > maxSpeed: velX = maxSpeed
    if velX < -maxSpeed: velX = -maxSpeed
    if velY > maxSpeed: velY = maxSpeed
    if velY < -maxSpeed: velY = -maxSpeed

    playerX += velX
    playerY += velY

    velY += gravityAcc
    if velY > maxGrav: velY = maxGrav

    playerX = max(0, min(playerX, WIDTH - playerWidth))
    playerY = min(playerY, HEIGHT - playerHeight)

    # Draw the stuff
    screen.fill((255, 255, 255))
    player = pygame.Rect(int(playerX), int(playerY), playerWidth, playerHeight)
    pygame.draw.rect(screen, (255, 0, 0), player)

    objects = [
        GameObject(100, 0, 100, HEIGHT, (0, 255, 0)),
        # GameObject(400, HEIGHT - 300, 200, 100, (0, 200, 255)),
        GameObject(700, 0, 150, HEIGHT, (255, 255, 0))
    ]

    # Draw and check collision with all objects
    hittingWall = False
    wallDir = 0
    groundY = HEIGHT

    for obj in objects:
        obj.draw(screen)
        playerX, playerY, velX, velY, hitWall, gY, wallSide = obj.check_collision(
            pygame.Rect(int(playerX), int(playerY), playerWidth, playerHeight),
            velX, velY, HEIGHT
        )
        if hitWall:
            hittingWall = True
            wallDir = wallSide  # -1 for left wall, +1 for right wall
        if gY < groundY:
            groundY = gY

    pygame.display.flip()

    clock.tick(60)

pygame.quit()
sys.exit()



