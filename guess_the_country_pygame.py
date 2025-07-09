import pygame
import csv
import io

# Initialize Pygame
pygame.init()

# Window settings
WINDOW_WIDTH = 600
WINDOW_HEIGHT = 400
window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Guess the Country")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 128, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
GRAY = (200, 200, 200)

font = pygame.font.SysFont('arial', 24)

csv_data = """Country,In Europe?,Landlocked?,Population > 50M?,English Official Language?,Island Nation?,Southern Hemisphere?
Germany,Yes,No,Yes,No,No,No
Switzerland,Yes,Yes,No,No,No,No
United Kingdom,Yes,No,Yes,Yes,Yes,No
Iceland,Yes,No,No,No,Yes,No
Nigeria,No,No,Yes,Yes,No,Yes
Kenya,No,No,Yes,Yes,No,No
Ethiopia,No,Yes,Yes,No,No,Yes
Japan,No,No,Yes,No,Yes,No
Philippines,No,No,Yes,Yes,Yes,No
Australia,No,No,No,Yes,Yes,Yes
Brazil,No,No,Yes,No,No,Yes
United States,No,No,Yes,No,No,No
Canada,No,No,No,Yes,No,No
India,No,No,Yes,Yes,No,No
Madagascar,No,No,No,No,Yes,Yes"""

# Parse CSV data
def load_data():
    csv_file = io.StringIO(csv_data)
    reader = csv.DictReader(csv_file)
    return list(reader)


decision_tree = {
    'question': 'Is it in Europe?',
    'feature': 'In Europe?',
    'yes': {
        'question': 'Is it landlocked?',
        'feature': 'Landlocked?',
        'yes': {'countries': ['Switzerland']},
        'no': {
            'question': 'Population > 50M?',
            'feature': 'Population > 50M?',
            'yes': {
                'question': 'English official language?',
                'feature': 'English Official Language?',
                'yes': {'countries': ['United Kingdom']},
                'no': {'countries': ['Germany']}
            },
            'no': {'countries': ['Iceland']}
        }
    },
    'no': {
        'question': 'Population > 50M?',
        'feature': 'Population > 50M?',
        'yes': {
            'question': 'English official language?',
            'feature': 'English Official Language?',
            'yes': {
                'question': 'Is it an island nation?',
                'feature': 'Island Nation?',
                'yes': {'countries': ['Philippines']},
                'no': {
                    'question': 'Southern Hemisphere?',
                    'feature': 'Southern Hemisphere?',
                    'yes': {'countries': ['Nigeria']},
                    'no': {'countries': ['Kenya', 'India']}
                }
            },
            'no': {
                'question': 'Is it an island nation?',
                'feature': 'Island Nation?',
                'yes': {'countries': ['Japan']},
                'no': {
                    'question': 'Southern Hemisphere?',
                    'feature': 'Southern Hemisphere?',
                    'yes': {'countries': ['Brazil', 'Ethiopia']},
                    'no': {'countries': ['United States']}
                }
            }
        },
        'no': {
            'question': 'English official language?',
            'feature': 'English Official Language?',
            'yes': {
                'question': 'Is it an island nation?',
                'feature': 'Island Nation?',
                'yes': {'countries': ['Australia']},
                'no': {'countries': ['Canada']}
            },
            'no': {'countries': ['Madagascar']}
        }
    }
}

# Button class for rendering and click detection
class Button:
    def __init__(self, text, x, y, width, height, color, text_color=BLACK):
        self.text = text
        self.rect = pygame.Rect(x, y, width, height)
        self.color = color
        self.text_color = text_color

    def draw(self, surface):
        pygame.draw.rect(surface, self.color, self.rect)
        text_surface = font.render(self.text, True, self.text_color)
        text_rect = text_surface.get_rect(center=self.rect.center)
        surface.blit(text_surface, text_rect)

    def is_clicked(self, pos):
        return self.rect.collidepoint(pos)

# Game state
current_node = decision_tree
buttons = [
    Button("Yes", 150, 300, 100, 50, GREEN, WHITE),
    Button("No", 350, 300, 100, 50, RED, WHITE)
]
play_again_button = Button("Play Again", 250, 300, 150, 50, BLUE, WHITE)
game_over = False

# Main game loop
def main():
    global current_node, game_over
    running = True
    clock = pygame.time.Clock()

    while running:
        window.fill(WHITE)

        # Draw question or result
        if not game_over:
            question_surface = font.render(current_node['question'], True, BLACK)
            question_rect = question_surface.get_rect(center=(WINDOW_WIDTH // 2, 100))
            window.blit(question_surface, question_rect)
            for button in buttons:
                button.draw(window)
        else:
            result_text = f"The country is: {', or '.join(current_node['countries'])}"
            result_surface = font.render(result_text, True, BLACK)
            result_rect = result_surface.get_rect(center=(WINDOW_WIDTH // 2, 100))
            window.blit(result_surface, result_rect)
            play_again_button.draw(window)

        # Handle events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                pos = event.pos
                if not game_over:
                    if buttons[0].is_clicked(pos):
                        current_node = current_node['yes']
                    elif buttons[1].is_clicked(pos):
                        current_node = current_node['no']
                    if 'countries' in current_node:
                        game_over = True
                elif play_again_button.is_clicked(pos):
                    current_node = decision_tree
                    game_over = False

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()

if __name__ == "__main__":
    main()