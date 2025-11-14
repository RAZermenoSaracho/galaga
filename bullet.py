from obstacle import *

def move_bullets(bullets, aliens, obstacles, hero, window_height, hitSound):
    """Move bullets and handle collisions."""
    for bullet in bullets[:]:  # Iterate while modifying the list
        bullet.move()

        # Remove bullets out of bounds
        if bullet.rect.top < 0 or bullet.rect.bottom > window_height:
            bullets.remove(bullet)
            continue

        # Check for collisions
        if not bullet.is_alien_bullet:  # Hero's bullet
            for alien in aliens[:]:
                if bullet.rect.colliderect(alien.rect):
                    aliens.remove(alien)
                    bullets.remove(bullet)
                    hitSound.play()
                    break  # Exit loop after collision with an alien
        else:  # Alien's bullet
            if bullet.rect.colliderect(hero.rect):
                bullets.remove(bullet)
                hitSound.play()
                if aliens:  # Decrease hero's life only if aliens are still present
                    hero.lives -= 1
                    hero.damaged()
                break  # Exit loop after collision with hero

        # Check collisions with obstacles
        for obstacle in obstacles[:]:
            if bullet in bullets and bullet.rect.colliderect(obstacle.rect):
                bullets.remove(bullet)
                hitSound.play()
                break  # Exit loop after collision with an obstacle


class Bullet(Square):
    def __init__(self, window, color, x, y, speed, direction, is_alien_bullet, width=30, height=30, image_path=None):
        super().__init__(window, color, x, y, width, height, image_path)
        self.ySpeed = 3 * speed
        self.ystart = y
        self.direction = direction
        self.is_alien_bullet = is_alien_bullet

    # def draw(self, rect):
    #     """Draw the bullet as a rectangle."""
    #     pygame.draw.rect(self.window, self.color, rect)

    def move(self):
        """Move the bullet on the screen."""
        self.y += self.ySpeed * self.direction
        self.rect.bottom += self.ySpeed * self.direction

    # def hit(self, other_rect):
    #     """Check if the bullet collides with another rectangle."""
    #     return self.window.get_rect().colliderect(other_rect)
