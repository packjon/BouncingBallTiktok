import pygame
import numpy as np
pygame.init()
WIDTH = 800
HEIGHT = 600
BLACK = (0, 0, 0)
ORANGE = (255, 165, 0)
RED = (255, 0, 0)
circle_center = np.array([WIDTH/2, HEIGHT/2], dtype=np.float64)
circle_rad = 150
ball_pos = np.array([WIDTH/2, HEIGHT/2 - 120], dtype=np.float64)
ball_rad = 5
running = True
window = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
gravity = 0.2
ball_vel = np.array([5, 5], dtype=np.float64)
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    window.fill(BLACK)
    pygame.draw.circle(window, RED, circle_center, circle_rad, 5)
    pygame.draw.circle(window, ORANGE, ball_pos, ball_rad)
    ball_vel[1] += gravity
    ball_pos += ball_vel
    dist = np.linalg.norm(ball_pos - circle_center) # Khoảng cách từ tâm đg tròn đến tâm quả bóng
    if dist + ball_rad > circle_rad: # Nếu quả bóng vượt ra ngoài đg tròn
        d = ball_pos - circle_center # Khoảng cách từ đg tròn đến quả bóng
        d_unit = d/np.linalg.norm(d)
        ball_pos = circle_center + (ball_rad - circle_rad) * d_unit
        t = np.array([-d[1],d[0]], dtype=np.float64) # Hình chiếu của ball_vel lên delta (vtcp delta)
        proj_v_t = (np.dot(ball_vel, t)/np.dot(t, t)) * t
        ball_vel = 2 * proj_v_t - ball_vel
    pygame.display.flip()
    clock.tick(60)
pygame.quit()