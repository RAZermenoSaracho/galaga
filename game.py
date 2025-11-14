from ship import *
from bullet import *
from obstacle import *
from alien import *
from upgrade import *

import pygame
from pygame.locals import *
import cv2
import sys
import random as rd

def game(window, clock, window_width, window_height, frames_per_second, initial_bullet_speed, initial_level, initial_shoot_delay, n_pixels_to_move, font, shootSound, hitSound, hero, aliens_data, obstacles, colors, video_path, last_hero_shot_time=0, last_alien_shot_time=0):
    # Initialize video
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        print("Error: Could not open video.")
        sys.exit()

    def frame_to_surface(frame):
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        frame = cv2.resize(frame, (window_width, window_height))
        return pygame.surfarray.make_surface(frame.swapaxes(0, 1))

    # Bullets
    bullets = []
    upgrades = []  # List to store active upgrades
    last_upgrade_call = 0
    level = initial_level
    aliens_ready = False

    # Pre-render text for game states
    game_over_text = font.render(f"GAME OVER", True, colors['white'])
    game_over_x = (window_width - game_over_text.get_width()) // 2
    game_over_y = (window_height // 2) - 50
    you_lost_text = font.render(f"YOU LOST", True, colors['red'])
    you_lost_x = (window_width - you_lost_text.get_width()) // 2
    you_lost_y = (window_height // 2) + 10
    you_won_text = font.render(f"YOU WON!!!!", True, colors['green'])
    you_won_x = (window_width - you_won_text.get_width()) // 2
    you_won_y = (window_height // 2) + 10
    play_again_text = font.render(f"PRESS UP KEY TO PLAY AGAIN", True, colors['white'])
    play_again_x = (window_width - play_again_text.get_width()) // 2
    play_again_y = (window_height // 2) + 50

    aliens = create_aliens(window, colors, aliens_data)

    while True:
        bullet_speed = initial_bullet_speed * level
        shoot_delay = max(300, initial_shoot_delay / level)
        hero.shoot_delay = max(300, hero.shoot_delay / level)

        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                cap.release()
                pygame.quit()
                sys.exit()

        # Read the next video frame
        ret, frame = cap.read()
        if not ret:
            cap.set(cv2.CAP_PROP_POS_FRAMES, 0)  # Restart the video
            ret, frame = cap.read()
        video_surface = frame_to_surface(frame)

        # Render video as the background
        window.blit(video_surface, (0, 0))

        # Check if all aliens are ready
        if not aliens_ready:
            aliens_ready = all(alien.y >= alien.final_y for alien in aliens)

        # Handle Game Logic and Drawing
        if hero.lives > 0:
            if len(aliens) == 0:
                aliens_ready = False
                if level == 3:
                    window.blit(game_over_text, (game_over_x, game_over_y))
                    window.blit(you_won_text, (you_won_x, you_won_y))
                    window.blit(play_again_text, (play_again_x, play_again_y))
                    keys = pygame.key.get_pressed()
                    if keys[pygame.K_UP]:
                        level = 1
                        hero.lives = 3
                        hero.shoot_delay = initial_shoot_delay
                        game(window, clock, window_width, window_height, frames_per_second, initial_bullet_speed, initial_level, initial_shoot_delay, n_pixels_to_move, font, shootSound, hitSound, hero, aliens_data, obstacles, colors, video_path)
                else:
                    level += 1
                    aliens = create_aliens(window, colors, aliens_data)

            # Hero movement and shooting
            hero.draw()
            current_time = pygame.time.get_ticks()
            keys = pygame.key.get_pressed()
            if keys[pygame.K_LEFT]:
                hero.move(-n_pixels_to_move, 0)
            if keys[pygame.K_RIGHT]:
                hero.move(n_pixels_to_move, 0)
            if keys[pygame.K_SPACE] and current_time - last_hero_shot_time >= hero.shoot_delay and aliens_ready:
                bullet = hero.shoot(bullet_speed, -1, colors['blue'], False)
                bullets.append(bullet)
                shootSound.play()
                last_hero_shot_time = current_time

            # Alien movement and shooting
            for alien in aliens:
                alien.move(level)
                if current_time - last_alien_shot_time >= shoot_delay and abs(alien.x - hero.x) < 20:
                    alien_bullet = alien.shoot(bullet_speed, 1, colors['green'], True)
                    bullets.append(alien_bullet)
                    shootSound.play()
                    last_alien_shot_time = current_time

            # Move bullets and handle collisions
            move_bullets(bullets, aliens, obstacles, hero, window_height, hitSound)

            # Check for upgrade creation
            if len(upgrades) == 0 and current_time - last_upgrade_call > 30000:
                upgrade_x = rd.randint(50, window_width - 50)  # Random horizontal position
                upgrade_y = 0  # Start at the top of the screen
                create_upgrade(upgrades, window, upgrade_x, upgrade_y, speed=2)
                last_upgrade_call = current_time

            move_upgrades(upgrades, hero, window_height)

            # Draw elements
            for alien in aliens:
                alien.draw()
            for bullet in bullets:
                bullet.draw()
            for obstacle in obstacles:
                obstacle.draw()
            for upgrade in upgrades:
                upgrade.draw()

        else:
            window.blit(game_over_text, (game_over_x, game_over_y))
            window.blit(you_lost_text, (you_lost_x, you_lost_y))
            window.blit(play_again_text, (play_again_x, play_again_y))
            keys = pygame.key.get_pressed()
            if keys[pygame.K_UP]:
                level = 1
                hero.lives = 3
                hero.shoot_delay = initial_shoot_delay
                game(window, clock, window_width, window_height, frames_per_second, initial_bullet_speed, initial_level, initial_shoot_delay, n_pixels_to_move, font, shootSound, hitSound, hero, aliens_data, obstacles, colors, video_path)

        # Render HUD
        level_text = font.render(f"LEVEL: {level}", True, colors['white'])
        lives_text = font.render(f"LIVES: {hero.lives}", True, colors['white'])
        window.blit(level_text, (10, 10))
        window.blit(lives_text, (window_width - lives_text.get_width() - 10, 10))

        pygame.display.update()
        clock.tick(frames_per_second)
