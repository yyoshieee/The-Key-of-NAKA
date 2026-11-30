import pygame
import math
import os
import random

SCREEN_WIDTH = 960
SCREEN_HEIGHT = 540
CHARACTER_WIDTH = 250  
CHARACTER_HEIGHT = 250  
GROUND_SCALE = 0.5

pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("The key of NAKA")

icon = pygame.image.load("naka_icon.png")
pygame.display.set_icon(icon)


obs_img = [
    [pygame.transform.scale(pygame.image.load("obstacles_bg1_1.png"), (125, 125)), pygame.transform.scale(pygame.image.load("obstacles_bg1_2.png"), (125, 125))],
    [pygame.transform.scale(pygame.image.load("obstacles_bg2_1.png"), (125, 125)), pygame.transform.scale(pygame.image.load("obstacles_bg2_2.png"), (125, 125))],
    [pygame.transform.scale(pygame.image.load("obstacles_bg3_1.png"), (125, 125)), pygame.transform.scale(pygame.image.load("obstacles_bg3_2.png"), (125, 125))]
]

key_img = [
    pygame.transform.scale(pygame.image.load("key_1.png"), (125, 125)),
    pygame.transform.scale(pygame.image.load("key_2.png"), (125, 125)), 
    pygame.transform.scale(pygame.image.load("key_3.png"), (125, 125)),
]
    

RUNNING = [
    pygame.transform.scale(
        pygame.image.load(os.path.join(f"nakin-run_{i}.png")),
        (CHARACTER_WIDTH, CHARACTER_HEIGHT)
    ) for i in range(1, 7)
]

JUMPING = pygame.transform.scale(
    pygame.image.load(os.path.join("nakin-Jump_2.png")),
    (CHARACTER_WIDTH, CHARACTER_HEIGHT)
)

bg_images = [
    pygame.transform.scale(pygame.image.load("bg1.png"), (SCREEN_WIDTH, SCREEN_HEIGHT)),
    pygame.transform.scale(pygame.image.load("bg2.png"), (SCREEN_WIDTH, SCREEN_HEIGHT)),
    pygame.transform.scale(pygame.image.load("bg3.png"), (SCREEN_WIDTH, SCREEN_HEIGHT))
]

ground_height = int(1920 * GROUND_SCALE * (180 / 1920))

GROUND_Y = SCREEN_HEIGHT - ground_height

ground_images = [
    pygame.transform.scale(pygame.image.load("ground1.png"), (int(1920 * GROUND_SCALE), int(1920 * GROUND_SCALE * (180 / 1920)))),
    pygame.transform.scale(pygame.image.load("ground2.png"), (int(1920 * GROUND_SCALE), int(1920 * GROUND_SCALE * (180 / 1920)))),
    pygame.transform.scale(pygame.image.load("ground3.png"), (int(1920 * GROUND_SCALE), int(1920 * GROUND_SCALE * (180 / 1920))))
]

bg_width = bg_images[0].get_width()
scroll = 0 
scroll_ground = 0
current_bg = 0  


class Nakin:
    X_POS = 20
    Y_POS = GROUND_Y - CHARACTER_HEIGHT 
    JUMP_VEL = 6
    ANIMATION_SPEED = 5 

    def __init__(self):
        self.run_img = RUNNING
        self.jump_img = JUMPING

        self.nakin_run = True
        self.nakin_jump = False

        self.step_index = 0
        self.animation_counter = 0 
        self.jump_vel = self.JUMP_VEL
        self.image = self.run_img[0] 

        self.nakin_rect = self.image.get_rect(topleft=(self.X_POS, GROUND_Y - CHARACTER_HEIGHT))
        self.nakin_rect.width = CHARACTER_WIDTH//2
        self.nakin_rect.height = CHARACTER_HEIGHT//2 

    def update(self, userInput):
        if self.nakin_run:
            self.run()
        if self.nakin_jump:
            self.jump()

        if userInput[pygame.K_SPACE] and not self.nakin_jump:
            self.nakin_run = False
            self.nakin_jump = True
        elif not self.nakin_jump:
            self.nakin_run = True

    def run(self):
        self.animation_counter += 1
        if self.animation_counter >= self.ANIMATION_SPEED:  
            self.animation_counter = 0
            self.step_index += 1
            if self.step_index >= len(self.run_img):
                self.step_index = 0

        self.image = self.run_img[self.step_index]
        self.nakin_rect.y = GROUND_Y - CHARACTER_HEIGHT + 65 

    def jump(self):
        self.image = self.jump_img
        if self.nakin_jump:
            self.nakin_rect.y -= self.jump_vel * 5
            self.jump_vel -= 0.3 
        if self.jump_vel < -self.JUMP_VEL:
            self.nakin_jump = False
            self.jump_vel = self.JUMP_VEL
            self.nakin_rect.y = GROUND_Y - CHARACTER_HEIGHT  

    def draw(self, screen):
        screen.blit(self.image, self.nakin_rect.topleft)

class Obstacle:
    def __init__(self, scene):
        self.image = random.choice(obs_img[scene])
        self.rect = self.image.get_rect(midbottom=(SCREEN_WIDTH, GROUND_Y + 45))

        self.rect.width = 10  
        self.rect.height = 10

    def update(self):
        self.rect.x -= 5 

    def draw(self, screen):
        screen.blit(self.image, self.rect.topleft)
        
class Key:
    def __init__(self, scene):
        self.image = key_img[scene] 
        self.rect = self.image.get_rect(midbottom=(SCREEN_WIDTH, GROUND_Y + 45))

    def update(self):
        self.rect.x -= 5 

    def draw(self, screen):
        screen.blit(self.image, self.rect.topleft)

def check_collision_with_obstacle(key, obstacles):
    for obstacle in obstacles:
        if key.rect.colliderect(obstacle.rect): 
            return True
    return False
 
def update_speed():
    global player_speed
    player_speed = 5 + (score // 100)

def game_over_screen():
    font = pygame.font.Font("freesansbold.ttf", 48)
    game_over_text = font.render("GAME OVER", True, (255, 0, 0))
    restart_text = font.render("Tap to Restart", True, (255, 255, 255))

    screen.blit(game_over_text, (SCREEN_WIDTH // 2 - game_over_text.get_width() // 2, SCREEN_HEIGHT // 3))
    screen.blit(restart_text, (SCREEN_WIDTH // 2 - restart_text.get_width() // 2, SCREEN_HEIGHT // 2))

def reset_game():
    global score, lives, obstacles, player, current_key, key_spawned, keys_collected
    score = 0
    lives = 3
    obstacles = []
    player = Nakin()
    current_key = None
    key_spawned = False
    keys_collected = 0

def win_game():
    font = pygame.font.Font("freesansbold.ttf", 48)
    You_win = font.render("Congratulations!", True, (255, 0, 0))
    screen.blit(You_win, (SCREEN_WIDTH // 2 - You_win.get_width() // 2, SCREEN_HEIGHT // 3))

    pygame.display.update()
    pygame.time.delay(2000)
    reset_game()

run = True
player = Nakin()
clock = pygame.time.Clock()
FPS = 60
game_speed = 5
score = 0
obstacles = []
current_key = None 
key_spawned = False 
keys_collected = 0  

font = pygame.font.Font("freesansbold.ttf",20)
def draw_text():
    score_text = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(score_text, (20, 20))
    key_text = font.render(f"Keys: {keys_collected}", True, (255, 255, 255))
    screen.blit(key_text, (20, 50))

lives = 3 
heart_img = pygame.transform.scale(pygame.image.load("heart.png"), (40, 40))

def draw_hearts():
    for i in range(lives):
        screen.blit(heart_img, (SCREEN_WIDTH - (i + 1) * 50, 20))

while run:
    userInput = pygame.key.get_pressed() 
    
    if score == 4000:
        if keys_collected == 3:
            win_game()
        else:
            game_over_screen() 
            pygame.display.update()
            pygame.time.delay(2000) 
            reset_game()  

    elif score >= 2500:
        current_bg = 2
    elif score >= 1000:
        current_bg = 1
    else:
        current_bg = 0

    for i in range(math.ceil(SCREEN_WIDTH / bg_width) + 1):
        screen.blit(bg_images[current_bg], (i * bg_width + scroll, 0))

    scroll -= 5 
    if abs(scroll) > bg_width:
        scroll = 0

    if score in [850, 2350, 3800] and not key_spawned:
        new_key = Key(current_bg)
        if not check_collision_with_obstacle(new_key, obstacles):
            current_key = new_key
            key_spawned = True
            key_spawned = True


    if current_key:
        current_key.update()
        current_key.draw(screen)

        if player.nakin_rect.colliderect(current_key.rect):
            keys_collected += 1
            current_key = None
            key_spawned = False  

    if random.randint(1, 100) > 98 and len(obstacles) < 2:
        obstacles.append(Obstacle(current_bg)) 
    for obstacle in obstacles:
        obstacle.update()
        obstacle.draw(screen)

        if player.nakin_rect.colliderect(obstacle.rect):
            lives -= 1 
            obstacles.remove(obstacle)

    obstacles = [obstacle for obstacle in obstacles if obstacle.rect.x > -obstacle.rect.width]

    if lives <= 0:
        game_over_screen()
        pygame.display.update()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
            if event.type == pygame.MOUSEBUTTONDOWN:
                if pygame.mouse.get_pressed()[0]: 
                    reset_game() 

    for i in range(math.ceil(SCREEN_WIDTH / ground_images[current_bg].get_width()) + 1):
        screen.blit(ground_images[current_bg], (i * ground_images[current_bg].get_width() + scroll_ground, GROUND_Y))

    scroll_ground -= 5 
    if abs(scroll_ground) > ground_images[current_bg].get_width():
        scroll_ground = 0

    player.update(userInput)
    player.draw(screen)

    score += 1
    update_speed()

    draw_text()
    draw_hearts()
  
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    clock.tick(FPS)
    pygame.display.update()

pygame.quit()