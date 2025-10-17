import tkinter as tk
import random

class Vehicle:
    def __init__(self, canvas, x, y, dx, dy, color="blue", emergency=False):
        self.canvas = canvas
        self.x = x
        self.y = y
        self.dx = dx  # direction x
        self.dy = dy  # direction y
        self.color = "red" if emergency else color
        self.emergency = emergency
        self.shape = self.canvas.create_rectangle(self.x, self.y, self.x + 20, self.y + 40, fill=self.color)

    def move(self):
        self.canvas.move(self.shape, self.dx, self.dy)
        pos = self.canvas.coords(self.shape)
        # Reset position if car leaves screen
        if pos[1] < -50 or pos[1] > 600 or pos[0] < -50 or pos[0] > 600:
            self.reset()

    def reset(self):
        self.canvas.coords(self.shape, 280, 550, 300, 590)
        self.dx, self.dy = 0, -5


class TrafficLight:
    def __init__(self, canvas, x, y):
        self.canvas = canvas
        self.x = x
        self.y = y
        self.color = "red"
        self.signal = self.canvas.create_oval(self.x, self.y, self.x + 30, self.y + 30, fill=self.color)

    def change(self):
        if self.color == "red":
            self.color = "green"
        else:
            self.color = "red"
        self.canvas.itemconfig(self.signal, fill=self.color)


class TrafficSimulator:
    def __init__(self, root):
        self.root = root
        self.root.title("Traffic Simulator (Python Tkinter)")
        self.canvas = tk.Canvas(root, width=600, height=600, bg="gray")
        self.canvas.pack()

        # Draw intersection
        self.canvas.create_rectangle(250, 0, 350, 600, fill="darkgray")  # vertical road
        self.canvas.create_rectangle(0, 250, 600, 350, fill="darkgray")  # horizontal road

        # Traffic light
        self.light = TrafficLight(self.canvas, 260, 260)

        # Vehicles
        self.vehicles = [
            Vehicle(self.canvas, 280, 550, 0, -5),  # Up
        ]

        self.update_simulation()
        self.root.after(4000, self.change_light)

    def update_simulation(self):
        for v in self.vehicles:
            if self.light.color == "green" or v.emergency:
                v.move()
        self.root.after(100, self.update_simulation)

    def change_light(self):
        self.light.change()
        self.root.after(4000, self.change_light)


if __name__ == "__main__":
    root = tk.Tk()
    sim = TrafficSimulator(root)
    root.mainloop()
