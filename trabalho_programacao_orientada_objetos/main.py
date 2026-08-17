import pygame
import sys
import random

pygame.init()

# especificações da 🪟
WIDTH = 800
HEIGHT = 800
window = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Galaxy Defender")

clock = pygame.time.Clock()

# background
background = pygame.image.load("imagens/background.png").convert()
background = pygame.transform.scale(background, (WIDTH, HEIGHT))

# tipo de letra 
font = pygame.font.SysFont("Arial", 32)
small_font = pygame.font.SysFont("Arial", 24)

# para mostrar o score + o nome do individo 🤵‍♂️
def save_score(name, score):
    with open("scores.txt", "a") as f:
        f.write(f"{name}:{score}\n")

def load_scores():
    try:
        with open("scores.txt", "r") as f:
            scores = []
            for line in f.readlines():
                if ":" in line:
                    name, value = line.strip().split(":")
                    scores.append((name, int(value)))
            return sorted(scores, key=lambda x: x[1], reverse=True)[:10]
    except FileNotFoundError:
        return []

def show_highscores_screen():
    while True:
        window.blit(background, (0, 0))

        title = font.render("MELHORES PONTUAÇÕES", True, (255, 255, 0))
        window.blit(title, (WIDTH // 2 - title.get_width() // 2, 50))

        scores = load_scores()
        y = 150
        for i, (name, value) in enumerate(scores):
            text = small_font.render(f"{i + 1}. {name} - {value}", True, (255, 255, 255))
            window.blit(text, (WIDTH // 2 - text.get_width() // 2, y))
            y += 40

        info = small_font.render("Pressiona ESC para voltar", True, (200, 200, 200))
        window.blit(info, (WIDTH // 2 - info.get_width() // 2, HEIGHT - 80))

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                return

# para te identificares 🪪
def ask_player_name():
    name = ""
    asking = True

    while asking:
        window.blit(background, (0, 0))

        title = font.render("Escreve o teu nome:", True, (255, 255, 255))
        window.blit(title, (WIDTH // 2 - title.get_width() // 2, 200))

        name_text = font.render(name, True, (0, 255, 0))
        window.blit(name_text, (WIDTH // 2 - name_text.get_width() // 2, 300))

        info = small_font.render("ENTER para confirmar", True, (200, 200, 200))
        window.blit(info, (WIDTH // 2 - info.get_width() // 2, 400))

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN and name.strip() != "":
                    return name
                elif event.key == pygame.K_BACKSPACE:
                    name = name[:-1]
                else:
                    if len(name) < 12:
                        name += event.unicode

# menu

def draw_button(text, x, y, w, h, mouse_pos):
    rect = pygame.Rect(x, y, w, h)
    color = (80, 80, 80) if rect.collidepoint(mouse_pos) else (50, 50, 50)
    pygame.draw.rect(window, color, rect)
    pygame.draw.rect(window, (255, 255, 255), rect, 2)

    label = font.render(text, True, (255, 255, 255))
    window.blit(label, (x + w // 2 - label.get_width() // 2,
                        y + h // 2 - label.get_height() // 2))
    return rect

def main_menu():
    while True:
        mouse_pos = pygame.mouse.get_pos()
        window.blit(background, (0, 0))

        title = font.render("SPACE SHOOTER RETRO", True, (255, 255, 0))
        window.blit(title, (WIDTH // 2 - title.get_width() // 2, 80))

        start_btn = draw_button("Start Game", 300, 200, 200, 60, mouse_pos)
        score_btn = draw_button("Pontuações", 300, 300, 200, 60, mouse_pos)
        quit_btn = draw_button("Quit Game", 300, 400, 200, 60, mouse_pos)

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                if start_btn.collidepoint(mouse_pos):
                    return
                if score_btn.collidepoint(mouse_pos):
                    show_highscores_screen()
                if quit_btn.collidepoint(mouse_pos):
                    pygame.quit()
                    sys.exit()


# explosão / Kaboom 😁🧨

explosions = []

def create_explosion(x, y, color):
    for i in range(12):
        explosions.append({
            "x": x,
            "y": y,
            "radius": random.randint(5, 12),
            "color": color,
            "speed_x": random.uniform(-2, 2),
            "speed_y": random.uniform(-2, 2),
            "life": 30
        })

 # loop do 👾
def game_loop():
    global explosions

    # Jogador (sprite)
    player_img = pygame.image.load("imagens/nave_player.png").convert_alpha()
    player_img = pygame.transform.scale(player_img, (40, 40))

    # INIMIGO (sprite)
    enemy_img = pygame.image.load("imagens/enemy.png").convert_alpha()
    enemy_img = pygame.transform.scale(enemy_img, (40, 40))

    player_x = WIDTH // 2
    player_y = HEIGHT - 80
    PLAYER_SPEED = 3
    player_life = 5
    max_life = 5

    # Pontuação
    score = 0

    # NÍVEIS
    level = 1
    kills = 0

    # Balas do jogador
    bullets = []
    BULLET_SPEED = 8

    # Inimigos
    ENEMY_WIDTH = 40
    ENEMY_HEIGHT = 40
    ENEMY_SPEED = 2
    SPAWN_INTERVAL = 120
    enemies = []
    spawn_timer = 0

    # Balas inimigas
    enemy_bullets = []
    ENEMY_BULLET_SPEED = 4

    explosions = []

    running = True
    while running:
        clock.tick(60)
        window.blit(background, (0, 0))

        # Eventos
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                bullets.append([player_x + 18, player_y])

        # Movimento do jogador
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]: player_y -= PLAYER_SPEED
        if keys[pygame.K_s]: player_y += PLAYER_SPEED
        if keys[pygame.K_a]: player_x -= PLAYER_SPEED
        if keys[pygame.K_d]: player_x += PLAYER_SPEED

        player_x = max(0, min(player_x, WIDTH - 40))
        player_y = max(0, min(player_y, HEIGHT - 40))

        # Balas do jogador
        for bullet in bullets[:]:
            bullet[1] -= BULLET_SPEED
            if bullet[1] < 0:
                bullets.remove(bullet)
            pygame.draw.rect(window, (255, 0, 0), (bullet[0], bullet[1], 4, 10))

        # Spawn inimigos
        spawn_timer += 1
        if spawn_timer >= SPAWN_INTERVAL:
            spawn_timer = 0
            enemy_x = random.randint(0, WIDTH - ENEMY_WIDTH)
            enemies.append([enemy_x, -ENEMY_HEIGHT, 0, 6])

        # Atualizar inimigos
        for enemy in enemies[:]:
            enemy[1] += ENEMY_SPEED
            ex, ey, state, life = enemy

            if ey > HEIGHT:
                enemies.remove(enemy)
                continue

            # Inimigo dispara
            if random.randint(1, max(10, 140 - level * 5)) == 1:
                enemy_bullets.append([ex + ENEMY_WIDTH // 2, ey + ENEMY_HEIGHT])

            # Colisão com balas do jogador
            for bullet in bullets[:]:
                bx, by = bullet
                if ex < bx < ex + ENEMY_WIDTH and ey < by < ey + ENEMY_HEIGHT:
                    bullets.remove(bullet)
                    enemy[2] = 1
                    enemy[3] -= 1
                    if enemy[3] <= 0:
                        create_explosion(ex + 20, ey + 20, (255, 120, 0))
                        enemies.remove(enemy)
                        score += 1000
                        kills += 1

                        # ir aumentando a dificuldade
                        if kills % 10 == 0:
                            level += 1
                            ENEMY_SPEED += 0.5
                            SPAWN_INTERVAL = max(20, SPAWN_INTERVAL - 10)
                            ENEMY_BULLET_SPEED += 0.3
                    break

            # enemy com a img
            window.blit(enemy_img, (ex, ey))

        # Balas dos inimigos
        for e_bullet in enemy_bullets[:]:
            e_bullet[1] += ENEMY_BULLET_SPEED

            if e_bullet[1] > HEIGHT:
                enemy_bullets.remove(e_bullet)
                continue

            if (player_x < e_bullet[0] < player_x + 40 and
                player_y < e_bullet[1] < player_y + 40):
                enemy_bullets.remove(e_bullet)
                player_life -= 1

                if player_life <= 0:
                    create_explosion(player_x + 20, player_y + 20, (255, 255, 0))
                    pygame.display.update()
                    pygame.time.delay(800)

                    player_name = ask_player_name()
                    save_score(player_name, score)
                    show_highscores_screen()
                    return

            pygame.draw.rect(window, (0, 255, 255), (e_bullet[0], e_bullet[1], 4, 10))

        # Explosões / Kaboom 😁🧨
        for particle in explosions[:]:
            particle["x"] += particle["speed_x"]
            particle["y"] += particle["speed_y"]
            particle["radius"] *= 0.92
            particle["life"] -= 1

            if particle["life"] <= 0 or particle["radius"] < 1:
                explosions.remove(particle)
                continue

            pygame.draw.circle(window, particle["color"],
                               (int(particle["x"]), int(particle["y"])),
                               int(particle["radius"]))

        # Jogador
        window.blit(player_img, (player_x, player_y))

        # Barra de vida
        life_bar_width = 200
        life_ratio = player_life / max_life
        pygame.draw.rect(window, (255, 0, 0), (20, HEIGHT - 30, life_bar_width, 20))
        pygame.draw.rect(window, (0, 255, 0), (20, HEIGHT - 30, life_bar_width * life_ratio, 20))

        # Pontuação
        score_text = small_font.render(f"Score: {score}", True, (255, 255, 255))
        window.blit(score_text, (WIDTH - score_text.get_width() - 20, 20))

        # Nível
        level_text = small_font.render(f"Level: {level}", True, (255, 255, 0))
        window.blit(level_text, (20, 20))

        pygame.display.update()

# begin the journey 🏃‍♂️(uhuuuuu!)
main_menu()
while True:
    game_loop()
    main_menu()
