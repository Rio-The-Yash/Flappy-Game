import pygame
import sys
import os
import random

# ---------------------------
# Config
# ---------------------------
WIDTH, HEIGHT = 1080, 720
FPS = 60

PIPE_GAP = 280
PIPE_DISTANCE = 1200  # milliseconds between pipes
PIPE_SPEED = 4

BIRD_JUMP_VELOCITY = -6
GRAVITY = 0.4

BG_COLOR = (5, 10, 20)        # dark background for hardcore vibe
UI_PRIMARY = (0, 255, 180)    # neon cyan
UI_SECONDARY = (255, 80, 80)  # neon red

ASSETS_DIR = "assets"

# ---------------------------
# Init
# ---------------------------
pygame.mixer.pre_init(44100, -16, 2, 16384)
pygame.init()
pygame.mixer.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("The Flappy Game")
clock = pygame.time.Clock()

# ---------------------------
# Load assets
# ---------------------------

def load_image(name, colorkey=None, scale=None):
    path = os.path.join(ASSETS_DIR, name)
    if not os.path.exists(path):
        print(f"WARNING: Missing image {path}. Using solid color instead.")
        surf = pygame.Surface((64, 64))
        surf.fill((255, 255, 0))
        return surf
    img = pygame.image.load(path).convert_alpha()
    if scale is not None:
        img = pygame.transform.smoothscale(img, scale)
    return img

# Images (with fallback if missing)
background_img = load_image("background.png", scale=(WIDTH, HEIGHT))


bird_img = load_image("bird.png", scale=(50, 35))
pipe_top_img = load_image("pipe_top.png", scale=(80, 500))
pipe_bottom_img = load_image("pipe_bottom.png", scale=(80, 500))

# Fonts (fallback to system font if missing)
try:
    def load_font(name, size):
        path = os.path.join(ASSETS_DIR, name)
        return pygame.font.Font(path, size)
    title_font = load_font("minecraft_font.ttf", 80)
    menu_font = load_font("minecraft_font.ttf", 32)
    small_font = load_font("minecraft_font.ttf", 24)
except:
    title_font = pygame.font.Font(None, 80)
    menu_font = pygame.font.Font(None, 32)
    small_font = pygame.font.Font(None, 24)

# Load background music (works with MP3, OGG, WAV, etc.)
bg_music_path = os.path.join(ASSETS_DIR, "bg_music.mp3")
if os.path.exists(bg_music_path):
    pygame.mixer.music.load(bg_music_path)
    pygame.mixer.music.set_volume(0.4)
    pygame.mixer.music.play(-1)

# Load sound effects (use Sound for short effects, not music)
hit_top_sound = None
hit_bottom_sound = None
button_click_sound = None

hit_top_path = os.path.join(ASSETS_DIR, "top_hit.wav")
if os.path.exists(hit_top_path):
    try:
        hit_top_sound = pygame.mixer.Sound(hit_top_path)
    except pygame.error:
        print("WARNING: Could not load hit_top.wav. Collision sound disabled.")
        hit_top_sound = None

hit_bottom_path = os.path.join(ASSETS_DIR, "hit_bottom.wav")
if os.path.exists(hit_bottom_path):
    try:
        hit_bottom_sound = pygame.mixer.Sound(hit_bottom_path)
    except pygame.error:
        print("WARNING: Could not load hit_bottom.wav. Collision sound disabled.")
        hit_bottom_sound = None

button_click_path = os.path.join(ASSETS_DIR, "button_click.wav")
if os.path.exists(button_click_path):
    try:
        button_click_sound = pygame.mixer.Sound(button_click_path)
    except pygame.error:
        print("WARNING: Could not load button_click.wav. Button sound disabled.")
        button_click_sound = None

# ---------------------------
# Helper UI elements
# ---------------------------

class Button:
    def __init__(self, text, x, y, width, height, callback,
                 base_color=UI_PRIMARY, hover_color=UI_SECONDARY,
                 font=menu_font):
        self.text = text
        self.rect = pygame.Rect(x, y, width, height)
        self.callback = callback
        self.base_color = base_color
        self.hover_color = hover_color
        self.font = font

    def draw(self, surface):
        mouse_pos = pygame.mouse.get_pos()
        hovered = self.rect.collidepoint(mouse_pos)
        color = self.hover_color if hovered else self.base_color

        pygame.draw.rect(surface, BG_COLOR, self.rect, border_radius=12)
        pygame.draw.rect(surface, color, self.rect, width=3, border_radius=12)

        text_surf = self.font.render(self.text, True, color)
        text_rect = text_surf.get_rect(center=self.rect.center)
        surface.blit(text_surf, text_rect)

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos):
                # Play button click sound
                if button_click_sound:
                    button_click_sound.play()
                self.callback()

# ---------------------------
# Game objects
# ---------------------------

class Bird:
    def __init__(self):
        self.reset()

    def reset(self):
        self.x = WIDTH * 0.25
        self.y = HEIGHT * 0.4
        self.vel_y = 0
        self.rotation = 0
        self.alive = True

    def flap(self):
        if self.alive:
            self.vel_y = BIRD_JUMP_VELOCITY

    def update(self, dt):
        self.vel_y += GRAVITY
        self.y += self.vel_y
        self.rotation = max(-30, min(60, -self.vel_y * 3))

    def get_rect(self):
        img = pygame.transform.rotate(bird_img, self.rotation)
        rect = img.get_rect(center=(self.x, self.y))
        return rect

    def draw(self, surface):
        img = pygame.transform.rotate(bird_img, self.rotation)
        rect = img.get_rect(center=(self.x, self.y))
        surface.blit(img, rect)

class PipePair:
    def __init__(self, x):
        self.x = x
        self.reset_height()
        self.passed = False

    def reset_height(self):
        center_y = random.randint(HEIGHT // 4, HEIGHT // 2 + 100)
        self.top_y = center_y - PIPE_GAP // 2
        self.bottom_y = center_y + PIPE_GAP // 2

    def update(self, dt):
        self.x -= PIPE_SPEED

    def off_screen(self):
        return self.x + pipe_top_img.get_width() < 0

    def collides_with(self, bird_rect):
        top_rect = pipe_top_img.get_rect(midbottom=(self.x, self.top_y))
        bottom_rect = pipe_bottom_img.get_rect(midtop=(self.x, self.bottom_y))
        if top_rect.colliderect(bird_rect):
            return "top"
        if bottom_rect.colliderect(bird_rect):
            return "bottom"
        return None

    def draw(self, surface):
        top_rect = pipe_top_img.get_rect(midbottom=(self.x, self.top_y))
        bottom_rect = pipe_bottom_img.get_rect(midtop=(self.x, self.bottom_y))
        surface.blit(pipe_top_img, top_rect)
        surface.blit(pipe_bottom_img, bottom_rect)

# ---------------------------
# Game state
# ---------------------------

STATE_MENU = "menu"
STATE_PLAYING = "playing"
STATE_PAUSED = "paused"
STATE_GAME_OVER = "game_over"

class Game:
    def __init__(self):
        self.state = STATE_MENU
        self.bird = Bird()
        self.pipes = []
        self.score = 0
        self.spawn_timer = 0
        self.pause_button = None
        self.menu_buttons = []
        self.pause_menu_buttons = []
        self.game_over_buttons = []
        self.ground_offset = 0

        self.highscore = 0
        try:
            with open('highscore.txt', 'r') as f:
                self.highscore = int(f.read().strip())
        except FileNotFoundError:
            self.highscore = 0

        self.setup_ui()

    def setup_ui(self):
        start_width, start_height = 220, 60
        start_x = (WIDTH - start_width) // 2
        start_y = int(HEIGHT * 0.6)

        self.menu_buttons = [
            Button("START", start_x, start_y, start_width, start_height, self.start_game)
        ]

        pb_size = 50
        self.pause_button = pygame.Rect(WIDTH - pb_size - 20, 20, pb_size, pb_size)

        btn_w, btn_h = 220, 60
        cx = (WIDTH - btn_w) // 2
        cy = int(HEIGHT * 0.4)
        gap = 10

        self.pause_menu_buttons = [
            Button("RESUME", cx, cy, btn_w, btn_h, self.resume_game),
            Button("RESTART", cx, cy + (btn_h + gap), btn_w, btn_h, self.restart_game),
            Button("QUIT", cx, cy + 2 * (btn_h + gap), btn_w, btn_h, self.quit_to_menu),
        ]

        self.game_over_buttons = [
            Button("RESTART", cx, cy + (btn_h + gap), btn_w, btn_h, self.restart_game),
            Button("QUIT", cx, cy + 2 * (btn_h + gap), btn_w, btn_h, self.quit_to_menu),
        ]

    def start_game(self):
        self.state = STATE_PLAYING
        self.restart_game(keep_state=True)

    def restart_game(self, keep_state=False):
        self.bird.reset()
        self.pipes = []
        self.score = 0
        self.spawn_timer = 0
        if not keep_state:
            self.state = STATE_PLAYING
        # Restart background music if it was stopped
        pygame.mixer.music.play(-1)

    def resume_game(self):
        self.state = STATE_PLAYING

    def quit_to_menu(self):
        self.state = STATE_MENU
        self.restart_game(keep_state=True)

    def spawn_pipe(self):
        x = WIDTH + 80
        self.pipes.append(PipePair(x))

    def update(self, dt):
        if self.state == STATE_PLAYING:
            self.update_playing(dt)

    def update_playing(self, dt):
        self.bird.update(dt)

        self.spawn_timer += dt
        if self.spawn_timer >= PIPE_DISTANCE:
            self.spawn_pipe()
            self.spawn_timer = 0

        for pipe in self.pipes:
            pipe.update(dt)

        self.pipes = [p for p in self.pipes if not p.off_screen()]

        bird_rect = self.bird.get_rect()
        for pipe in self.pipes:
            if not pipe.passed and pipe.x < self.bird.x:
                pipe.passed = True
                self.score += 1

            hit_type = pipe.collides_with(bird_rect)
            if hit_type:
                self.handle_collision(hit_type)

        if bird_rect.top <= 0:
            self.handle_collision("top")
        ground_y = HEIGHT - 120
        if bird_rect.bottom >= ground_y:
            self.handle_collision("bottom")

    def handle_collision(self, hit_type):
        if not self.bird.alive:
            return
        self.bird.alive = False

        # Update highscore if beaten
        if self.score > self.highscore:
            self.highscore = self.score
            with open('highscore.txt', 'w') as f:
                f.write(str(self.highscore))

        # Stop background music and play collision sound
        pygame.mixer.music.stop()
        if hit_type == "top" and hit_top_sound:
            hit_top_sound.play()
        elif hit_type == "bottom" and hit_bottom_sound:
            hit_bottom_sound.play()

        self.state = STATE_GAME_OVER

    def draw(self, surface):
        surface.fill(BG_COLOR)

        if self.state == STATE_MENU:
            self.draw_menu(surface)
        elif self.state == STATE_PLAYING:
            self.draw_playing(surface)
            self.draw_pause_icon(surface)
        elif self.state == STATE_PAUSED:
            self.draw_playing(surface, dim=True)
            self.draw_pause_overlay(surface)
        elif self.state == STATE_GAME_OVER:
            self.draw_playing(surface, dim=True)
            self.draw_game_over(surface)

    def draw_background(self, surface):
        surface.blit(background_img, (0, 0))

    def draw_ground(self, surface):
        ground_y = HEIGHT - 120
        w = ground_img.get_width()
        surface.blit(ground_img, (-self.ground_offset, ground_y))
        surface.blit(ground_img, (-self.ground_offset + w, ground_y))

    def draw_playing(self, surface, dim=False):
        self.draw_background(surface)
        for pipe in self.pipes:
            pipe.draw(surface)
        self.bird.draw(surface)
        self.draw_score(surface)

        if dim:
            overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 160))
            surface.blit(overlay, (0, 0))

    def draw_score(self, surface):
        score_surf = menu_font.render(str(self.score), True, UI_PRIMARY)
        score_rect = score_surf.get_rect(center=(WIDTH // 2, int(HEIGHT * 0.1)))
        outline = menu_font.render(str(self.score), True, (0, 0, 0))
        for dx, dy in [(-2, 0), (2, 0), (0, -2), (0, 2)]:
            surface.blit(outline, score_rect.move(dx, dy))
        surface.blit(score_surf, score_rect)

    def draw_menu(self, surface):
        self.draw_background(surface)

        title_surf = title_font.render("THE FLAPPY GAME", True, UI_PRIMARY)
        title_rect = title_surf.get_rect(center=(WIDTH // 2, int(HEIGHT * 0.25)))

        glow = title_font.render("THE FLAPPY GAME", True, (0, 0, 0))
        for dx, dy in [(-4, 0), (4, 0), (0, -4), (0, 4)]:
            surface.blit(glow, title_rect.move(dx, dy))

        surface.blit(title_surf, title_rect)

        subtitle = small_font.render("PC EDITION", True, UI_SECONDARY)
        subtitle_rect = subtitle.get_rect(center=(WIDTH // 2, int(HEIGHT * 0.35)))
        surface.blit(subtitle, subtitle_rect)

        highscore_text = small_font.render(f"Highscore: {self.highscore}", True, UI_SECONDARY)
        highscore_rect = highscore_text.get_rect(center=(WIDTH // 2, int(HEIGHT * 0.45)))
        surface.blit(highscore_text, highscore_rect)

        for btn in self.menu_buttons:
            btn.draw(surface)

    def draw_pause_icon(self, surface):
        pygame.draw.rect(surface, (0, 0, 0), self.pause_button, border_radius=10)
        pygame.draw.rect(surface, UI_PRIMARY, self.pause_button, width=2, border_radius=10)
        bar_width = 8
        gap = 6
        x1 = self.pause_button.centerx - bar_width - gap // 2
        x2 = self.pause_button.centerx + gap // 2
        y1 = self.pause_button.top + 10
        y2 = self.pause_button.bottom - 10
        pygame.draw.rect(surface, UI_PRIMARY, (x1, y1, bar_width, y2 - y1), border_radius=4)
        pygame.draw.rect(surface, UI_PRIMARY, (x2, y1, bar_width, y2 - y1), border_radius=4)

    def draw_pause_overlay(self, surface):
        title = menu_font.render("PAUSED", True, UI_PRIMARY)
        title_rect = title.get_rect(center=(WIDTH // 2, int(HEIGHT * 0.25)))
        surface.blit(title, title_rect)

        for btn in self.pause_menu_buttons:
            btn.draw(surface)

    def draw_game_over(self, surface):
        title = menu_font.render("GAME OVER", True, UI_SECONDARY)
        title_rect = title.get_rect(center=(WIDTH // 2, int(HEIGHT * 0.25)))
        surface.blit(title, title_rect)

        self.draw_score(surface)

        for btn in self.game_over_buttons:
            btn.draw(surface)

    def handle_event(self, event):
        if self.state == STATE_MENU:
            self.handle_menu_event(event)
        elif self.state == STATE_PLAYING:
            self.handle_playing_event(event)
        elif self.state == STATE_PAUSED:
            self.handle_paused_event(event)
        elif self.state == STATE_GAME_OVER:
            self.handle_game_over_event(event)

    def handle_menu_event(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            self.start_game()
        for btn in self.menu_buttons:
            btn.handle_event(event)

    def handle_playing_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_SPACE, pygame.K_w, pygame.K_UP):
                self.bird.flap()
            elif event.key == pygame.K_ESCAPE:
                self.state = STATE_PAUSED

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.pause_button.collidepoint(event.pos):
                self.state = STATE_PAUSED
            else:
                self.bird.flap()

    def handle_paused_event(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            self.resume_game()
        for btn in self.pause_menu_buttons:
            btn.handle_event(event)

    def handle_game_over_event(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            self.restart_game()
        for btn in self.game_over_buttons:
            btn.handle_event(event)

# ---------------------------
# Main loop
# ---------------------------

def main():
    game = Game()
    running = True
    while running:
        dt = clock.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            game.handle_event(event)

        game.update(dt)
        game.draw(screen)
        pygame.display.flip()

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
