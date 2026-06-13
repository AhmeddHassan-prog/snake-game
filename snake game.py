import tkinter as tk
import random

class SnakeGame(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Snake Game")
        self.snake = [(20, 20), (10, 20), (0, 20), (-10, 20), (-20, 20)]  # Start with longer snake
        self.food = self.place_food()
        self.direction = 'Right'
        self.bind("<KeyPress>", self.change_direction)
        self.canvas = tk.Canvas(self, bg="white", height=400, width=400)
        self.canvas.pack()
        self.run_game()  # Start the game loop

    def place_food(self):
        x = random.randint(0, 39) * 10
        y = random.randint(0, 39) * 10
        return (x, y)

    def change_direction(self, event):
        # Change direction if it's not the opposite direction
        if event.keysym in ('Left', 'Right', 'Up', 'Down'):
            new_direction = event.keysym
            if (new_direction == 'Left' and not self.direction == 'Right' or
                new_direction == 'Right' and not self.direction == 'Left' or
                new_direction == 'Up' and not self.direction == 'Down' or
                new_direction == 'Down' and not self.direction == 'Up'):
                self.direction = new_direction

    def run_game(self):
        self.update_snake()
        self.check_collisions()
        self.after(100, self.run_game)

    def update_snake(self):
        head_x, head_y = self.snake[0]
        if self.direction == 'Right':
            head_x += 10
        elif self.direction == 'Left':
            head_x -= 10
        elif self.direction == 'Up':
            head_y -= 10
        elif self.direction == 'Down':
            head_y += 10

        # Wrap around the screen
        head_x = head_x % 400
        head_y = head_y % 400

        new_head = (head_x, head_y)
        self.snake = [new_head] + self.snake[:-1]

        if new_head == self.food:
            self.snake.append(self.snake[-1])
            self.food = self.place_food()

        self.canvas.delete("all")
        
        # Draw snake with curved oval segments and tapering size
        snake_length = len(self.snake)
        for i, (x, y) in enumerate(self.snake):
            # Calculate segment size - tapering from head to tail
            if i == 0:  # Head - largest
                size = 12
                fill_color = "#2E8B57"  # Darker green for head
                outline_color = "#1E5B39"
            else:
                # Gradually decrease size towards tail
                progress = i / snake_length
                size = max(6, int(10 * (1 - progress * 0.5)))  # Taper from 10 to 6
                
                # Gradient color from head to tail
                green_intensity = int(179 - progress * 50)  # Fade from bright to darker
                fill_color = f"#{50:02x}{green_intensity:02x}{50:02x}"
                outline_color = f"#{30:02x}{green_intensity-30:02x}{30:02x}"
            
            # Draw oval segment (curved like a snake body)
            offset = (10 - size) // 2
            self.canvas.create_oval(x + offset, y + offset, x + offset + size, y + offset + size, 
                                   fill=fill_color, outline=outline_color, width=1, tag="snake")
            
            # Add eyes to the head
            if i == 0:
                eye_color = "white"
                pupil_color = "black"
                eye_size = 3
                pupil_size = 1.5
                
                if self.direction == 'Right':
                    self.canvas.create_oval(x + 7, y + 3, x + 7 + eye_size, y + 3 + eye_size, fill=eye_color, tag="snake")
                    self.canvas.create_oval(x + 7, y + 6, x + 7 + eye_size, y + 6 + eye_size, fill=eye_color, tag="snake")
                    self.canvas.create_oval(x + 8, y + 3.5, x + 8 + pupil_size, y + 3.5 + pupil_size, fill=pupil_color, tag="snake")
                    self.canvas.create_oval(x + 8, y + 6.5, x + 8 + pupil_size, y + 6.5 + pupil_size, fill=pupil_color, tag="snake")
                elif self.direction == 'Left':
                    self.canvas.create_oval(x + 2, y + 3, x + 2 + eye_size, y + 3 + eye_size, fill=eye_color, tag="snake")
                    self.canvas.create_oval(x + 2, y + 6, x + 2 + eye_size, y + 6 + eye_size, fill=eye_color, tag="snake")
                    self.canvas.create_oval(x + 2, y + 3.5, x + 2 + pupil_size, y + 3.5 + pupil_size, fill=pupil_color, tag="snake")
                    self.canvas.create_oval(x + 2, y + 6.5, x + 2 + pupil_size, y + 6.5 + pupil_size, fill=pupil_color, tag="snake")
                elif self.direction == 'Up':
                    self.canvas.create_oval(x + 3, y + 2, x + 3 + eye_size, y + 2 + eye_size, fill=eye_color, tag="snake")
                    self.canvas.create_oval(x + 6, y + 2, x + 6 + eye_size, y + 2 + eye_size, fill=eye_color, tag="snake")
                    self.canvas.create_oval(x + 3.5, y + 2, x + 3.5 + pupil_size, y + 2 + pupil_size, fill=pupil_color, tag="snake")
                    self.canvas.create_oval(x + 6.5, y + 2, x + 6.5 + pupil_size, y + 2 + pupil_size, fill=pupil_color, tag="snake")
                elif self.direction == 'Down':
                    self.canvas.create_oval(x + 3, y + 7, x + 3 + eye_size, y + 7 + eye_size, fill=eye_color, tag="snake")
                    self.canvas.create_oval(x + 6, y + 7, x + 6 + eye_size, y + 7 + eye_size, fill=eye_color, tag="snake")
                    self.canvas.create_oval(x + 3.5, y + 7.5, x + 3.5 + pupil_size, y + 7.5 + pupil_size, fill=pupil_color, tag="snake")
                    self.canvas.create_oval(x + 6.5, y + 7.5, x + 6.5 + pupil_size, y + 7.5 + pupil_size, fill=pupil_color, tag="snake")
        
        # Draw food as a circle
        self.canvas.create_oval(self.food[0] + 1, self.food[1] + 1, self.food[0] + 9, self.food[1] + 9, 
                               fill="red", outline="#8B0000", width=1, tag="food")

    def check_collisions(self):
        head_x, head_y = self.snake[0]

        for segment in self.snake[1:]:
            if head_x == segment[0] and head_y == segment[1]:
                self.reset_game()

    def reset_game(self):
        self.snake = [(20, 20), (10, 20), (0, 20), (-10, 20), (-20, 20)]  # Reset with longer snake
        self.direction = 'Right'

if __name__ == "__main__":
    game = SnakeGame()
    game.mainloop()
