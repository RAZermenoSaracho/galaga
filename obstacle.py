import pygame

class Square:
    def __init__(self, window, color, x, y, width=30, height=30, image_path=None):
        self.window = window
        self.color = color
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.rect = pygame.Rect(self.x, self.y, self.width, self.height)  # Initialize rect
        self.image = None
        self.mask = None  # Mask for pixel-perfect collision detection

        if image_path:
            self.image = pygame.image.load(image_path).convert_alpha()  # Load the image with transparency
            self.image = pygame.transform.scale(self.image, (self.width, self.height))  # Scale to fit the square
            self.mask = pygame.mask.from_surface(self.image)  # Create a mask from the image

    def draw(self):
        """Draw the square or its image on the screen."""
        if self.image:
            self.window.blit(self.image, (self.x, self.y))
        else:
            pygame.draw.rect(self.window, self.color, self.rect)

    def move(self, dx, dy):
        """Move the square and update its rect."""
        self.x += dx
        self.y += dy
        self.rect.update(self.x, self.y, self.width, self.height)  # Update rect position

    def check_collision(self, other):
        """Check pixel-perfect collision with another Square."""
        if self.rect.colliderect(other.rect):  # First check the bounding box
            offset = (other.rect.x - self.rect.x, other.rect.y - self.rect.y)
            return self.mask.overlap(other.mask, offset) is not None  # Check pixel-perfect collision
        return False
