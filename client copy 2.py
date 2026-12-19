from pygame import *

WIDTH, HEIGHT = 600, 600
init()
screen = display.set_mode((WIDTH, HEIGHT))
clock = time.Clock()
display.set_caption("Пінг-Понг")

font_win = font.Font(None, 72)
font_main = font.Font(None, 36)

player_1 = transform.scale(image.load("player_1.png"), (20, 100))
player_2 = transform.scale(image.load("player_2.png"), (20, 100))
fon = transform.scale(image.load("fon.png"), (WIDTH, HEIGHT))

mixer.init()
wall_sound = mixer.Sound("wall.wav")
platform_sound = mixer.Sound("platform.wav")
win_sound = mixer.Sound("win.wav")

score_1 = 0
score_2 = 0
win_score = 5
ball_dx = 4
ball_dy = 4
platform_speed = 6
platform_height = 100
game_over = False
winner = None
you_winner = None
win_sound_played = False
game_state = {
    'paddles': {
        '0': 250,
        '1': 250
    },
    'ball': {
        'x': WIDTH // 2,
        'y': HEIGHT // 2
    },
    'scores': [0, 0],
    'sound_event': None,
    'winner': None
}

while True:
    for e in event.get():
        if e.type == QUIT:
            exit()
        if e.type == KEYDOWN and e.key == K_k and game_state.get("winner") is not None:
            score_1 = 0
            score_2 = 0
            game_state['paddles']['0'] = 250
            game_state['paddles']['1'] = 250
            game_state['ball']['x'] = WIDTH // 2
            game_state['ball']['y'] = HEIGHT // 2
            ball_dx = 4
            ball_dy = 4
            game_state['sound_event'] = None
            game_state['winner'] = None
            you_winner = None
            win_sound_played = False

    if "countdown" in game_state and game_state["countdown"] > 0:
        screen.fill((0, 0, 0))
        countdown_text = font.Font(None, 72).render(str(game_state["countdown"]), True, (255, 255, 255))
        screen.blit(countdown_text, (WIDTH // 2 - 20, HEIGHT // 2 - 30))
        display.update()
        clock.tick(60)
        continue

    if "winner" in game_state and game_state["winner"] is not None:
        if not win_sound_played:
            win_sound.play()
            win_sound_played = True

        screen.fill((20, 20, 20))

        if you_winner is None:
            you_winner = game_state["winner"] == 0

        if you_winner:
            text = "Ти переміг!"
        else:
            text = "Пощастить наступним разом!"

        win_text = font_win.render(text, True, (255, 215, 0))
        text_rect = win_text.get_rect(center=(WIDTH // 2, HEIGHT // 2))
        screen.blit(win_text, text_rect)

        text = font_win.render('К - рестарт', True, (255, 215, 0))
        text_rect = text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 120))
        screen.blit(text, text_rect)

        display.update()
        clock.tick(60)
        continue

    keys = key.get_pressed()
    if keys[K_w]:
        game_state['paddles']["0"] -= platform_speed
    if keys[K_s]:
        game_state['paddles']["0"] += platform_speed
    if keys[K_UP]:
        game_state['paddles']["1"] -= platform_speed
    if keys[K_DOWN]:
        game_state['paddles']["1"] += platform_speed
    game_state['paddles']['0'] = max(0, min(HEIGHT - platform_height, game_state['paddles']['0']))
    game_state['paddles']['1'] = max(0, min(HEIGHT - platform_height, game_state['paddles']['1']))

    game_state['ball']['x'] += ball_dx
    game_state['ball']['y'] += ball_dy

    if game_state['ball']['y'] - 10 <= 0 or game_state['ball']['y'] + 10 >= HEIGHT:
        ball_dy = -ball_dy
        game_state['sound_event'] = 'wall_hit'

    ball_rect = Rect(
        game_state['ball']['x'] - 10,
        game_state['ball']['y'] - 10,
        20,
        20,
    )
    left_paddle = Rect(20, game_state['paddles']['0'], 20, 100)
    right_paddle = Rect(WIDTH - 40, game_state['paddles']['1'], 20, 100)

    if ball_rect.colliderect(left_paddle) and ball_dx < 0:
        ball_dx = -ball_dx
        game_state['sound_event'] = 'platform_hit'
    elif ball_rect.colliderect(right_paddle) and ball_dx > 0:
        ball_dx = -ball_dx
        game_state['sound_event'] = 'platform_hit'

    if game_state['ball']['x'] < 0:
        score_2 += 1
        game_state['ball']['x'] = WIDTH // 2
        game_state['ball']['y'] = HEIGHT // 2
        ball_dx = -ball_dx
    elif game_state['ball']['x'] > WIDTH:
        score_1 += 1
        game_state['ball']['x'] = WIDTH // 2
        game_state['ball']['y'] = HEIGHT // 2
        ball_dx = -ball_dx

    if score_1 >= win_score:
        game_state["winner"] = 0
    elif score_2 >= win_score:
        game_state["winner"] = 1

    if game_state:
        screen.blit(fon, (0, 0))
        screen.blit(player_1, (20, game_state['paddles']['0']))
        screen.blit(player_2, (WIDTH - 40, game_state['paddles']['1']))
        draw.circle(screen, (255, 255, 255), (game_state['ball']['x'], game_state['ball']['y']), 10)
        score_text = font_main.render(f"{score_1} : {score_2}", True, (255, 255, 255))
        screen.blit(score_text, (WIDTH // 2 - 25, 20))

        if game_state['sound_event']:
            if game_state['sound_event'] == 'wall_hit':
                wall_sound.play()
            if game_state['sound_event'] == 'platform_hit':
                platform_sound.play()
            game_state['sound_event'] = None

    display.update()
    clock.tick(60)