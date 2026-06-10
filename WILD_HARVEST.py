import random
import tkinter as tk

# CONFIGURATION CONSTANTS
WINDOW_WIDTH = 600
WINDOW_HEIGHT = 650
GRID_SIZE = 50
BOARD_WIDTH = 600
BOARD_HEIGHT = 600


class WildHarvestGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Wild Harvest Game")
        self.root.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
        self.root.resizable(False, False)

        # Game state variables
        self.player_hp = 100
        self.fruits_collected = 0
        self.max_fruits = 15
        self.game_active = True

        # Grid position
        self.player_x = 1
        self.player_y = 1

        # Initialize Enemy, Fruits and Obstacles
        self.enemy_x = 10
        self.enemy_y = 10
        self.fruits = []
        self.obstacles = []

        # Basket mechanics
        self.basket_x = 10
        self.basket_y = 1
        self.fruits_carrying = 0
        self.max_carrying = 5

        # 1 Create the HUD
        self.hud = tk.Frame(root, bg="#333333", height=50)
        self.stats_label = tk.Label(
            self.hud,
            text=f"🍎 Fruits: {self.fruits_collected}/{self.max_fruits} | ❤️ HP: {self.player_hp}",
            fg="#FFFFFF",
            bg="#333333",
            font=("Arial", 12),
        )
        self.stats_label.pack(pady=10)

        # 2 CREATE THE GAME CANVAS
        self.canvas = tk.Canvas(
            root, width=BOARD_WIDTH, height=BOARD_HEIGHT, bg="#7CFC00"
        )

        # 3 Show start screen
        self.show_start_screen()

    def show_start_screen(self):
        self.start_canvas = tk.Canvas(self.root, width=BOARD_WIDTH, height=BOARD_HEIGHT)
        self.start_canvas.pack()

        # Sky gradient color
        self.start_canvas.create_rectangle(0, 0, 600, 300, fill="#87CEEB", outline="")
        self.start_canvas.create_rectangle(0, 300, 600, 600, fill="#5BB8F5", outline="")
        self.start_canvas.create_rectangle(0, 300, 600, 600, fill="#A8dff5", outline="")

        # Clouds
        def draw_cloud(x, y, scale=1):
            s = scale
            self.start_canvas.create_oval(
                x, y, x + 60 * s, y + 20 * s, fill="white", outline=""
            )
            self.start_canvas.create_oval(
                x + 8 * s, y - 14 * s, x + 36 * s, y + 10 * s, fill="white", outline=""
            )
            self.start_canvas.create_oval(
                x + 26 * s, y - 10 * s, x + 50 * s, y + 8 * s, fill="white", outline=""
            )

        draw_cloud(40, 55, 1)
        draw_cloud(220, 35, 1.2)
        draw_cloud(420, 60, 0.9)

        # Sun
        self.start_canvas.create_oval(
            460, 18, 530, 88, fill="#FFE44D", outline="#FFD700", width=2
        )
        self.start_canvas.create_oval(468, 26, 522, 80, fill="#FFEC6E", outline="")

        # Grass
        self.start_canvas.create_rectangle(0, 300, 600, 600, fill="#5AAA2A", outline="")

        # Grass 2
        self.start_canvas.create_polygon(
            0, 300, 600, 300, 600, 600, 0, 600, fill="#5AAA2A", outline=""
        )

        self.start_canvas.create_rectangle(0, 340, 600, 600, fill="#2d6b10", outline="")
        self.start_canvas.create_oval(-40, 325, 680, 395, fill="#163008", outline="")

        # trunk
        self.start_canvas.create_rectangle(
            96, 300, 105, 370, fill="#3d2006", outline=""
        )

        # Tree
        self.start_canvas.create_oval(68, 255, 138, 315, fill="#1e5a10", outline="")
        self.start_canvas.create_oval(56, 268, 108, 320, fill="#266e14", outline="")
        self.start_canvas.create_oval(94, 265, 146, 318, fill="#266e14", outline="")
        self.start_canvas.create_oval(72, 252, 94, 265, fill="#48bb78", outline="")

        # trunk
        self.start_canvas.create_rectangle(
            497, 295, 506, 370, fill="#3d2006", outline=""
        )
        self.start_canvas.create_oval(464, 248, 540, 312, fill="#1e5a10", outline="")
        self.start_canvas.create_oval(450, 262, 504, 318, fill="#266e14", outline="")
        self.start_canvas.create_oval(494, 260, 548, 315, fill="#266e14", outline="")
        self.start_canvas.create_oval(466, 246, 490, 260, fill="#48bb78", outline="")

        for px in [28, 98, 168]:
            self.start_canvas.create_rectangle(
                px, 378, px + 7, 418, fill="#A0522D", outline=""
            )
        self.start_canvas.create_rectangle(
            26, 386, 178, 391, fill="#A0522D", outline=""
        )
        self.start_canvas.create_rectangle(
            26, 400, 178, 405, fill="#A0522D", outline=""
        )

        for px in [425, 495, 565]:
            self.start_canvas.create_rectangle(
                px, 378, px + 7, 418, fill="#A0522D", outline=""
            )
        self.start_canvas.create_rectangle(
            423, 386, 575, 391, fill="#A0522D", outline=""
        )
        self.start_canvas.create_rectangle(
            423, 400, 575, 405, fill="#A0522D", outline=""
        )

        self.start_canvas.create_text(
            297,
            135,
            text="Welcome to",
            fill="#FFD700",
            font=("Georgia", 30, "bold"),
            justify=tk.CENTER,
        )
        self.start_canvas.create_text(
            297,
            175,
            text="— The —",
            fill="#FDFBD3",
            font=("Georgia", 15),
            justify=tk.CENTER,
        )
        self.start_canvas.create_text(
            297,
            220,
            text="Wild",
            fill="White",
            font=("Georgia", 42, "bold"),
            justify=tk.CENTER,
        )
        self.start_canvas.create_text(
            297,
            265,
            text="Harvest",
            fill="#ADFF2F",
            font=("Georgia", 22, "bold italic"),
            justify=tk.CENTER,
        )
        self.start_canvas.create_text(
            297,
            295,
            text="Game",
            fill="#ADFF2F",
            font=("Georgia", 22, "bold italic"),
            justify=tk.CENTER,
        )
        self.start_canvas.create_line(210, 335, 390, 335, fill="#4a9020", width=1)

        self.play_rect = self.start_canvas.create_rectangle(
            220,
            400,
            380,
            450,
            fill="#7CFC00",
            outline="#4a9020",
            width=2,
            tags="play_btn",
        )
        self.play_text = self.start_canvas.create_text(
            300,
            425,
            text="▶  PLAY",
            fill="#0a1f0a",
            font=("Georgia", 13, "bold"),
            tags="play_btn",
        )

        self.start_canvas.tag_bind(
            "play_btn",
            "<Enter>",
            lambda e: self.start_canvas.itemconfig(self.play_rect, fill="#ccff66"),
        )
        self.start_canvas.tag_bind(
            "play_btn",
            "<Leave>",
            lambda e: self.start_canvas.itemconfig(self.play_rect, fill="#7CFC00"),
        )
        self.start_canvas.tag_bind(
            "play_btn", "<Button-1>", lambda e: self.start_game()
        )

        self.start_canvas.create_text(
            300,
            480,
            text="Arrow keys to move  ·  Collect fruits  ·  Avoid the wolf",
            fill="white",
            font=("Arial", 8),
            justify=tk.CENTER,
        )

    def start_game(self):
        self.start_canvas.destroy()
        self.hud.pack(fill=tk.X, side=tk.TOP)
        self.canvas.pack()

        self.pressed_keys = {}
        self.root.bind(
            "<KeyPress>", lambda e: self.pressed_keys.update({e.keysym: True})
        )
        self.root.bind(
            "<KeyRelease>", lambda e: self.pressed_keys.update({e.keysym: False})
        )

        self.setup_game()

    def player_movement_loop(self):
        if not self.game_active:
            return

        next_x = self.player_x
        next_y = self.player_y

        if self.pressed_keys.get("Up"):
            next_y -= 1
        elif self.pressed_keys.get("Down"):
            next_y += 1
        elif self.pressed_keys.get("Left"):
            next_x -= 1
        elif self.pressed_keys.get("Right"):
            next_x += 1
        else:
            self.root.after(100, self.player_movement_loop)
            return

        if not (next_x < 1 or next_x > 10 or next_y < 1 or next_y > 10):
            if (next_x, next_y) not in self.obstacles:
                self.player_x = next_x
                self.player_y = next_y

                already_picked = False
                for fruit in self.fruits:
                    if not already_picked:
                        if self.player_x == fruit["x"] and self.player_y == fruit["y"]:
                            if self.fruits_carrying < self.max_carrying:
                                self.fruits.remove(fruit)
                                self.fruits_carrying += 1
                                self.update_hud()
                                self.spawn_initial_fruits(15)
                                already_picked = True
                                self.draw_canvas()

                if self.player_x == self.basket_x and self.player_y == self.basket_y:
                    if self.fruits_carrying > 0:
                        self.fruits_collected += self.fruits_carrying
                        self.fruits_carrying = 0
                        self.update_hud()
                        self.draw_canvas()

                self.draw_canvas()
        else:
            self.player_hp -= 10
            self.update_hud()
            self.check_game_state()

        self.root.after(100, self.player_movement_loop)

    def setup_game(self):
        while len(self.obstacles) < 10:
            obs_x = random.randint(1, 10)
            obs_y = random.randint(1, 10)
            if (obs_x, obs_y) != (self.player_x, self.player_y) and (
                obs_x,
                obs_y,
            ) not in self.obstacles:
                self.obstacles.append((obs_x, obs_y))

        self.spawn_initial_fruits(15)
        self.move_enemy()
        self.draw_canvas()
        self.player_movement_loop()

    def move_enemy(self):
        if not self.game_active:
            return

        if self.enemy_x < self.player_x:
            self.enemy_x += 1
        elif self.enemy_x > self.player_x:
            self.enemy_x -= 1

        if self.enemy_y < self.player_y:
            self.enemy_y += 1
        elif self.enemy_y > self.player_y:
            self.enemy_y -= 1

        if self.enemy_x == self.player_x and self.enemy_y == self.player_y:
            self.player_hp -= 10
            self.update_hud()
            self.check_game_state()

            if self.enemy_x > self.player_x:
                self.enemy_x += 2
            elif self.enemy_x < self.player_x:
                self.enemy_x -= 2

            if self.enemy_y > self.player_y:
                self.enemy_y += 2
            elif self.enemy_y < self.player_y:
                self.enemy_y -= 2

            if self.enemy_x == self.player_x and self.enemy_y == self.player_y:
                self.enemy_x += 2

        self.draw_canvas()
        self.root.after(1000, self.move_enemy)

    def spawn_initial_fruits(self, count):
        fruit_types = ["apple", "strawberry", "grape"]
        while len(self.fruits) < count:
            fx = random.randint(1, 10)
            fy = random.randint(1, 10)
            if (fx, fy) != (self.player_x, self.player_y) and (
                fx,
                fy,
            ) not in self.obstacles:
                if not any(f["x"] == fx and f["y"] == fy for f in self.fruits):
                    fruit_type = random.choice(fruit_types)
                    self.fruits.append({"x": fx, "y": fy, "type": fruit_type})

    def draw_canvas(self):
        if not self.game_active:
            return

        self.canvas.delete("all")

        for x in range(0, BOARD_WIDTH, GRID_SIZE):
            self.canvas.create_line(x, 0, x, BOARD_HEIGHT, fill="#66DD00")
        for y in range(0, BOARD_HEIGHT, GRID_SIZE):
            self.canvas.create_line(0, y, BOARD_WIDTH, y, fill="#66DD00")

        for i in range(12):
            fences = [(0, i), (11, i), (i, 0), (i, 11)]
            for cx, cy in fences:
                x1, y1 = cx * GRID_SIZE, cy * GRID_SIZE
                x2, y2 = x1 + GRID_SIZE, y1 + GRID_SIZE
                self.canvas.create_rectangle(
                    x1 + 8, y1, x2 - 8, y2, fill="#8B4513", outline="#5C2E0B"
                )
                self.canvas.create_rectangle(
                    x1, y1 + 12, x2, y1 + 20, fill="#A0522D", outline="#5C2E0B"
                )
                self.canvas.create_rectangle(
                    x1, y1 + 30, x2, y1 + 38, fill="#A0522D", outline="#5C2E0B"
                )

        for obs in self.obstacles:
            x1 = obs[0] * GRID_SIZE
            y1 = obs[1] * GRID_SIZE
            x2 = x1 + GRID_SIZE
            y2 = y1 + GRID_SIZE
            self.canvas.create_rectangle(
                x1 + 18, y1 + 25, x2 - 18, y2 - 2, fill="#5C3A21", outline="#362213"
            )
            self.canvas.create_rectangle(
                x1 + 4, y1 + 2, x2 - 4, y1 + 28, fill="#2F855A", outline="#22543D"
            )
            self.canvas.create_oval(
                x1 + 10, y1 + 6, x1 + 20, y1 + 14, fill="#48bb78", outline=""
            )

        bx1 = self.basket_x * GRID_SIZE + 6
        by1 = self.basket_y * GRID_SIZE + 10
        bx2 = bx1 + GRID_SIZE - 12
        by2 = by1 + GRID_SIZE - 16
        self.canvas.create_oval(
            bx1 + 6, by1 - 8, bx2 - 6, by1 + 10, outline="#8B4513", width=4
        )
        self.canvas.create_rectangle(
            bx1, by1, bx2, by2, fill="#CD853F", outline="#8B4513", width=2
        )
        for i in range(int(bx1) + 4, int(bx2), 8):
            self.canvas.create_line(i, by1, i, by2, fill="#8B4513")
        self.canvas.create_text(
            bx1 + 14,
            by1 - 14,
            text=f"🧺{self.fruits_collected}",
            fill="white",
            font=("Arial", 10, "bold"),
        )

        for fruit in self.fruits:
            cx = fruit["x"] * GRID_SIZE + GRID_SIZE // 2
            cy = fruit["y"] * GRID_SIZE + GRID_SIZE // 2
            if fruit["type"] == "apple":
                self.draw_apple(cx, cy)
            elif fruit["type"] == "strawberry":
                self.draw_strawberry(cx, cy)
            else:
                self.draw_grape(cx, cy)

        ex = self.enemy_x * GRID_SIZE
        ey = self.enemy_y * GRID_SIZE
        self.canvas.create_rectangle(
            ex + 8,
            ey + 26,
            ex + 42,
            ey + 46,
            fill="#708090",
            outline="#4F5D65",
            width=1,
        )
        self.canvas.create_oval(
            ex + 10,
            ey + 12,
            ex + 40,
            ey + 34,
            fill="#708090",
            outline="#4F5D65",
            width=1,
        )
        self.canvas.create_rectangle(
            ex + 16,
            ey + 22,
            ex + 34,
            ey + 36,
            fill="#9DAAB5",
            outline="#4F5D65",
            width=1,
        )
        self.canvas.create_oval(
            ex + 20, ey + 22, ex + 30, ey + 27, fill="#222222", outline=""
        )
        self.canvas.create_polygon(
            ex + 12,
            ey + 16,
            ex + 10,
            ey + 4,
            ex + 20,
            ey + 14,
            fill="#4F5D65",
            outline="#333",
        )
        self.canvas.create_polygon(
            ex + 30,
            ey + 14,
            ex + 40,
            ey + 4,
            ex + 38,
            ey + 16,
            fill="#4F5D65",
            outline="#333",
        )
        self.canvas.create_oval(
            ex + 14, ey + 14, ex + 20, ey + 20, fill="red", outline="#880000"
        )
        self.canvas.create_oval(
            ex + 30, ey + 14, ex + 36, ey + 20, fill="red", outline="#880000"
        )

        px1 = self.player_x * GRID_SIZE + 5
        py1 = self.player_y * GRID_SIZE + 5
        px2 = px1 + GRID_SIZE - 10
        py2 = py1 + GRID_SIZE - 10
        self.canvas.create_rectangle(
            px1 + 4, py1 + 18, px2 - 4, py2, fill="#2B6CB0", outline="#1A365D"
        )
        self.canvas.create_oval(
            px1 + 8, py1 + 8, px2 - 8, py1 + 22, fill="#FED7D7", outline="#E2E8F0"
        )
        self.canvas.create_oval(
            px1 + 10, py1 + 11, px1 + 14, py1 + 15, fill="#000000", outline="#000000"
        )
        self.canvas.create_oval(
            px2 - 14, py1 + 11, px2 - 10, py1 + 15, fill="#000000", outline="#000000"
        )
        self.canvas.create_rectangle(
            px1 + 2, py1 + 6, px2 - 2, py1 + 10, fill="#D69E2E", outline="#975A16"
        )
        self.canvas.create_rectangle(
            px1 + 8, py1, px2 - 8, py1 + 6, fill="#D69E2E", outline="#975A16"
        )

        if self.fruits_carrying > 0:
            hx = px1 + 16
            hy = py1 + 14
            self.canvas.create_oval(
                hx, hy, hx + 12, hy + 12, fill="#FF1A1A", outline="#990000", width=1
            )
            self.canvas.create_rectangle(
                hx + 5, hy - 2, hx + 8, hy, fill="#48BB78", outline=""
            )
            if self.fruits_carrying > 2:
                self.canvas.create_oval(
                    hx - 6,
                    hy + 2,
                    hx + 6,
                    hy + 14,
                    fill="#7B2CBF",
                    outline="#3C096C",
                    width=1,
                )
                self.canvas.create_text(
                    px2 - 2,
                    py1 + 22,
                    text=f"+{self.fruits_carrying}",
                    fill="white",
                    font=("Arial", 8, "bold"),
                )

    def draw_apple(self, cx, cy):
        c = self.canvas
        c.create_oval(
            cx - 14,
            cy - 14,
            cx + 2,
            cy + 12,
            fill="#E53E3E",
            outline="#9B2C2C",
            width=1,
        )
        c.create_oval(
            cx - 2,
            cy - 14,
            cx + 14,
            cy + 12,
            fill="#FC5454",
            outline="#9B2C2C",
            width=1,
        )
        c.create_oval(cx - 10, cy - 12, cx - 4, cy - 6, fill="#FFFFFF", outline="")
        c.create_line(
            cx, cy - 14, cx + 2, cy - 20, fill="#5C3A21", width=2, capstyle=tk.ROUND
        )
        c.create_oval(
            cx + 1,
            cy - 22,
            cx + 11,
            cy - 14,
            fill="#38A169",
            outline="#276749",
            width=1,
        )

    def draw_strawberry(self, cx, cy):
        c = self.canvas
        c.create_polygon(
            cx,
            cy + 16,
            cx - 14,
            cy - 4,
            cx - 10,
            cy - 12,
            cx,
            cy - 6,
            cx + 10,
            cy - 12,
            cx + 14,
            cy - 4,
            smooth=True,
            fill="#E53E3E",
            outline="#9B2C2C",
            width=1,
        )
        c.create_oval(cx - 8, cy - 9, cx - 3, cy - 3, fill="#FC8181", outline="")
        for sx, sy in [(-5, -2), (2, -4), (-2, 3), (5, 1), (-6, 6), (3, 8)]:
            c.create_oval(
                cx + sx - 1,
                cy + sy - 1,
                cx + sx + 1,
                cy + sy + 1,
                fill="#FEFCBF",
                outline="",
            )
        for angle_x in [-8, 0, 8]:
            c.create_oval(
                cx + angle_x - 4,
                cy - 17,
                cx + angle_x + 4,
                cy - 9,
                fill="#38A169",
                outline="#276749",
                width=1,
            )

    def draw_grape(self, cx, cy):
        c = self.canvas
        for gx, gy in [(-9, -10), (0, -10), (9, -10), (-5, -1), (5, -1), (0, 8)]:
            c.create_oval(
                cx + gx - 7,
                cy + gy - 6,
                cx + gx + 7,
                cy + gy + 8,
                fill="#6B2D8B",
                outline="",
            )
            c.create_oval(
                cx + gx - 8,
                cy + gy - 8,
                cx + gx + 6,
                cy + gy + 6,
                fill="#9F4FBF",
                outline="#6B2D8B",
                width=1,
            )
            c.create_oval(
                cx + gx - 6,
                cy + gy - 7,
                cx + gx - 2,
                cy + gy - 3,
                fill="#D6BCFA",
                outline="",
            )
        c.create_line(
            cx, cy - 16, cx + 3, cy - 22, fill="#5C3A21", width=2, capstyle=tk.ROUND
        )
        c.create_oval(
            cx + 2,
            cy - 24,
            cx + 12,
            cy - 16,
            fill="#38A169",
            outline="#276749",
            width=1,
        )

    def update_hud(self):
        self.stats_label.config(
            text=f"🧺 Basket: {self.fruits_collected}/{self.max_fruits} | 👐 In Hands: {self.fruits_carrying}/{self.max_carrying} | ❤️ HP: {self.player_hp}"
        )
        if self.fruits_collected >= self.max_fruits:
            self.end_game(victory=True)

    def check_game_state(self):
        if self.player_hp <= 0:
            self.end_game(victory=False)

    # ─────────────────────────────────────────────
    #   WIN SCREEN  (daytime Wild Harvest style)
    # ─────────────────────────────────────────────
    def draw_win_screen(self):
        c = self.canvas
        W, H = BOARD_WIDTH, BOARD_HEIGHT

        # Sky gradient (stacked rectangles)
        c.create_rectangle(0, 0, W, H, fill="#87CEEB", outline="")
        c.create_rectangle(0, 0, W, H // 2, fill="#5bb8f5", outline="")
        c.create_rectangle(0, H // 2, W, H, fill="#a8dff5", outline="")

        # Sun
        c.create_oval(460, 18, 530, 88, fill="#FFE44D", outline="#FFD700", width=2)
        c.create_oval(468, 26, 522, 80, fill="#FFEC6E", outline="")

        # Clouds
        def draw_cloud(x, y, scale=1):
            s = scale
            c.create_oval(x, y, x + 60 * s, y + 20 * s, fill="white", outline="")
            c.create_oval(
                x + 8 * s, y - 14 * s, x + 36 * s, y + 10 * s, fill="white", outline=""
            )
            c.create_oval(
                x + 26 * s, y - 10 * s, x + 50 * s, y + 8 * s, fill="white", outline=""
            )

        draw_cloud(40, 55, 1)
        draw_cloud(220, 35, 1.2)
        draw_cloud(420, 60, 0.9)

        # Grass
        c.create_rectangle(0, H - 90, W, H, fill="#5aaa2a", outline="")
        c.create_rectangle(0, H - 90, W, H - 82, fill="#3d8a18", outline="")
        # Dirt
        c.create_rectangle(0, H - 36, W, H, fill="#8b5e2a", outline="")
        c.create_rectangle(0, H - 36, W, H - 30, fill="#6e4820", outline="")

        # Pixel trees (left)
        def draw_pixel_tree(tx, ty, flip=False):
            # trunk
            c.create_rectangle(
                tx + 18, ty + 80, tx + 30, ty + 104, fill="#6e4820", outline=""
            )
            # three triangle layers
            layers = [
                (tx, ty + 54, tx + 48, ty + 80, "#2d6b1a"),
                (tx - 6, ty + 30, tx + 54, ty + 60, "#3a8a22"),
                (tx - 12, ty + 8, tx + 60, ty + 40, "#4aaa2a"),
            ]
            for x1, y1, x2, y2, col in layers:
                c.create_polygon(
                    (x1 + x2) // 2, y1, x1, y2, x2, y2, fill=col, outline=""
                )

        draw_pixel_tree(20, H - 200)
        draw_pixel_tree(80, H - 180)
        draw_pixel_tree(460, H - 200)
        draw_pixel_tree(520, H - 180)

        # Fruits scattered on ground
        fruit_positions = [
            (150, H - 100, "apple"),
            (195, H - 100, "strawberry"),
            (395, H - 100, "grape"),
            (440, H - 100, "apple"),
        ]
        for fx, fy, ft in fruit_positions:
            cx2, cy2 = fx, fy
            if ft == "apple":
                self.draw_apple(cx2, cy2)
            elif ft == "strawberry":
                self.draw_strawberry(cx2, cy2)
            else:
                self.draw_grape(cx2, cy2)

        #  Panel
        px, py = 110, 140
        pw, ph = 380, 240

        # Shadow
        c.create_rectangle(
            px + 6, py + 6, px + pw + 6, py + ph + 6, fill="#1a4a0a", outline=""
        )
        # Panel background
        c.create_rectangle(
            px, py, px + pw, py + ph, fill="#fffde7", outline="#4a8a1a", width=4
        )
        # Pixel corner squares
        corner_size = 12
        for cx3, cy3 in [
            (px, py),
            (px + pw - corner_size, py),
            (px, py + ph - corner_size),
            (px + pw - corner_size, py + ph - corner_size),
        ]:
            c.create_rectangle(
                cx3,
                cy3,
                cx3 + corner_size,
                cy3 + corner_size,
                fill="#4a8a1a",
                outline="",
            )

        # Badge bar
        c.create_rectangle(
            px + 20, py + 16, px + pw - 20, py + 44, fill="#4a8a1a", outline=""
        )
        c.create_text(
            px + pw // 2,
            py + 30,
            text="★  WILD HARVEST  ★",
            fill="#ffe97a",
            font=("Courier", 10, "bold"),
        )

        # Dashed divider
        for dx in range(px + 20, px + pw - 20, 14):
            c.create_rectangle(dx, py + 52, dx + 8, py + 56, fill="#4a8a1a", outline="")

        # Main title
        c.create_text(
            px + pw // 2 + 3,
            py + 100 + 3,
            text="CONGRATULATIONS!",
            fill="#1a4a0a",
            font=("Courier", 18, "bold"),
        )

        c.create_text(
            px + pw // 2 + 2,
            py + 135 + 2,
            text="YOU WIN!",
            fill="#1a4a0a",
            font=("Courier", 20, "bold"),
        )

        # Dashed divider 2
        for dx in range(px + 20, px + pw - 20, 14):
            c.create_rectangle(
                dx, py + 155, dx + 8, py + 159, fill="#4a8a1a", outline=""
            )

        # Subtitle
        c.create_text(
            px + pw // 2,
            py + 178,
            text="ALL FRUITS COLLECTED",
            fill="#4a8a1a",
            font=("Courier", 9, "bold"),
        )

        # Fruit icons row
        icon_y = py + 205
        for i, emoji in enumerate(["🍎", "🍓", "🍇"]):
            c.create_text(px + 110 + i * 70, icon_y, text=emoji, font=("Arial", 18))

        # Play Again button
        btn_x1, btn_y1 = px + 110, py + ph + 16
        btn_x2, btn_y2 = px + pw - 110, py + ph + 48
        self.win_btn = c.create_rectangle(
            btn_x1,
            btn_y1,
            btn_x2,
            btn_y2,
            fill="#4a8a1a",
            outline="#2d6010",
            width=2,
            tags="win_btn",
        )
        c.create_rectangle(
            btn_x1, btn_y2, btn_x2, btn_y2 + 5, fill="#2d6010", outline=""
        )
        self.win_btn_text = c.create_text(
            (btn_x1 + btn_x2) // 2,
            (btn_y1 + btn_y2) // 2,
            text="▶  PLAY AGAIN",
            fill="white",
            font=("Courier", 10, "bold"),
            tags="win_btn",
        )
        c.tag_bind(
            "win_btn", "<Enter>", lambda e: c.itemconfig(self.win_btn, fill="#5aaa22")
        )
        c.tag_bind(
            "win_btn", "<Leave>", lambda e: c.itemconfig(self.win_btn, fill="#4a8a1a")
        )
        c.tag_bind("win_btn", "<Button-1>", lambda e: self.restart_game())

    # ─────────────────────────────────────────────
    #   GAME OVER SCREEN
    # ─────────────────────────────────────────────
    def draw_game_over_screen(self):
        c = self.canvas
        W, H = BOARD_WIDTH, BOARD_HEIGHT
        c.create_rectangle(0, 0, W, H, fill="#1a0000", outline="")
        c.create_text(
            W // 2 + 3,
            H // 2 - 20 + 3,
            text="💀  GAME OVER  💀",
            fill="#660000",
            font=("Courier", 22, "bold"),
        )
        c.create_text(
            W // 2,
            H // 2 - 20,
            text="💀  GAME OVER  💀",
            fill="#CC0000",
            font=("Courier", 22, "bold"),
        )
        c.create_text(
            W // 2,
            H // 2 + 24,
            text=f"Fruits collected: {self.fruits_collected}/{self.max_fruits}",
            fill="#AA4444",
            font=("Courier", 11),
        )

        btn_x1, btn_y1 = W // 2 - 80, H // 2 + 60
        btn_x2, btn_y2 = W // 2 + 80, H // 2 + 96
        self.over_btn = c.create_rectangle(
            btn_x1,
            btn_y1,
            btn_x2,
            btn_y2,
            fill="#8B0000",
            outline="#CC0000",
            width=2,
            tags="over_btn",
        )
        c.create_text(
            (btn_x1 + btn_x2) // 2,
            (btn_y1 + btn_y2) // 2,
            text="▶  TRY AGAIN",
            fill="white",
            font=("Courier", 10, "bold"),
            tags="over_btn",
        )
        c.tag_bind(
            "over_btn", "<Enter>", lambda e: c.itemconfig(self.over_btn, fill="#AA0000")
        )
        c.tag_bind(
            "over_btn", "<Leave>", lambda e: c.itemconfig(self.over_btn, fill="#8B0000")
        )
        c.tag_bind("over_btn", "<Button-1>", lambda e: self.restart_game())

    def restart_game(self):
        # Reset state
        self.player_hp = 100
        self.fruits_collected = 0
        self.fruits_carrying = 0
        self.game_active = True
        self.player_x = 1
        self.player_y = 1
        self.enemy_x = 10
        self.enemy_y = 10
        self.fruits = []
        self.obstacles = []
        self.update_hud()
        self.setup_game()

    def end_game(self, victory):
        self.game_active = False
        self.canvas.delete("all")
        if victory:
            self.draw_win_screen()
        else:
            self.draw_game_over_screen()


if __name__ == "__main__":
    root = tk.Tk()
    game = WildHarvestGame(root)
    root.mainloop()
