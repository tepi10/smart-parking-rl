import pygame
import random
import time
import matplotlib.pyplot as plt

# Initialize pygame
pygame.init()

# Screen settings
WIDTH = 900
HEIGHT = 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Smart Parking Allocation using Q-Learning")

# Colors
WHITE = (240, 240, 240)
BLACK = (0, 0, 0)
GREEN = (0, 200, 0)
RED = (200, 0, 0)
BLUE = (0, 100, 255)
DARK_GRAY = (60, 60, 60)
YELLOW = (255, 215, 0)

# Font
font = pygame.font.SysFont(None, 36)

# Parking slot settings
slot_width = 100
slot_height = 180
gap = 20
start_x = 50
start_y = 100

# Parking slots
# 0 = empty
# 1 = occupied
parking_slots = [0, 0, 0, 0, 0, 0]

# Q-Table for learning
q_table = [0, 0, 0, 0, 0, 0]

# Statistics
cars_parked = 0
total_reward = 0
reward_history = []

# Learning rate
alpha = 0.5

# Timer settings
last_car_time = time.time()
car_interval = 3

# Car animation variables
car_x = -100
car_y = 170
moving_car = False
target_slot = None
car_speed = 5

# Function to display learning graph
def show_graph():
    plt.plot(reward_history)
    plt.title("Learning Progress")
    plt.xlabel("Cars Parked")
    plt.ylabel("Total Reward")
    plt.show()

running = True

while running:

    screen.fill(WHITE)

    # Title
    title = font.render("Smart Parking Allocation using Q-Learning", True, BLACK)
    screen.blit(title, (180, 30))

    # Draw parking slots
    for i in range(6):

        x = start_x + i * (slot_width + gap)

        color = RED if parking_slots[i] == 1 else GREEN

        pygame.draw.rect(screen, color, (x, start_y, slot_width, slot_height), border_radius=10)

        pygame.draw.rect(
            screen,
            DARK_GRAY,
            (x, start_y, slot_width, slot_height),
            3,
            border_radius=10
        )

        # Slot label
        label = font.render(f"A{i+1}", True, BLACK)
        screen.blit(label, (x + 30, start_y + 50))

        # Show parked car symbol
        if parking_slots[i] == 1:
            car_text = font.render("PARKED", True, YELLOW)
            screen.blit(car_text, (x + 5, start_y + 120))

        # Q-value display
        q_text = font.render(f"Q:{round(q_table[i],1)}", True, BLUE)
        screen.blit(q_text, (x + 10, start_y + 110))

    # Car arrival logic
    current_time = time.time()

    if current_time - last_car_time > car_interval:

        # Find empty slots
        empty_slots = [i for i in range(6) if parking_slots[i] == 0]

        if empty_slots and not moving_car:

            # AI chooses best slot using Q-values
            chosen_slot = max(empty_slots, key=lambda x: q_table[x])

            # Start moving car animation
            moving_car = True
            target_slot = chosen_slot

        last_car_time = current_time

    # Car movement animation
    if moving_car and target_slot is not None:

        target_x = start_x + target_slot * (slot_width + gap) + 20

        # Move car
        if car_x < target_x:
            car_x += car_speed

        else:
            # Park the car
            parking_slots[target_slot] = 1

            # Reward system
            reward = 10 - target_slot

            # Update Q-table
            q_table[target_slot] = q_table[target_slot] + alpha * (
                reward - q_table[target_slot]
            )

            cars_parked += 1
            total_reward += reward
            reward_history.append(total_reward)

            print(f"Car parked at Slot A{target_slot+1}")
            print(f"Reward: {reward}")
            print(f"Updated Q-table: {q_table}")

            # Reset car
            moving_car = False
            car_x = -100
            target_slot = None

    # Draw moving car
    if moving_car:
        pygame.draw.rect(screen, BLUE, (car_x, car_y, 60, 40))

    # Reset when full
    if all(slot == 1 for slot in parking_slots):

        pygame.time.delay(2000)

        parking_slots = [0, 0, 0, 0, 0, 0]

        print("Parking lot reset")

    # Available slots status
    available_slots = parking_slots.count(0)

    status_text = font.render(
        f"Available Slots: {available_slots}",
        True,
        DARK_GRAY
    )

    screen.blit(status_text, (50, 300))

    # Display statistics
    stats1 = font.render(f"Cars Parked: {cars_parked}", True, BLACK)
    screen.blit(stats1, (50, 350))

    stats2 = font.render(f"Total Reward: {total_reward}", True, BLACK)
    screen.blit(stats2, (350, 350))

    # Footer
    footer = font.render(
        "AI-Based Parking Allocation using Q-Learning",
        True,
        DARK_GRAY
    )

    screen.blit(footer, (180, 450))

    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    pygame.display.update()

pygame.quit()

show_graph()