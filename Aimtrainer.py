import pygame
import random
import sys
# Initialize Pygame
pygame.init()
# Screen dimensions
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Aim Trainer")
# Colors
WHITE = (255, 255, 255)
RED = (255, 0, 0)
# Target properties
TARGET_RADIUS = 30
# Game variables
score = 0
time_limit = 30 # seconds
clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)
# Generate random target position
def get_random_position():
   x = random.randint(TARGET_RADIUS, WIDTH - TARGET_RADIUS)
   y = random.randint(TARGET_RADIUS, HEIGHT - TARGET_RADIUS)
   return x, y
target_pos = get_random_position()
start_time = pygame.time.get_ticks()
# Game loop
while True:
   screen.fill(WHITE)
   elapsed_time = (pygame.time.get_ticks() - start_time) / 1000
   if elapsed_time > time_limit:
       break
   # Draw target and score/time
   pygame.draw.circle(screen, RED, target_pos, TARGET_RADIUS)
   score_text = font.render(f"Score: {score}", True, (0, 0, 0))
   time_text = font.render(f"Time: {time_limit - int(elapsed_time)}", True, (0, 0, 0))
   screen.blit(score_text, (10, 10))
   screen.blit(time_text, (10, 50))
   for event in pygame.event.get():
       if event.type == pygame.QUIT:
           pygame.quit()
           sys.exit()
       if event.type == pygame.MOUSEBUTTONDOWN:
           mouse_x, mouse_y = event.pos
           distance = ((mouse_x - target_pos[0]) ** 2 + (mouse_y - target_pos[1]) ** 2) ** 0.5
           if distance <= TARGET_RADIUS:
               score += 1
               target_pos = get_random_position()
   pygame.display.flip()
   clock.tick(60)
# Display final score
screen.fill(WHITE)
final_score_text = font.render(f"Final Score: {score}", True, (0, 0, 0))
screen.blit(final_score_text, (WIDTH // 2 - final_score_text.get_width() // 2, HEIGHT // 2))
pygame.display.flip()
pygame.time.wait(3000)
pygame.quit()