from obstacle import *
import random as rd

def create_upgrade(upgrades, window, x, y, speed):
    if rd.random() < 0.5:  # 50% chance
        upgrade_type = 'extra_life'
        image_path = './images/life.png'
    else:
        upgrade_type = 'shoot_delay'
        image_path = './images/shooting_upgrade.png'

    print(f"Creating upgrade of type: {upgrade_type}")  # Debugging output

    upgrade = Upgrade(window, x, y, speed, upgrade_type, image_path)
    upgrades.append(upgrade)




def move_upgrades(upgrades, hero, window_height):
    # Move and draw upgrades
    for upgrade in upgrades[:]:
        upgrade.move()
        upgrade.draw()

        # Check if the hero collects the upgrade
        if upgrade.rect.colliderect(hero.rect):
            upgrade.apply_to_hero(hero)
            upgrades.remove(upgrade)

        # Remove upgrades that go off-screen
        if upgrade.y > window_height:
            upgrades.remove(upgrade)

class Upgrade(Square):
    def __init__(self, window, x, y, speed, upgrade_type, image_path):
        super().__init__(window, color=None, x=x, y=y, width=30, height=30, image_path=image_path)
        self.speed = speed
        self.upgrade_type = upgrade_type  # "extra_life" or "shoot_delay"

    def move(self):
        """Move the upgrade downward."""
        self.y += self.speed
        self.rect.update(self.x, self.y, self.width, self.height)

    def apply_to_hero(self, hero):
        """Apply the upgrade effect to the hero."""
        if self.upgrade_type == "extra_life":
            hero.lives += 1
        elif self.upgrade_type == "shoot_delay":
            hero.shoot_delay = max(300, hero.shoot_delay - 200)  # Reduce shoot delay with a minimum limit
