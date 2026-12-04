
import threading
import pygame
import socket
import random
import queue

commands = queue.Queue()

WIDTH = 600
HEIGHT = 400


def GameThread():
    pygame.init()

    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Bucket Catch")
    clock = pygame.time.Clock()

    font = pygame.font.SysFont(None, 30)
    big_font = pygame.font.SysFont(None, 48)

    background = (20, 27, 45)
    blue = (65, 150, 255)
    gold = (255, 195, 60)
    white = (240, 240, 240)

    bucket = pygame.Rect(0, 0, 80, 30)
    falling_object = pygame.Rect(0, 0, 24, 24)

    position = pygame.Vector2(300, 350)
    object_y = 0.0
    falling_object.x = random.randint(0, WIDTH - 24)

    pressed_keys = set()

    score = 0
    fall_speed = 140
    move_speed = 340

    game_started = False
    game_over = False
    playing = True

    def draw_text(message, selected_font, color, x, y):
        text = selected_font.render(message, True, color)
        screen.blit(text, text.get_rect(center=(x, y)))

    while playing:
        dt = min(clock.tick(60) / 1000, 0.05)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                playing = False

        while not commands.empty():
            key = commands.get()

            if key == "q":
                playing = False

            elif key == "!":
                pressed_keys.clear()

            elif key == "r" and game_over:
                score = 0
                fall_speed = 140
                move_speed = 340
                position.update(300, 350)
                object_y = 0.0
                falling_object.x = random.randint(0, WIDTH - 24)
                pressed_keys.clear()
                game_over = False
                game_started = False

            elif key in ("w", "a", "s", "d"):
                pressed_keys.add(key)

                if not game_over:
                    game_started = True

            elif key in ("W", "A", "S", "D"):
                pressed_keys.discard(key.lower())

        if game_started and not game_over:
            direction = pygame.Vector2(0, 0)

            if "w" in pressed_keys:
                direction.y -= 1
            if "s" in pressed_keys:
                direction.y += 1
            if "a" in pressed_keys:
                direction.x -= 1
            if "d" in pressed_keys:
                direction.x += 1

            if direction.length() > 0:
                direction = direction.normalize()
                position += direction * move_speed * dt

            position.x = max(40, min(position.x, WIDTH - 40))
            position.y = max(15, min(position.y, HEIGHT - 15))

            bucket.center = (round(position.x), round(position.y))

            object_y += fall_speed * dt
            falling_object.y = int(object_y)

            if falling_object.colliderect(bucket):
                score += 1

                fall_speed = min(140 + score * 15, 550)
                move_speed = min(340 + score * 12, 650)

                falling_object.x = random.randint(0, WIDTH - 24)
                object_y = 0.0

            elif falling_object.bottom >= HEIGHT:
                game_over = True

        bucket.center = (round(position.x), round(position.y))
        falling_object.y = int(object_y)

        screen.fill(background)

        # Background grid
        for x in range(0, WIDTH, 40):
            pygame.draw.line(screen, (27, 35, 54), (x, 0), (x, HEIGHT))

        for y in range(0, HEIGHT, 40):
            pygame.draw.line(screen, (27, 35, 54), (0, y), (WIDTH, y))

        # Draw bucket
        points = [
            (bucket.left, bucket.top),
            (bucket.left + 10, bucket.bottom),
            (bucket.right - 10, bucket.bottom),
            (bucket.right, bucket.top)
        ]

        pygame.draw.polygon(screen, blue, points, 5)

        # Draw falling ball
        pygame.draw.circle(screen, gold, falling_object.center, 12)
        pygame.draw.circle(
            screen,
            (255, 230, 150),
            (falling_object.centerx - 4, falling_object.centery - 4),
            4
        )

        # Score display
        score_text = font.render(f"Score: {score}", True, white)
        screen.blit(score_text, (15, 15))

        level = score + 1
        level_text = font.render(f"Level: {level}", True, white)
        screen.blit(level_text, (480, 15))

        if not game_started:
            draw_text("BUCKET CATCH", big_font, blue, 300, 155)
            draw_text("Press WASD to start", font, white, 300, 205)

        if game_over:
            pygame.draw.rect(
                screen, (35, 45, 65),
                (120, 100, 360, 200),
                border_radius=15
            )

            draw_text("GAME OVER", big_font, (255, 90, 90), 300, 145)
            draw_text(f"Final score: {score}", font, white, 300, 195)
            draw_text("Press R to restart", font, white, 300, 245)
            draw_text("Press Q to quit", font, white, 300, 275)

        pygame.display.flip()

    pygame.quit()


def ServerThread():
    host = "0.0.0.0"
    port = 12345

    server_socket = socket.socket()
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind((host, port))
    server_socket.listen(2)

    print("Server enabled...")

    while True:
        conn, address = server_socket.accept()
        print("Connection from:", address)

        with conn:
            try:
                while True:
                    data = conn.recv(1024).decode()

                    if not data:
                        break

                    for key in data:
                        print("Received:", key)
                        commands.put(key)

            except OSError:
                pass

        commands.put("!")
        print("Client disconnected")


if __name__ == "__main__":
    t2 = threading.Thread(target=ServerThread, daemon=True)
    t2.start()
    GameThread()
