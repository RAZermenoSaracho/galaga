from ship import Ship
import math


def create_aliens(window, colors, aliens_data):
    """Create aliens starting outside the screen and gradually move them in."""
    aliens = []
    for row in range(aliens_data['n_rows']):  # Loop through rows
        for col in range(aliens_data['n_columns']):  # Loop through columns
            pos_x = aliens_data['start_x'] + col * (aliens_data['space'] + aliens_data['alien_width'])  # Calculate x position
            initial_y = -aliens_data['alien_width']  # Start above the screen
            final_y = aliens_data['start_y'] + row * aliens_data['spacing_y']  # Calculate final y position

            alien = Alien(
                aliens_data['wiggle_limit'],
                window,
                colors['black'],
                pos_x,
                initial_y,
                shoot_delay=aliens_data['shoot_delay'],
                width=aliens_data['alien_width'],
                height=aliens_data['alien_width'],
                image_path=aliens_data['image_path'],
                bullet_img=aliens_data['bullet_img']
            )
            alien.final_y = final_y  # Set the target position as an attribute
            aliens.append(alien)
    return aliens


class Alien(Ship):
    def __init__(self, wiggle_limit, window, color, x, y, shoot_delay, width=40, height=40, image_path=None, bullet_img=None):
        super().__init__(window, color, x, y, shoot_delay, width, height, image_path, bullet_img)
        self.xstart = x
        self.ystart = y
        self.final_y = None  # To define the target y-position when entering the screen
        self.horizontal_step = 1
        self.vertical_step = 1
        self.wiggle_limit = wiggle_limit
        self.current_wiggle = 0
        self.entering_screen = True  # Flag to manage entry animation

    def move(self, level, direction=1):
        """Moves the alien based on the current level."""
        if self.entering_screen:
            # Move the alien downward until it reaches its final position
            if self.y < self.final_y:
                self.y += 2  # Adjust the speed of entry as needed
                self.rect.update(self.x, self.y, self.width, self.height)
            else:
                self.entering_screen = False  # Stop entering once in position
                self.ystart = self.final_y  # Update ystart to its new in-screen position
        else:
            # Perform wiggle or movement based on the level
            if level == 1:
                # Horizontal wiggle only
                if self.x <= (self.xstart - self.wiggle_limit) or self.x >= (self.xstart + self.wiggle_limit):
                    self.horizontal_step *= -1  # Reverse horizontal direction
                self.x += self.horizontal_step
                self.rect.left = self.x

            elif level == 2:
                # Diagonal wiggle
                if self.x <= (self.xstart - self.wiggle_limit) or self.x >= (self.xstart + self.wiggle_limit):
                    self.horizontal_step *= -1  # Reverse horizontal direction
                self.x += self.horizontal_step

                if self.y <= (self.ystart - self.wiggle_limit) or self.y >= (self.ystart + self.wiggle_limit):
                    self.vertical_step *= -1  # Reverse vertical direction
                self.y += self.vertical_step

                self.rect.left = self.x
                self.rect.top = self.y

            elif level == 3:
                # Circular movement with sinusoidal wiggle
                self.current_wiggle += direction * self.horizontal_step
                self.x = self.xstart + math.sin(self.current_wiggle / self.wiggle_limit * math.pi * 2) * self.wiggle_limit
                self.y = self.ystart + math.cos(self.current_wiggle / self.wiggle_limit * math.pi * 2) * self.wiggle_limit

                self.rect.left = self.x
                self.rect.top = self.y

        # Draw the updated position
        self.draw()
