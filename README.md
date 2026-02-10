# The Flappy Game - PC Edition 🚀



A modern, hardcore Flappy Bird clone built with **Python** + **Pygame-CE**. Features neon UI, Minecraft-style fonts, pause system, collision sounds, and smooth 60FPS gameplay.

## ✨ Features

- **Modern neon UI** with hover effects & glowing text
- **Minecraft-style title font** ("THE FLAPPY GAME")
- **Pause menu** (top-right button): Resume / Restart / Quit
- **Separate collision sounds**: Top hit vs Bottom hit
- **Graceful asset fallbacks** - runs even without images/sounds
- **Score system** with glowing display
- **Multiple controls**: Spacebar, mouse click, W/Up arrow
- **Smooth bird rotation** based on velocity
- **Scrolling ground** for extra polish

## 🎮 How to Play

- **Flap**: Spacebar, Mouse Click, W, ↑ Arrow
- **Pause**: ESC or top-right pause button
- **Menu**: Click START
- **Goal**: Fly between pipes, beat your high score!

## 📁 Quick Setup

```bash
# 1. Clone the repo
git clone https://github.com/YOUR_USERNAME/Flappy-Game.git
cd Flappy-Game

# 2. Create virtual environment
python -m venv .venv
.venv\Scripts\activate  # Windows
# source .venv/bin/activate  # macOS/Linux

# 3. Install dependencies
pip install requirements.txt

# 4. Run the game!
python main.py
```

## 🖼️ Assets Folder (Optional)

Drop your custom assets in `assets/`:

```
assets/
├── bird.png              # Your Flappy Bird sprite
├── pipe_top.png          # Upper pipe obstacle
├── pipe_bottom.png       # Lower pipe obstacle
├── background.png        # Game background (480x800)
├── ground.png            # Ground texture (wide image)
├── minecraft_font.ttf    # Minecraft-style font
├── bg_music.mp3          # Background music loop
├── hit_top.mp3           # Top collision sound
├── hit_bottom.mp3        # Bottom collision sound
└── button_click.mp3      # Button press sound
```

**No assets needed** - game runs with colored rectangles if files missing!

## 🛠️ Tech Stack

| Component | Technology |
|-----------|------------|
| Game Engine | Pygame-CE 2.5.6 |
| Language | Python 3.10+ |
| Audio | MP3/OGG/WAV (mixer.music) |
| UI | Custom neon buttons |
| Resolution | 480x800 (portrait) |
| FPS | 60 |

## 📱 Controls

| Action | Keys |
|--------|------|
| Flap | `SPACE` `↑` `W` `Mouse Click` |
| Pause | `ESC` `Pause Button` |
| Resume | `ESC` in pause menu |
| Menu | `SPACE` on title screen |

## 🎨 Customization

**Easy to modify:**
- Colors: Edit `UI_PRIMARY`, `UI_SECONDARY`, `BG_COLOR`
- Speed: Change `PIPE_SPEED`, `GRAVITY`
- Difficulty: Adjust `PIPE_GAP`, `PIPE_DISTANCE`
- Size: Modify `WIDTH`, `HEIGHT`

## 🐛 Troubleshooting

| Issue | Solution |
|-------|----------|
| `pygame-ce` install fails | Use Python 3.10-3.12 or `pip install pygame-ce` |
| Audio errors | Use MP3 files or delete sound files (game continues) |
| Missing images | Game auto-generates yellow rectangles |
| Font missing | Falls back to system font |

## 📈 Game Loop States

```
MENU → PLAYING → (PAUSED) → GAME_OVER → RESTART
     ↓
  QUIT
```

## 🤝 Contributing

1. Fork the repo
2. Create feature branch (`git checkout -b feature/amazing-new-particles`)
3. Commit changes (`git commit -m "Add particle explosion"`)
4. Push (`git push origin feature/amazing-new-particles`)
5. Open Pull Request!

## 📄 License

MIT License - feel free to use in commercial projects, modify, distribute.

```
The Flappy Game © 2026
Built with ❤️ using Pygame-CE
```

***

**⭐ Star this repo if it runs smoothly!**  
**🐛 Found a bug?** Open an issue.  
**🎮 Want features?** Add them and submit a PR!

***