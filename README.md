# 🚀 Space Shooter Game (Pygame)

A classic arcade-style space shooter built with **Python** and **Pygame**, featuring:

- A player-controlled ship
- Waves of aliens
- Destroyable obstacles
- Power-up upgrades
- Background video and sound effects

The game demonstrates structured game architecture using multiple Python modules (`ship`, `bullet`, `alien`, `obstacle`, `upgrade`, `game`) and basic collision detection.

---

## 🎮 Gameplay

- Control a spaceship and destroy incoming alien waves.
- Use obstacles as temporary cover.
- Collect upgrades to improve survivability and shooting speed.
- Background video and sound effects create a more immersive experience.
- The game includes win/lose screens and an option to play again.

---

## 🕹️ Controls

- **Left / Right Arrow** – Move the ship horizontally  
- **Up Arrow** – Start / restart the game  
- **Spacebar** – Shoot bullets  

---

## 📦 Requirements

- Python **3.8+**
- Pygame
- OpenCV for Python (background video)

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## 📁 Project Structure

```
.
├── main.py          # Entry point
├── game.py          # Core game loop
├── ship.py          # Player movement & shooting
├── bullet.py        # Projectile logic
├── alien.py         # Enemy logic
├── obstacle.py      # Player/alien cover blocks
├── upgrade.py       # Power-ups
├── images/          # Sprites & background video
└── sounds/          # Sound effects
```

---

## ⚙️ Running the Game

```bash
python main.py
```

---

## 🧱 Technical Highlights

- Uses **Pygame** for rendering, audio, input & collisions  
- Uses **OpenCV** to display a background video  
- Modular architecture with separate components  
- Clean game loop in `game.py`  
- Win/lose screens and replay logic  

---

## 🚀 Future Improvements

- Main menu
- Pause system
- Better enemy AI patterns
- High score tracking
- PyInstaller executable

---

## 📄 License

Feel free to modify or extend this project.  
