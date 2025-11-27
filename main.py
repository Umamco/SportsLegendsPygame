import pygame
import time
import random
import sys
import json
import os

# ----------------------------- HIGHSCORE HELPERS -----------------------------
HIGHSCORE_FILE = "highscore.json"


def load_high_score():
    if not os.path.exists(HIGHSCORE_FILE):
        return {"high_score": 0, "player": "N/A", "medal": "None"}
    with open(HIGHSCORE_FILE, "r") as f:
        return json.load(f)


def save_high_score(score, player_name, medal_type):
    data = {
        "high_score": score,
        "player": player_name,
        "medal": medal_type
    }
    with open(HIGHSCORE_FILE, "w") as f:
        json.dump(data, f, indent=4)


# ----------------------------- PYGAME INIT -----------------------------
pygame.init()

# ----------------------------- SCREEN SETTINGS -----------------------------
WIDTH, HEIGHT = 900, 600
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Sports Legends Guessing Game")
CLOCK = pygame.time.Clock()
FPS = 60

# ----------------------------- COLORS & FONTS -----------------------------
WHITE = (255, 255, 255)
GRAY = (180, 180, 180)
BLACK = (20, 20, 30)
BLUE = (70, 70, 140)
BLUE_HOVER = (110, 110, 200)
GREEN = (0, 180, 0)
RED = (180, 0, 0)
YELLOW = (255, 215, 0)
BRONZE = (205, 127, 50)

TITLE_FONT = pygame.font.SysFont("arial", 48, bold=True)
BUTTON_FONT = pygame.font.SysFont("arial", 28, bold=True)
INFO_FONT = pygame.font.SysFont("arial", 22)

# GLOBAL VARIABLE FOR PLAYER NAME
player_name = ""


# ----------------------------- NAME ENTRY SCREEN -----------------------------
# ----------------------------- NAME ENTRY SCREEN -----------------------------
class NameEntryScreen:
    def __init__(self):
        self.player_name = ""
        self.active = True  # Track text focus

        # Input and Button
        self.input_rect = pygame.Rect(250, 250, 400, 55)
        self.start_btn = pygame.Rect(350, 360, 200, 60)

        # Fonts
        self.title_font = pygame.font.SysFont("arial", 48, bold=True)
        self.input_font = pygame.font.SysFont("arial", 30)
        self.button_font = pygame.font.SysFont("arial", 28, bold=True)

    def draw_text(self, text, font, color, x, y):
        label = font.render(text, True, color)
        rect = label.get_rect(center=(x, y))
        SCREEN.blit(label, rect)

    def draw(self):
        SCREEN.fill((20, 28, 60))  # Elegant dark navy background

        # Title
        self.draw_text("Welcome to Sports Legends Quiz!",
                       self.title_font, YELLOW, WIDTH // 2, 120)

        # Input Label
        self.draw_text("Enter Your Name", INFO_FONT,
                       WHITE, WIDTH // 2, 200)

        mouse_pos = pygame.mouse.get_pos()

        # ------- Input Box with Focus Highlight --------
        border_color = YELLOW if self.active else WHITE
        pygame.draw.rect(SCREEN, (0, 0, 0), self.input_rect.inflate(6, 6), border_radius=12)  # Shadow
        pygame.draw.rect(SCREEN, border_color, self.input_rect, 3, border_radius=12)
        pygame.draw.rect(SCREEN, WHITE, self.input_rect.inflate(-4, -4), border_radius=12)

        # Placeholder or Username
        text_surface = self.input_font.render(
            self.player_name if self.player_name else "Type your name...",
            True, BLACK
        )
        SCREEN.blit(text_surface, (self.input_rect.x + 10, self.input_rect.y + 12))

        # ------- Continue Button --------
        if self.start_btn.collidepoint(mouse_pos):
            color = BLUE_HOVER
            border_color = YELLOW
        else:
            color = BLUE
            border_color = WHITE

        # Shadow
        shadow = self.start_btn.copy()
        shadow.x += 4
        shadow.y += 4
        pygame.draw.rect(SCREEN, (0, 0, 0), shadow, border_radius=12)

        pygame.draw.rect(SCREEN, color, self.start_btn, border_radius=12)
        pygame.draw.rect(SCREEN, border_color, self.start_btn, 3, border_radius=12)

        self.draw_text("Continue", self.button_font, WHITE,
                       self.start_btn.centerx, self.start_btn.centery)

        pygame.display.flip()

    def run(self):
        global player_name
        while True:
            self.draw()
            for event in pygame.event.get():

                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                # Click inside input box to activate typing
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if self.input_rect.collidepoint(event.pos):
                        self.active = True
                    else:
                        self.active = False

                    if self.start_btn.collidepoint(event.pos) and self.player_name.strip():
                        player_name = self.player_name.strip()
                        return

                # Keyboard typing
                if event.type == pygame.KEYDOWN and self.active:
                    if event.key == pygame.K_BACKSPACE:
                        self.player_name = self.player_name[:-1]
                    elif event.key == pygame.K_RETURN and self.player_name.strip():
                        player_name = self.player_name.strip()
                        return
                    else:
                        if len(self.player_name) < 18 and event.unicode.isprintable():
                            self.player_name += event.unicode


# ----------------------------- MENU SCREEN -----------------------------
class MenuScreen:
    def __init__(self):
        self.selected_category = None
        self.show_warning = False

        # Adjusted button width, height, and positions (moved up by 20px)
        self.buttons = [
            {"text": "🎾 Tennis", "category": "tennis",
             "rect": pygame.Rect(325, 170, 250, 50)},
            {"text": "⚽ Premier League", "category": "premier_league",
             "rect": pygame.Rect(325, 235, 250, 50)},
            {"text": "🏃 Athletics", "category": "athletics",
             "rect": pygame.Rect(325, 300, 250, 50)},
            {"text": "▶ Start Game", "action": "start",
             "rect": pygame.Rect(325, 370, 250, 50)},
            {"text": "❌ Quit", "action": "quit",
             "rect": pygame.Rect(325, 435, 250, 50)},
        ]

        # Slightly smaller fonts
        self.title_font = pygame.font.SysFont("arial", 40, bold=True)
        self.button_font = pygame.font.SysFont("arial", 20, bold=True)
        self.info_font = pygame.font.SysFont("arial", 16)

    def draw_text(self, text, font, color, center_x, center_y):
        label = font.render(text, True, color)
        rect = label.get_rect(center=(center_x, center_y))
        SCREEN.blit(label, rect)

    def draw(self):
        SCREEN.fill((15, 22, 40))  # Sleek dark background

        # === Header (Always at the top) ===
        self.draw_text(
            "Sports Legends Guessing Game",
            TITLE_FONT, YELLOW,
            WIDTH // 2, 60  # Fixed high position
        )

        mouse_pos = pygame.mouse.get_pos()

        # === Selected Category (Below Header, Never overlapping) ===
        if self.selected_category:
            pygame.draw.rect(
                SCREEN, (40, 60, 90),
                pygame.Rect((WIDTH - 300)//2, 110, 300, 40),  # Positioned safely
                border_radius=8
            )
            self.draw_text(
                f"Selected: {self.selected_category.replace('_', ' ').title()}",
                INFO_FONT, YELLOW,
                WIDTH // 2, 130
            )

        # === Warning Message (if any) ===
        if self.show_warning:
            self.draw_text(
                "⚠ Please select a category before starting!",
                INFO_FONT, RED,
                WIDTH // 2, 155
            )

        # === Buttons (Moved lower to avoid covering header) ===
        for btn in self.buttons:
            rect = btn["rect"]

            # Shadow
            shadow_rect = rect.copy()
            shadow_rect.x += 4
            shadow_rect.y += 4
            pygame.draw.rect(SCREEN, (0, 0, 0), shadow_rect, border_radius=10)

            # Hover effect
            if rect.collidepoint(mouse_pos):
                color = BLUE_HOVER
                border_color = YELLOW
            else:
                color = BLUE
                border_color = WHITE

            pygame.draw.rect(SCREEN, color, rect, border_radius=10)
            pygame.draw.rect(SCREEN, border_color, rect, 2, border_radius=10)

            self.draw_text(btn["text"], BUTTON_FONT, WHITE,
                        rect.centerx, rect.centery)

        # === Footer (Always visible) ===
        pygame.draw.rect(SCREEN, (10, 10, 20), pygame.Rect(0, HEIGHT - 40, WIDTH, 40))
        self.draw_text(
            "Ⓒ 2025 Sports Legends Game | Developed by Amin Umar",
            INFO_FONT, GRAY,
            WIDTH // 2, HEIGHT - 20
        )

        pygame.display.flip()


    def handle_events(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            for btn in self.buttons:
                if btn["rect"].collidepoint(event.pos):

                    # Select Category
                    if "category" in btn:
                        self.selected_category = btn["category"]
                        self.show_warning = False
                        return None

                    # Start Game
                    if btn.get("action") == "start":
                        if self.selected_category:
                            return "start_game"
                        else:
                            self.show_warning = True

                    # Quit Game
                    if btn.get("action") == "quit":
                        pygame.quit()
                        sys.exit()
        return None

# ----------------------------- CATEGORY SCREEN (QUESTION COUNT) -----------------------------
class CategoryScreen:
    def __init__(self):
        self.width, self.height = SCREEN.get_size()
        self.question_count = 10  # Default

        # Option buttons
        self.options = [
            {"text": "5 Questions", "value": 5,
             "rect": pygame.Rect(200, 250, 200, 60)},
            {"text": "10 Questions", "value": 10,
             "rect": pygame.Rect(500, 250, 200, 60)},
            {"text": "15 Questions", "value": 15,
             "rect": pygame.Rect(200, 330, 200, 60)},
            {"text": "20 Questions", "value": 20,
             "rect": pygame.Rect(500, 330, 200, 60)},
        ]

        # Start button
        self.start_btn = pygame.Rect(self.width // 2 - 150, 430, 300, 70)

        # Fonts
        self.title_font = pygame.font.SysFont("arial", 42, bold=True)
        self.option_font = pygame.font.SysFont("arial", 26, bold=True)
        self.button_font = pygame.font.SysFont("arial", 30, bold=True)

    def draw_text(self, text, font, color, x, y):
        label = font.render(text, True, color)
        rect = label.get_rect(center=(x, y))
        SCREEN.blit(label, rect)

    def draw(self):
        SCREEN.fill((18, 24, 48))

        # Title
        self.draw_text("Choose Number of Questions",
                       self.title_font, YELLOW, self.width // 2, 120)

        mouse_pos = pygame.mouse.get_pos()

        # Draw options
        for opt in self.options:
            rect = opt["rect"]

            # Shadow
            shadow = rect.copy()
            shadow.x += 4
            shadow.y += 4
            pygame.draw.rect(SCREEN, (0, 0, 0), shadow, border_radius=12)

            # Hover & Selection Effect
            if rect.collidepoint(mouse_pos):
                color = BLUE_HOVER
                border_color = YELLOW
            elif self.question_count == opt["value"]:
                color = (0, 140, 0)  # Selected Green
                border_color = WHITE
            else:
                color = BLUE
                border_color = WHITE

            pygame.draw.rect(SCREEN, color, rect, border_radius=12)
            pygame.draw.rect(SCREEN, border_color, rect, 3, border_radius=12)
            self.draw_text(opt["text"], self.option_font, WHITE,
                           rect.centerx, rect.centery)

        # Start button with shadow
        shadow_btn = self.start_btn.copy()
        shadow_btn.x += 4
        shadow_btn.y += 4
        pygame.draw.rect(SCREEN, (0, 0, 0), shadow_btn, border_radius=12)

        start_color = GREEN if not self.start_btn.collidepoint(mouse_pos) else BLUE_HOVER
        pygame.draw.rect(SCREEN, start_color, self.start_btn, border_radius=12)
        pygame.draw.rect(SCREEN, WHITE, self.start_btn, 3, border_radius=12)
        self.draw_text("Start ▶", self.button_font, WHITE,
                       self.start_btn.centerx, self.start_btn.centery)

        pygame.display.flip()

    def run(self):
        while True:
            self.draw()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    mouse_pos = event.pos
                    # Select question amount
                    for opt in self.options:
                        if opt["rect"].collidepoint(mouse_pos):
                            self.question_count = opt["value"]

                    # Confirm selection
                    if self.start_btn.collidepoint(mouse_pos):
                        return self.question_count

# ----------------------------- RESULTS SCREEN -----------------------------
# ----------------------------- RESULTS SCREEN -----------------------------
class ResultsScreen:
    def __init__(self, score, correct_answers, total_questions, hints_used):
        self.width, self.height = SCREEN.get_size()
        self.score = score
        self.correct_answers = correct_answers
        self.total_questions = total_questions
        self.hints_used = hints_used
        self.accuracy = round((correct_answers / total_questions) * 100, 1)

        # Fonts
        self.title_font = pygame.font.SysFont("arial", 48, bold=True)
        self.text_font = pygame.font.SysFont("arial", 28)
        self.btn_font = pygame.font.SysFont("arial", 26, bold=True)
        self.footer_font = pygame.font.SysFont("arial", 18, bold=False)

        # Medal logic
        if self.accuracy >= 90:
            self.medal_type = "Gold"
        elif self.accuracy >= 70:
            self.medal_type = "Silver"
        elif self.accuracy >= 50:
            self.medal_type = "Bronze"
        else:
            self.medal_type = "None"

        medal_display = {
            "Gold": ("🥇 Gold Medal - Outstanding!", YELLOW),
            "Silver": ("🥈 Silver Medal - Great Job!", GRAY),
            "Bronze": ("🥉 Bronze Medal - Good Effort!", BRONZE),
            "None": ("❌ No Medal - Keep Practicing!", RED)
        }

        self.medal_text, self.medal_color = medal_display[self.medal_type]

        # Buttons
        self.play_again_btn = pygame.Rect(self.width // 2 - 270, 430, 200, 60)
        self.menu_btn = pygame.Rect(self.width // 2 - 50, 430, 200, 60)
        self.quit_btn = pygame.Rect(self.width // 2 + 170, 430, 200, 60)

    def draw_text(self, text, font, color, center_x, center_y):
        label = font.render(text, True, color)
        rect = label.get_rect(center=(center_x, center_y))
        SCREEN.blit(label, rect)

    def draw(self):
        SCREEN.fill((15, 15, 30))

        # Header
        self.draw_text("🏁 Game Over!", self.title_font,
                       WHITE, self.width // 2, 70)

        # Personalized message
        self.draw_text(f"Well played, {player_name}!", self.text_font,
                       YELLOW, self.width // 2, 130)

        # Organized score display
        base_y = 170
        line_gap = 45

        self.draw_text(f"Score: {self.score}", self.text_font, GREEN, self.width // 2, base_y)
        self.draw_text(f"Correct Answers: {self.correct_answers}/{self.total_questions}", 
                    self.text_font, WHITE, self.width // 2, base_y + line_gap)
        self.draw_text(f"Accuracy: {self.accuracy}%", self.text_font, YELLOW, self.width // 2, base_y + line_gap*2)
        self.draw_text(f"Hints Used: {self.hints_used}", self.text_font, GRAY, self.width // 2, base_y + line_gap*3)

        # Medal Display
        self.draw_text(self.medal_text, self.text_font, self.medal_color, 
                    self.width // 2, base_y + line_gap*4)

        # High Score Display
        high_data = load_high_score()
        self.draw_text(
            f"🏆 High Score: {high_data['high_score']} ({high_data['player']})",
            self.text_font, YELLOW,
            self.width // 2, base_y + line_gap*5
        )

        # Buttons with hover and shadow
        for btn_rect, label in [
            (self.play_again_btn, "Play Again"),
            (self.menu_btn, "Menu"),
            (self.quit_btn, "Exit")
        ]:
            shadow = btn_rect.copy()
            shadow.x += 4
            shadow.y += 4
            pygame.draw.rect(SCREEN, (0, 0, 0), shadow, border_radius=12)

            color = BLUE_HOVER if btn_rect.collidepoint(pygame.mouse.get_pos()) else BLUE
            pygame.draw.rect(SCREEN, color, btn_rect, border_radius=12)
            pygame.draw.rect(SCREEN, WHITE, btn_rect, 3, border_radius=12)
            self.draw_text(label, self.btn_font, WHITE,
                        btn_rect.centerx, btn_rect.centery)

        # 👇 Footer (aligned bottom, centered, professional)
        self.draw_text("Developed by Amin Umar (Jack)  |  Sports Legends v1.0",
                       self.footer_font, GRAY, self.width // 2, self.height - 30)

        pygame.display.flip()

    def run(self):
        # High score logic
        high_data = load_high_score()
        if self.score > high_data["high_score"]:
            save_high_score(self.score, player_name, self.medal_type)

        while True:
            self.draw()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                if event.type == pygame.MOUSEBUTTONDOWN:
                    mouse_pos = event.pos
                    if self.play_again_btn.collidepoint(mouse_pos):
                        return "play_again"
                    if self.menu_btn.collidepoint(mouse_pos):
                        return "menu"
                    if self.quit_btn.collidepoint(mouse_pos):
                        pygame.quit()
                        sys.exit()

# ----------------------------- GAME SCREEN -----------------------------
class GameScreen:
    def __init__(self, category, question_count):
        self.category = category
        self.width, self.height = SCREEN.get_size()
        self.max_questions = question_count

        # Load questions from questions.json
        json_path = os.path.join(os.path.dirname(__file__), "questions.json")
        with open(json_path, "r") as f:
            data = json.load(f)

        all_questions = data.get(self.category, [])
        random.shuffle(all_questions)
        self.questions = all_questions[: self.max_questions]

        # Game state
        self.index = 0
        self.score = 0
        self.correct_answers = 0
        self.hints_used = 0
        self.time_limit = 25
        self.question_start_time = time.time()
        self.hint_penalty = 3
        self.user_answer = ""

        # UI elements
        self.input_rect = pygame.Rect(200, 420, 400, 45)
        self.submit_btn = pygame.Rect(200, 480, 180, 50)
        self.hint_btn = pygame.Rect(420, 480, 180, 50)

        self.hint_text = "Hint: (Not used)"
        self.hint_used = False

        # Fonts
        self.font_large = pygame.font.SysFont("arial", 34, bold=True)
        self.font_medium = pygame.font.SysFont("arial", 28)
        self.font_small = pygame.font.SysFont("arial", 22)

        # Feedback system
        self.feedback_text = ""
        self.feedback_color = None
        self.feedback_time = 0  # Track feedback duration
        self.feedback_duration = 1.2  # seconds before auto-next
        self.waiting_feedback = False

    def get_time_left(self):
        elapsed = time.time() - self.question_start_time
        return max(0, int(self.time_limit - elapsed))

    def draw_text(self, text, font, color, x, y, center=True):
        label = font.render(text, True, color)
        rect = label.get_rect(center=(x, y)) if center else (x, y)
        SCREEN.blit(label, rect)

    def draw(self):
        SCREEN.fill((15, 22, 40))  # Premium dark background

        current_q = self.questions[self.index]
        mouse_pos = pygame.mouse.get_pos()

        # --- Clue Box ---
        clue_rect = pygame.Rect(self.width // 2 - 350, 80, 700, 80)
        pygame.draw.rect(SCREEN, (30, 40, 70), clue_rect, border_radius=15)
        pygame.draw.rect(SCREEN, YELLOW, clue_rect, 3, border_radius=15)
        self.draw_text(f"Clue: {current_q['achievement']}", self.font_medium, WHITE,
                    self.width // 2, 120)

        # --- Timer & Score Box ---
        info_rect = pygame.Rect(self.width // 2 - 350, 180, 700, 60)
        pygame.draw.rect(SCREEN, (25, 35, 65), info_rect, border_radius=15)

        # Timer color change when ≤5 seconds
        timer_color = RED if self.get_time_left() <= 5 else YELLOW
        self.draw_text(f"⏳ {self.get_time_left()}s", self.font_medium, timer_color,
                    self.width // 2 - 200, 210)
        self.draw_text(f"Score: {self.score}", self.font_medium, GREEN,
                    self.width // 2 + 200, 210)

        # --- Input Box ---
        pygame.draw.rect(SCREEN, WHITE, self.input_rect, 3, border_radius=10)
        input_display = self.user_answer or "Type full name..."
        self.draw_text(input_display, self.font_small, WHITE,
                    self.input_rect.centerx, self.input_rect.centery)

        # --- Hint Button ---
        hint_color = BLUE_HOVER if self.hint_btn.collidepoint(mouse_pos) else BLUE
        pygame.draw.rect(SCREEN, hint_color, self.hint_btn, border_radius=10)
        pygame.draw.rect(SCREEN, WHITE, self.hint_btn, 2, border_radius=10)
        self.draw_text("Hint", self.font_small, WHITE,
                    self.hint_btn.centerx, self.hint_btn.centery)

        # --- Submit Button ---
        submit_color = BLUE_HOVER if self.submit_btn.collidepoint(mouse_pos) else BLUE
        pygame.draw.rect(SCREEN, submit_color, self.submit_btn, border_radius=10)
        pygame.draw.rect(SCREEN, WHITE, self.submit_btn, 2, border_radius=10)
        self.draw_text("Submit", self.font_small, WHITE,
                    self.submit_btn.centerx, self.submit_btn.centery)

        # --- Dynamic Hint Display Below ---
        self.draw_text(self.hint_text, self.font_small, YELLOW,
                    self.width // 2, 360)

        pygame.display.flip()


    # ---------- Game Logic ----------
    def finish_game(self):
        result_screen = ResultsScreen(
            score=self.score,
            correct_answers=self.correct_answers,
            total_questions=len(self.questions),
            hints_used=self.hints_used
        )
        return result_screen.run()  # "play_again" or "menu"

    def next_question(self):
        self.index += 1
        self.question_start_time = time.time()
        self.hint_used = False
        self.hint_text = "Hint: (Not used)"
        self.user_answer = ""

        if self.index >= len(self.questions):
            return self.finish_game()
        return None

    def handle_submit(self):
        if self.waiting_feedback:  # Prevent multiple clicks
            return None

        correct_answer = self.questions[self.index]['name']

        if self.user_answer.strip().lower() == correct_answer.lower():
            self.correct_answers += 1
            earned_points = 10 if not self.hint_used else max(0, 10 - self.hint_penalty)
            self.score += max(0, earned_points)

            self.feedback_text = f"Correct! +{earned_points} points"
            self.feedback_color = GREEN
        else:
            self.feedback_text = f"Incorrect! Answer: {correct_answer}"
            self.feedback_color = RED

        # Start feedback timer
        self.waiting_feedback = True
        self.feedback_time = time.time()

        return None


    def show_hint(self):
        if not self.hint_used:
            answer = self.questions[self.index]['name']
            self.hint_text = f"Hint: Starts with {answer[0]}"
            self.hint_used = True
            self.hints_used += 1

    def run(self):
        while True:
            self.draw()

            # Display feedback before moving to next question
            if self.waiting_feedback:
                if time.time() - self.feedback_time >= self.feedback_duration:
                    self.waiting_feedback = False
                    action = self.next_question()
                    if action:
                        return action
                continue

            # Auto skip if time ends (only when not waiting for feedback)
            if self.get_time_left() <= 0:
                action = self.next_question()
                if action:
                    return action

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_BACKSPACE:
                        self.user_answer = self.user_answer[:-1]
                    elif event.key == pygame.K_RETURN:
                        action = self.handle_submit()
                        if action:
                            return action
                    else:
                        self.user_answer += event.unicode

                if event.type == pygame.MOUSEBUTTONDOWN:
                    mouse_pos = event.pos
                    if self.submit_btn.collidepoint(mouse_pos):
                        action = self.handle_submit()
                        if action:
                            return action
                    if self.hint_btn.collidepoint(mouse_pos):
                        self.show_hint()


# ----------------------------- MAIN GAME LOOP -----------------------------
def main():
    # Step 1: Ask for player name
    name_screen = NameEntryScreen()
    name_screen.run()

    while True:
        menu = MenuScreen()
        state = "menu"

        while state == "menu":
            SCREEN.fill(BLACK)
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                action = menu.handle_events(event)
                if action == "start_game":
                    # Choose number of questions
                    category_screen = CategoryScreen()
                    question_count = category_screen.run()

                    # Start game
                    print(f"Game Starting with category: {menu.selected_category}, "
                          f"{question_count} questions")

                    game_screen = GameScreen(menu.selected_category, question_count)
                    result = game_screen.run()

                    # After game, regardless of result, go back to main menu
                    state = "menu"

            if state == "menu":
                menu.draw()

            pygame.display.flip()
            CLOCK.tick(FPS)


# ----------------------------- RUN APP -----------------------------
if __name__ == "__main__":
    main()
