from obstacle import *
from bullet import *

class Ship(Square):
    def __init__(self, window, color, x, y, shoot_delay, width=40, height=40, image_path=None, bullet_img=None, lives=3):
        super().__init__(window, color, x, y, width, height, image_path)
        self.lives = lives
        self.bullet_img = bullet_img
        self.shoot_delay = shoot_delay

    def move(self, dx, dy):
        """Move the ship with boundary limits."""
        new_x = self.x + dx
        new_y = self.y + dy

        # Constrain movement to window boundaries
        if 0 <= new_x <= self.window.get_width() - self.width:
            self.x = new_x
        if 0 <= new_y <= self.window.get_height() - self.height:
            self.y = new_y

        self.rect.update(self.x, self.y, self.width, self.height)  # Update rect position


    def shoot(self, speed, direction, color, is_alien_bullet):
        """Create a bullet instance."""
        return Bullet(self.window, color, self.x, self.y, speed, direction, is_alien_bullet, image_path=self.bullet_img)

    def damaged(self):
        """Simulate an explosion if hit by a bullet."""
        self.color = (255, 0, 0)

