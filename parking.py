import tkinter as tk
import webbrowser
from PIL import ImageTk, Image
import csv
from datetime import datetime
import urllib.parse

def destroy():
    global val
    val = 0
    total_amount = calculate_payment()  # Calculate total payment
    payment_url = f"payment.html?amount={total_amount}"  # Create the payment URL with the amount
    webbrowser.open("D:\Sem 5\parking-management-system-main\payment.html")  # Open the payment page in the browser
    root.destroy()
    Default()

def Default():
    global x
    global val
    root1 = tk.Tk()
    root1.geometry("800x500")
    root1.title("Parking Manager")
    width = root1.winfo_screenwidth()
    height = root1.winfo_screenheight()
    root1.geometry("%dx%d" % (width, height))
    root1.resizable(True, True)

    imgTemp = Image.open("pm.png")
    img2 = imgTemp.resize((width, height))
    if img2.mode != 'RGBA':
        img2 = img2.convert('RGBA')
    img_op = img2.copy()
    img_op.putalpha(200)
    img = ImageTk.PhotoImage(img_op)
    image_label = tk.Label(root1, image=img)
    image_label.pack(side='top', fill="x", expand=True)
    label = tk.Label(root1, text="Parking Manager", font=("Arial", 20))
    label.pack(padx=20, pady=20)
    
    x = int(input("Enter car ID: "))  # Simulate car ID input
    occupied.append(x)
    
    current_datetime = datetime.now()
    formatted_datetime = current_datetime.strftime("%H:%M on %d-%m-%Y")  # Format the date and time
    
    if occupied.count(x) <= 1:
        entry_dict[x] = current_datetime  # Store the entry time
        print(f"Car {x} entered at {formatted_datetime}")
        root1.destroy()
        allotment()
    elif occupied.count(x) % 2 == 0 and occupied.count(x) > 1:
        t = dic[x]
        occupancy[t[0] // 2][t[1] // 2] = False
        val = 1
        exit_time = datetime.now()  # Capture the exit time
        duration = exit_time - entry_dict[x]
        minutes, seconds = divmod(duration.total_seconds(), 60)
        exit_time_formatted = exit_time.strftime("%H:%M on %d-%m-%Y")
        entry_time_formatted = entry_dict[x].strftime("%H:%M on %d-%m-%Y")
        
        print(f"Car {x} exited at {exit_time_formatted}")
        print(f"Duration: {int(minutes)} Minutes {int(seconds)} Seconds (Entered at {entry_time_formatted})")
        root1.destroy()
        allotment()

    root1.mainloop()

def calculate_payment():
    # Calculate the parking fee based on entry time and current time
    exit_time = datetime.now()
    duration = exit_time - entry_dict[x]
    total_hours = duration.total_seconds() // 3600  # Calculate hours
    total_amount = int(total_hours) * 40  # Rs. 40 per hour
    return total_amount

def allotment():
    global root
    global occupancy
    global val
    global dic
    global c
    
    root = tk.Tk()
    root.geometry("800x500")
    root.title("New")
    root.attributes('-fullscreen', True)
    root.configure(bg="white")
    details = cars[x]
    f1 = tk.Frame(root, bg="white", relief="flat", borderwidth=1)
    f1.pack(side="left", fill="y")
    l = tk.Label(f1, text="   CAR DETAILS\n\n\nCar Brand : " + details[2] + "\n\nModel : " + details[3] + "\n\nNumber_Plate : " + details[1] + "\n\nFuel type : " + details[4], font=("Arial", 20))
    l.pack(padx=100, pady=130)
    b = tk.Button(text="Collect Receipt", padx=10, pady=10, command=destroy)
    b.pack(pady=50)
    car_img = Image.open("car.jpg")
    car_img = car_img.resize((70, 95))
    car_img_g = car_img.copy()
    car_img_g.putalpha(100)
    car_img = ImageTk.PhotoImage(car_img_g)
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
            if row % 2 != 0:
                if column % 2 != 0:
                    frame = tk.Frame(container, width=70, height=90, bg="lightgray", relief="flat")
                    frame.grid(row=row, column=column, padx=0, pady=0)
                    label1 = tk.Label(frame, image=road_mid)
                    label1.pack()
                else:
                    frame = tk.Frame(container, width=70, height=90, bg="lightgray", relief="flat")
                    frame.grid(row=row, column=column, padx=0, pady=0)
                    label1 = tk.Label(frame, image=road_hor)
                    label1.pack()
            elif column % 2 != 0:
                frame = tk.Frame(container, width=70, height=100, bg="lightgray", relief="flat")
                frame.grid(row=row, column=column, padx=0, pady=0)
                label1 = tk.Label(frame, image=road_ver)
                label1.pack()
            elif row % 2 == 0 and column % 2 == 0:
                if occupancy[row // 2][column // 2] == True:
                    frame = tk.Frame(container, width=70, height=100, bg="green", relief="solid", borderwidth=1)
                    frame.grid(row=row, column=column, padx=0, pady=0)
                    label1 = tk.Label(frame, image=car_occ)
                    label1.pack()
                elif occupancy[row // 2][column // 2] == False and val == 0:
                    frame = tk.Frame(container, width=70, height=100, bg="lightgray", relief="solid", borderwidth=1)
                    frame.grid(row=row, column=column, padx=0, pady=0)
                    label1 = tk.Label(frame, image=car_all)
                    label1.pack()
                    dic[x] = (row, column)
                    occupancy[row // 2][column // 2] = True
                    val += 1
                elif occupancy[row // 2][column // 2] == False and val != 0:
                    frame = tk.Frame(container, width=70, height=100, bg="lightgray", relief="solid", borderwidth=1)
                    frame.grid(row=row, column=column, padx=0, pady=0)
                    label1 = tk.Label(frame, image=car_img)
                    label1.pack()
    print(available)
    print(occupied)
    print(dic)
    root.mainloop()

available = [i for i in range(0, 24)]
occupied = []
val = 0
occupancy = [[False, False, False, False, False, False], [False, False, False, False, False, False], [False, False, False, False, False, False], [False, False, False, False, False, False]]
entry_dict = {}
dic = {}
c = 0
cars = {}
file = open("car_details.csv", "r")
reader = csv.reader(file)
for i in reader:
    cars[int(i[0])] = i[1:]
Default()
