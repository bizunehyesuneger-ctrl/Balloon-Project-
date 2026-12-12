import tkinter as tk
from tkinter import messagebox

# Physics constant
G = 9.81


def calculate():

    try:
        # Get user numbers
        air_density = float(density_entry.get())
        volume = float(volume_entry.get())
        gravity = float(gravity_entry.get())

        if air_density <= 0 or volume <= 0 or gravity <= 0:
            messagebox.showerror("Error", "Enter positive numbers!")
            return

        # Apply the formula
        buoyant_force = air_density * volume * gravity

        # Show result
        result_label.config(
            text=f"Buoyant Force = {buoyant_force:.4f} N"
        )

        # Start animation
        start_animation(buoyant_force)

    except ValueError:
        messagebox.showerror("Error", "Enter valid numbers!")


def start_animation(force):

    global balloon_y, animation_running

    animation_running = False
    canvas.delete("all")

    balloon_y = 300

    # Draw sky
    canvas.create_text(
        250, 30,
        text="HELIUM BALLOON SIMULATION",
        fill="white",
        font=("Consolas", 14, "bold")
    )

    # Draw balloon
    balloon = canvas.create_oval(
        200, balloon_y,
        280, balloon_y + 100,
        fill="#e74c3c",
        outline="white",
        width=2,
        tags="balloon"
    )

    # Balloon string
    canvas.create_line(
        240, balloon_y + 100,
        240, balloon_y + 130,
        fill="white",
        tags="string"
    )

    # Force display
    canvas.create_text(
        250, 75,
        text=f"Upward Force: {force:.4f} N",
        fill="#f1c40f",
        font=("Consolas", 12, "bold")
    )

    animation_running = True

    # Animation speed is illustrative, not physical
    speed = min(8, max(1, force * 0.3))

    animate(speed)


def animate(speed):

    global balloon_y, animation_running

    if not animation_running:
        return

    if balloon_y > 60:

        balloon_y -= speed

        canvas.move("balloon", 0, -speed)
        canvas.move("string", 0, -speed)

        root.after(30, lambda: animate(speed))

    else:
        animation_running = False

        canvas.create_text(
            250, 120,
            text="BALLOON REACHED THE TOP!",
            fill="#2ecc71",
            font=("Consolas", 11, "bold")
        )


def stop_animation():

    global animation_running
    animation_running = False


# Main window
root = tk.Tk()
root.title("Buoyant Force Calculator")
root.geometry("600x700")
root.config(bg="#141917")


# Heading
tk.Label(
    root,
    text="BUOYANT FORCE SIMULATOR",
    font=("Consolas", 19, "bold"),
    fg="#e74c3c",
    bg="#141917"
).pack(pady=20)


# Input fields
def create_input(label, default):

    tk.Label(
        root,
        text=label,
        font=("Consolas", 11),
        fg="white",
        bg="#141917"
    ).pack()

    entry = tk.Entry(
        root,
        font=("Consolas", 12),
        justify="center"
    )

    entry.insert(0, default)
    entry.pack(pady=7)

    return entry


density_entry = create_input("Air Density (kg/m³)", "1.225")
volume_entry = create_input("Balloon Volume (m³)", "1")
gravity_entry = create_input("Gravity (m/s²)", "9.81")


# Calculate button
tk.Button(
    root,
    text="CALCULATE & ANIMATE",
    font=("Consolas", 12, "bold"),
    bg="#9e2e2b",
    fg="white",
    command=calculate
).pack(pady=15)


# Stop button
tk.Button(
    root,
    text="STOP",
    command=stop_animation
).pack()


# Result
result_label = tk.Label(
    root,
    text="Result will appear here",
    font=("Consolas", 13, "bold"),
    fg="#2ecc71",
    bg="#141917"
)
result_label.pack(pady=15)


# Animation area
canvas = tk.Canvas(
    root,
    width=500,
    height=400,
    bg="#243746",
    highlightthickness=0
)
canvas.pack(pady=10)


animation_running = False
balloon_y = 300

root.mainloop()
