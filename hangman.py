import pygame
import random
import sys

pygame.init()

# Set full-screen mode
screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
WIDTH, HEIGHT = screen.get_size()
pygame.display.set_caption("Hangman Game")

# Fonts
FONT_LARGE = pygame.font.SysFont("Georgia", 60, bold=True, italic=True)
FONT_MEDIUM = pygame.font.SysFont("Helvetica", 32, bold=True)
FONT_SMALL = pygame.font.SysFont("Helvetica", 24, bold=True)

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BUTTON_COLOR = (84, 124, 140)
RED = (200, 0, 0)
BUTTON_HOVER = (100, 140, 160)
OVERLAY_COLOR = (0, 0, 0, 180)  # Semi-transparent black

# Alphabet Button Setup
RADIUS = 20
GAP = 15
letters = []
startx = round((WIDTH - (RADIUS * 2 + GAP) * 13) / 2)
starty = 500
A = 65
for i in range(26):
    x = startx + GAP * 2 + ((RADIUS * 2 + GAP) * (i % 13))
    y = starty + ((i // 13) * (GAP + RADIUS * 2))
    letters.append([x, y, chr(A + i), True])

# Words and Hints
word_data = {
    "easy": [
        ("CAT", "A small domestic animal"),
        ("SUN", "It shines in the sky"),
        ("DOG", "Man’s best friend"),
        ("CAR", "Used for transportation"),
        ("BOOK", "You read it")
    ],
    "medium": [
        ("PYTHON", "Popular programming language"),
        ("BANANA", "A yellow fruit"),
        ("GUITAR", "A musical instrument"),
        ("PLANET", "Earth is one"),
        ("MARKET", "Place to buy things")
    ],
    "hard": [
        ("JAVASCRIPT", "Web scripting language"),
        ("ASTRONOMY", "Study of stars and planets"),
        ("PSYCHOLOGY", "Study of the mind"),
        ("ALGORITHM", "Step-by-step problem solving"),
        ("EQUILIBRIUM", "A state of balance")
    ]
}

# Load and scale background image
background_image = pygame.image.load("hang.jpg")
background_image = pygame.transform.scale(background_image, (WIDTH, HEIGHT))


def draw_gallows():
    pygame.draw.line(screen, WHITE, (150, 500), (450, 500), 4)
    pygame.draw.line(screen, WHITE, (300, 500), (300, 100), 4)
    pygame.draw.line(screen, WHITE, (300, 100), (450, 100), 4)
    pygame.draw.line(screen, WHITE, (450, 100), (450, 150), 4)


def draw_hangman(status, max_wrong):
    if status > 0:
        pygame.draw.circle(screen, WHITE, (450, 180), 30, 3)  # Head
    if status > 1:
        pygame.draw.line(screen, WHITE, (450, 210), (450, 300), 3)  # Body
    if status > 2:
        pygame.draw.line(screen, WHITE, (450, 230), (410, 270), 3)  # Left Arm
    if status > 3:
        pygame.draw.line(screen, WHITE, (450, 230), (490, 270), 3)  # Right Arm
    if status > 4:
        pygame.draw.line(screen, WHITE, (450, 300), (410, 350), 3)  # Left Leg
    if status > 5:
        pygame.draw.line(screen, WHITE, (450, 300), (490, 350), 3)  # Right Leg
    if status == max_wrong:
        # Face (crossed eyes and sad mouth) only on last step
        pygame.draw.line(screen, WHITE, (440, 170), (445, 175), 2)
        pygame.draw.line(screen, WHITE, (445, 170), (440, 175), 2)
        pygame.draw.line(screen, WHITE, (455, 170), (460, 175), 2)
        pygame.draw.line(screen, WHITE, (460, 170), (455, 175), 2)
        pygame.draw.arc(screen, WHITE, (438, 185, 24, 15), 3.14, 0, 2)


def draw_buttons():
    for letter in letters:
        x, y, ltr, visible = letter
        if visible:
            pygame.draw.circle(screen, BUTTON_COLOR, (x, y), RADIUS)
            text = FONT_SMALL.render(ltr, True, WHITE)
            screen.blit(text, (x - text.get_width() // 2, y - text.get_height() // 2))


def display_word(secret_word, guessed):
    display = ""
    for letter in secret_word:
        display += letter + " " if letter in guessed else "_ "
    text = FONT_LARGE.render(display.strip(), True, WHITE)
    screen.blit(text, (WIDTH / 2 - text.get_width() / 2, 400))


def display_hint(hint):
    text = FONT_MEDIUM.render(f"Hint: {hint}", True, WHITE)
    screen.blit(text, (WIDTH / 2 - text.get_width() / 2, 50))


def draw_end_screen(message, restart_rect, quit_rect, mouse_pos):
    # Draw semi-transparent overlay
    overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    overlay.fill(OVERLAY_COLOR)
    screen.blit(overlay, (0, 0))

    # Draw message box
    box_width, box_height = 700, 300
    box_x = WIDTH // 2 - box_width // 2
    box_y = HEIGHT // 2 - box_height // 2
    pygame.draw.rect(screen, BLACK, (box_x, box_y, box_width, box_height), border_radius=15)
    pygame.draw.rect(screen, WHITE, (box_x, box_y, box_width, box_height), 4, border_radius=15)

    # Draw message text
    msg_text = FONT_LARGE.render(message, True, RED)
    screen.blit(msg_text, (WIDTH // 2 - msg_text.get_width() // 2, box_y + 50))

    # Draw buttons inside the box
    # Restart Button
    if restart_rect.collidepoint(mouse_pos):
        pygame.draw.rect(screen, BUTTON_HOVER, restart_rect, border_radius=12)
    else:
        pygame.draw.rect(screen, BUTTON_COLOR, restart_rect, border_radius=12)
    restart_text = FONT_MEDIUM.render("Restart", True, WHITE)
    screen.blit(restart_text, (restart_rect.x + restart_rect.width // 2 - restart_text.get_width() // 2,
                               restart_rect.y + restart_rect.height // 2 - restart_text.get_height() // 2))

    # Quit Button
    if quit_rect.collidepoint(mouse_pos):
        pygame.draw.rect(screen, BUTTON_HOVER, quit_rect, border_radius=12)
    else:
        pygame.draw.rect(screen, BUTTON_COLOR, quit_rect, border_radius=12)
    quit_text = FONT_MEDIUM.render("Quit", True, WHITE)
    screen.blit(quit_text, (quit_rect.x + quit_rect.width // 2 - quit_text.get_width() // 2,
                           quit_rect.y + quit_rect.height // 2 - quit_text.get_height() // 2))


def show_home_screen():
    screen.blit(background_image, (0, 0))
    title = FONT_LARGE.render("Welcome to Hangman Game", True, WHITE)
    screen.blit(title, (WIDTH / 2 - title.get_width() / 2, 180))

    button_rect = pygame.Rect(WIDTH / 2 - 100, 300, 200, 70)
    pygame.draw.rect(screen, BUTTON_COLOR, button_rect, border_radius=12)
    text = FONT_MEDIUM.render("Start Game", True, WHITE)
    screen.blit(text, (
        button_rect.x + button_rect.width / 2 - text.get_width() / 2,
        button_rect.y + 20))

    pygame.display.update()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                mx, my = pygame.mouse.get_pos()
                if button_rect.collidepoint(mx, my):
                    return


def choose_difficulty():
    screen.blit(background_image, (0, 0))
    title = FONT_LARGE.render("Choose Difficulty", True, WHITE)
    screen.blit(title, (WIDTH / 2 - title.get_width() / 2, 150))

    options = ["Easy", "Medium", "Hard"]
    buttons = []
    for i, option in enumerate(options):
        rect = pygame.Rect(WIDTH / 2 - 100, 250 + i * 80, 200, 60)
        pygame.draw.rect(screen, BUTTON_COLOR, rect, border_radius=8)
        text = FONT_MEDIUM.render(option, True, WHITE)
        screen.blit(text, (rect.x + rect.width / 2 - text.get_width() / 2, rect.y + 15))
        buttons.append((rect, option.lower()))

    pygame.display.update()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                mx, my = pygame.mouse.get_pos()
                for rect, diff in buttons:
                    if rect.collidepoint(mx, my):
                        return diff


def main():
    global letters
    show_home_screen()
    difficulty = choose_difficulty()

    secret_word, hint = random.choice(word_data[difficulty])
    guessed = []
    hangman_status = 0

    MAX_WRONG_GUESSES = {
        "easy": 8,
        "medium": 7,
        "hard": 6
    }[difficulty]

    for letter in letters:
        letter[3] = True

    run = True
    game_over = False
    end_message = ""
    while run:
        screen.blit(background_image, (0, 0))
        draw_gallows()
        draw_hangman(hangman_status, MAX_WRONG_GUESSES)
        display_hint(hint)
        display_word(secret_word, guessed)
        draw_buttons()

        if game_over:
            # Prepare rectangles for buttons inside message box
            box_width, box_height = 700, 300
            box_x = WIDTH // 2 - box_width // 2
            box_y = HEIGHT // 2 - box_height // 2

            restart_rect = pygame.Rect(box_x + 100, box_y + 200, 200, 60)
            quit_rect = pygame.Rect(box_x + 400, box_y + 200, 200, 60)

            mouse_pos = pygame.mouse.get_pos()
            draw_end_screen(end_message, restart_rect, quit_rect, mouse_pos)

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                mx, my = pygame.mouse.get_pos()

                if not game_over:
                    for letter in letters:
                        x, y, ltr, visible = letter
                        if visible:
                            dis = ((x - mx) ** 2 + (y - my) ** 2) ** 0.5
                            if dis < RADIUS:
                                letter[3] = False
                                guessed.append(ltr)
                                if ltr not in secret_word:
                                    hangman_status += 1
                else:
                    # Check if Restart or Quit clicked inside message box
                    if restart_rect.collidepoint(mx, my):
                        return  # Restart game (main loop called again)
                    if quit_rect.collidepoint(mx, my):
                        pygame.quit()
                        sys.exit()

        if not game_over:
            won = all(letter in guessed for letter in secret_word)
            if won:
                end_message = "Congratulations! You won!"
                game_over = True

            if hangman_status >= MAX_WRONG_GUESSES:
                end_message = f"Game Over! Word was: {secret_word}"
                game_over = True


if __name__ == "__main__":
    while True:
        main()
