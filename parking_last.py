import tkinter as tk
import webbrowser
from PIL import ImageTk, Image
import csv
from datetime import datetime

# Initialize global variables
occupied = []
entry_dict = {}
dic = {}
occupancy = [[False] * 6 for _ in range(8)]  # 7 rows and 11 columns (road + parking)
cars = {}
val = 0

def destroy():
    global val
    val = 0
    total_amount = calculate_payment()  # Calculate total payment
    payment_url = f"payment.html?amount={total_amount}"  # Create the payment URL with the amount
    webbrowser.open(payment_url)  # Open the payment page in the browser
    root.destroy()
    default_window()

def default_window():
    global x
    global val

    root1 = tk.Tk()
    root1.geometry("800x500")
    root1.title("Parking Manager")
    
    width = root1.winfo_screenwidth()
    height = root1.winfo_screenheight()
    root1.geometry(f"{width}x{height}")
    root1.resizable(True, True)

    # Load and configure background image
    img_temp = Image.open("pm.png").resize((width, height))
    img_op = img_temp.convert('RGBA')
    img_op.putalpha(200)
    img = ImageTk.PhotoImage(img_op)
    
    image_label = tk.Label(root1, image=img)
    image_label.pack(side='top', fill="x", expand=True)

    label = tk.Label(root1, text="Parking Manager", font=("Arial", 20))
    label.pack(padx=20, pady=20)
    
    # Get car ID from user input
    try:
        x = int(input("Enter car ID: "))  # Simulate car ID input
        if x not in cars:
            print("Car ID not found. Please enter a valid ID.")
            root1.destroy()
            return
    except ValueError:
        print("Invalid input. Please enter a numeric car ID.")
        root1.destroy()
        return

    occupied.append(x)
    
    current_datetime = datetime.now()
    formatted_datetime = current_datetime.strftime("%H:%M on %d-%m-%Y")  # Format the date and time
    
    if occupied.count(x) <= 1:
        entry_dict[x] = current_datetime  # Store the entry time
        print(f"Car {x} entered at {formatted_datetime}")
        root1.destroy()
        allotment()
    elif occupied.count(x) % 2 == 0 and occupied.count(x) > 1:
        handle_exit(x)

    root1.mainloop()

def handle_exit(car_id):
    global val
    t = dic[car_id]
    occupancy[t[0] // 2][t[1] // 2] = False
    val = 1
    exit_time = datetime.now()  # Capture the exit time
    duration = exit_time - entry_dict[car_id]
    minutes, seconds = divmod(duration.total_seconds(), 60)
    exit_time_formatted = exit_time.strftime("%H:%M on %d-%m-%Y")
    entry_time_formatted = entry_dict[car_id].strftime("%H:%M on %d-%m-%Y")
    
    print(f"Car {car_id} exited at {exit_time_formatted}")
    print(f"Duration: {int(minutes)} Minutes {int(seconds)} Seconds (Entered at {entry_time_formatted})")
    root1.destroy()
    allotment()

def calculate_payment():
    # Calculate the parking fee based on entry time and current time
    exit_time = datetime.now()
    duration = exit_time - entry_dict[x]
    total_hours = duration.total_seconds() // 3600  # Calculate hours
    total_amount = int(total_hours) * 40  # Rs. 40 per hour
    return total_amount

def payment():
    url = "D:\Sem 5\parking-management-system-main\payment.html"
    webbrowser.open(url)

def allotment():
    global root
    global occupancy
    global val
    global dic

    root = tk.Tk()
    root.geometry("800x500")
    root.title("Parking Allotment")
    root.attributes('-fullscreen', True)
    root.configure(bg="white")

    details = cars[x]
    f1 = tk.Frame(root, bg="white", relief="flat", borderwidth=1)
    f1.pack(side="left", fill="y")
    
    # Display car details
    l = tk.Label(f1, text=f"CAR DETAILS\n\nCar Brand: {details[2]}\n\nModel: {details[3]}\n\nNumber Plate: {details[1]}\n\nFuel Type: {details[4]}", font=("Arial", 20))
    l.pack(padx=100, pady=130)

    b = tk.Button(text="Collect Receipt", padx=10, pady=10, command=destroy)
    b.pack(pady=50)

    # Load parking lot images
    load_parking_lot_images()

    root.mainloop()

def load_parking_lot_images():
    global available  # Declare available as a global variable
    available = []  # Initialize available list
    occupied_slots = []  # List to track occupied slots

    # Load images for parking lot visualization
    car_img = Image.open("car.jpg").resize((70, 95)).convert("RGBA")
    car_img.putalpha(100)
    car_all = ImageTk.PhotoImage(Image.open("car_all.jpg").resize((70, 95)))
    car_occ = ImageTk.PhotoImage(Image.open("car_occ.png").resize((70, 95)))
    road_ver = ImageTk.PhotoImage(Image.open("road_ver.png").resize((25, 95)))
    road_hor = ImageTk.PhotoImage(Image.open("road_hor.png").resize((76, 25)))
    road_mid = ImageTk.PhotoImage(Image.open("road_mid.png").resize((25, 25)))

    container = tk.Frame(root)
    container.configure(bg="white")
    container.pack(fill="both", expand=True)

    for row in range(7):
        for column in range(11):
            create_parking_slot(container, row, column, road_ver, road_hor, road_mid, car_occ, car_all)

    # Collect available and occupied slots
    for r in range(7):
        for c in range(11):
            if occupancy[r // 2][c // 2]:
                occupied_slots.append((r, c))
            else:
                available.append((r, c))

    print("Available slots:", available)
    print("Occupied slots:", occupied_slots)
    print("Dictionary of occupied slots:", dic)

def create_parking_slot(container, row, column, road_ver, road_hor, road_mid, car_occ, car_all):
    global val
    if row % 2 != 0:  # Road row
        frame = tk.Frame(container, width=70, height=90, bg="lightgray", relief="flat")
        frame.grid(row=row, column=column, padx=0, pady=0)
        label1 = tk.Label(frame, image=road_mid if column % 2 != 0 else road_hor)
        label1.pack()
    elif column % 2 != 0:  # Road column
        frame = tk.Frame(container, width=70, height=90, bg="lightgray", relief="flat")
        frame.grid(row=row, column=column, padx=0, pady=0)
        label1 = tk.Label(frame, image=road_ver)
        label1.pack()
    elif row % 2 == 0 and column % 2 == 0:  # Parking slot
        if occupancy[row // 2][column // 2]:
            frame = tk.Frame(container, width=70, height=100, bg="green", relief="solid", borderwidth=1)
            frame.grid(row=row, column=column, padx=0, pady=0)
            label1 = tk.Label(frame, image=car_occ)
            label1.pack()
        else:
            frame = tk.Frame(container, width=70, height=100, bg="lightgray", relief="solid", borderwidth=1)
            frame.grid(row=row, column=column, padx=0, pady=0)
            label1 = tk.Label(frame, image=car_all)
            label1.pack()
            dic[x] = (row, column)
            occupancy[row // 2][column // 2] = True
            val += 1
    else:
        # Empty slot
        frame = tk.Frame(container, width=70, height=100, bg="lightgray", relief="solid", borderwidth=1)
        frame.grid(row=row, column=column, padx=0, pady=0)
        label1 = tk.Label(frame, image=car_img)
        label1.pack()

# Load car details from CSV file
with open("car_details.csv", "r") as file:
    reader = csv.reader(file)
    for i in reader:
        cars[int(i[0])] = i[1:]

default_window()
