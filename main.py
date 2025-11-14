from ship import *
from bullet import *
from obstacle import *
from alien import *
from game import *

import pygame
from pygame.locals import *


COLORS = {
    'black': (0, 0, 0),
    'white': (255, 255, 255),
    'green': (0, 255, 0),
    'blue': (0, 0, 255),
    'red': (255, 0, 0)
}

WINDOW_WIDTH = 640
WINDOW_HEIGHT = 480
FRAMES_PER_SECOND = 30
N_PIXELS_TO_MOVE = 5
LAST_SHOT_TIME = 0
LAST_ALIEN_SHOT_TIME = 0  # Global variable to track the last shot time
LEVEL = 1
BULLET_SPEED = 1
SHOOT_DELAY = 1000  # Delay between shots in milliseconds (1 second)

# Initialize Pygame
pygame.init()
window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
clock = pygame.time.Clock()
# Initialize the font
pygame.font.init()  # Initialize the font module
font = pygame.font.Font(None, 36)  # None uses the default font, 36 is the font size

# Load assets
# Load the video using OpenCV
video_path = "./images/space_background.mov"

hitSound = pygame.mixer.Sound('sounds/explosion.mp3')
hitSound.set_volume(1.0)
shootSound = pygame.mixer.Sound('sounds/laser-shot.mp3')
shootSound.set_volume(1.0)
pygame.mixer.music.load('sounds/background.mp3')
pygame.mixer.music.set_volume(0.09)
pygame.mixer.music.play(-1, 0.0)

# Initialize variables

heroX = WINDOW_WIDTH // 2
heroY = WINDOW_HEIGHT - 60
hero = Ship(window, COLORS['black'], heroX, heroY, shoot_delay=SHOOT_DELAY, image_path="./images/hero.png", bullet_img='./images/hero_bullet.png')

# Initialize obstacles
obstacles = []
for n in range(4):
    pos_x = (n + 1) * (WINDOW_WIDTH // 5)
    pos_y = 320
    obstacle = Square(window, COLORS['black'], pos_x, pos_y, image_path="./images/asteroid.png")
    obstacles.append(obstacle)

# Constants
n_columns = 4  # Number of aliens per row
n_rows = 3     # Number of rows of aliens
alien_width = 40  # Assume alien width
window_margin = 10  # Margin between the aliens and the window edges

# Calculate spacing (space between alien columns)
space = (WINDOW_WIDTH - 2 * window_margin - n_columns * alien_width) // (n_columns + 1)
start_x = window_margin + space  # Starting x-position for the first alien column
start_y = 100  # Starting y-position for the first row
spacing_y = 40  # Vertical spacing between rows
wiggle_limit = space  # Wiggle limit equal to the calculated space

# Aliens data
aliens_data = {
    'alien_width': alien_width,
    'n_columns': n_columns,
    'n_rows': n_rows,
    'space': space,
    'spacing_y': spacing_y,
    'start_x': start_x,
    'start_y': start_y,
    'wiggle_limit': wiggle_limit,
    'image_path': './images/alien.png',
    'bullet_img': './images/alien_bullet.png',
    'shoot_delay': SHOOT_DELAY
}

game(
    window=window,
    clock=clock,
    window_width=WINDOW_WIDTH,
    window_height=WINDOW_HEIGHT,
    frames_per_second=FRAMES_PER_SECOND,
    initial_bullet_speed=BULLET_SPEED,
    initial_level=LEVEL,
    initial_shoot_delay=SHOOT_DELAY,
    n_pixels_to_move=N_PIXELS_TO_MOVE,
    font=font,
    shootSound=shootSound,
    hitSound=hitSound,
    hero=hero,
    aliens_data=aliens_data,
    obstacles=obstacles,
    colors=COLORS,
    video_path=video_path
)
