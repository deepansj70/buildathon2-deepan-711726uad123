
import pygame
import random

# ==========================================
# INITIALIZE PYGAME
# ==========================================

pygame.init()

WIDTH, HEIGHT = 800, 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Catch the Ball")

clock = pygame.time.Clock()


# ==========================================
# COLORS
# ==========================================

BACKGROUND = (20, 20, 35)
PADDLE_COLOR = (0, 200, 255)
BALL_COLOR = (255, 200, 0)
TEXT_COLOR = (255, 255, 255)
RED = (255, 80, 80)
GREEN = (0, 220, 120)


# ==========================================
# FONTS
# ==========================================

font = pygame.font.SysFont(None, 40)
game_over_font = pygame.font.SysFont(None, 75)
restart_font = pygame.font.SysFont(None, 35)


# ==========================================
# GAME VARIABLES
# ==========================================

def reset_game():

    global paddle, ball
    global ball_speed, score, missed, game_over

    # Reset paddle
    paddle = pygame.Rect(350, 550, 100, 20)

    # Reset ball
    ball = pygame.Rect(
        random.randint(0, WIDTH - 30),
        0,
        30,
        30
    )

    # Reset speed and score
    ball_speed = 5
    score = 0
    missed = 0

    game_over = False


# Start game
reset_game()

paddle_speed = 8

running = True


# ==========================================
# MAIN GAME LOOP
# ==========================================

while running:

    # ======================================
    # 1. EVENTS
    # ======================================

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # Restart using R key
        if event.type == pygame.KEYDOWN:

            if game_over and event.key == pygame.K_r:
                reset_game()


    # ======================================
    # 2. UPDATE
    # ======================================

    if not game_over:

        # Keyboard movement
        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:
            paddle.x -= paddle_speed

        if keys[pygame.K_RIGHT]:
            paddle.x += paddle_speed

        # Keep paddle inside screen
        paddle.clamp_ip(screen.get_rect())

        # Move ball
        ball.y += ball_speed

        # Check collision
        if paddle.colliderect(ball):

            score += 1
            ball_speed += 1

            ball.topleft = (
                random.randint(0, WIDTH - 30),
                0
            )

        # Check missed ball
        if ball.top > HEIGHT:

            missed += 1

            ball.topleft = (
                random.randint(0, WIDTH - 30),
                0
            )

        # Game over after 3 misses
        if missed >= 3:
            game_over = True


    # ======================================
    # 3. DRAW
    # ======================================

    screen.fill(BACKGROUND)

    # Draw paddle
    pygame.draw.rect(
        screen,
        PADDLE_COLOR,
        paddle,
        border_radius=6
    )

    # Draw ball
    if not game_over:

        pygame.draw.ellipse(
            screen,
            BALL_COLOR,
            ball
        )

    # Display score
    score_text = font.render(
        f"Score: {score}   Missed: {missed}",
        True,
        TEXT_COLOR
    )

    screen.blit(score_text, (10, 10))


    # ======================================
    # GAME OVER SCREEN
    # ======================================

    if game_over:

        game_over_text = game_over_font.render(
            "GAME OVER",
            True,
            RED
        )

        final_score = font.render(
            f"Final Score: {score}",
            True,
            TEXT_COLOR
        )

        restart_text = restart_font.render(
            "Press R to Restart",
            True,
            GREEN
        )

        screen.blit(
            game_over_text,
            (WIDTH // 2 - 180, HEIGHT // 2 - 80)
        )

        screen.blit(
            final_score,
            (WIDTH // 2 - 110, HEIGHT // 2)
        )

        screen.blit(
            restart_text,
            (WIDTH // 2 - 130, HEIGHT // 2 + 60)
        )


    # Update display
    pygame.display.flip()

    clock.tick(60)


# ==========================================
# QUIT PYGAME
# ==========================================

pygame.quit()
