
from datetime import datetime
import math

# Total number of parking slots
TOTAL_SLOTS = 5

# Sample parking charges
FIRST_HOUR_CHARGE = 30
ADDITIONAL_HOUR_CHARGE = 20

# Data structures
parking_slots = [None] * TOTAL_SLOTS
waiting_queue = []
vehicle_records = {}

# 1. Park Vehicle
def park_vehicle():

    vehicle = input("Enter vehicle number: ").strip().upper()

    if vehicle == "":
        print("Vehicle number cannot be empty!")
        return

    if vehicle in vehicle_records:
        print("Vehicle already exists in the system!")
        return

    for i in range(TOTAL_SLOTS):

        if parking_slots[i] is None:

            parking_slots[i] = vehicle

            vehicle_records[vehicle] = {
                "status": "Parked",
                "slot": i + 1,
                "entry_time": datetime.now()
            }

            print("\nVehicle parked successfully!")
            print("Allocated Slot:", i + 1)
            print("Entry Time:", vehicle_records[vehicle]["entry_time"])

            return

    # If all slots are full
    waiting_queue.append(vehicle)

    vehicle_records[vehicle] = {
        "status": "Waiting",
        "slot": None,
        "entry_time": None
    }

    print("\nParking is full!")
    print("Vehicle added to waiting queue.")

# 2. Display Parking Slots
def display_slots():

    print("\n===== PARKING SLOT STATUS =====")

    for i in range(TOTAL_SLOTS):

        if parking_slots[i] is None:
            print("Slot", i + 1, ": Available")
        else:
            print("Slot", i + 1, ": Occupied by", parking_slots[i])

# 3. Display Waiting Queue
def display_queue():

    print("\n===== WAITING QUEUE =====")

    if len(waiting_queue) == 0:
        print("No vehicles in waiting queue.")

    else:
        for i, vehicle in enumerate(waiting_queue):
            print(i + 1, ".", vehicle)

# 4. Remove Vehicle and Generate Bill
def remove_vehicle():

    vehicle = input("Enter vehicle number to remove: ").strip().upper()

    if vehicle not in vehicle_records:
        print("Vehicle not found!")
        return

    record = vehicle_records[vehicle]

    # If vehicle is waiting
    if record["status"] == "Waiting":

        waiting_queue.remove(vehicle)
        del vehicle_records[vehicle]

        print("\nWaiting vehicle removed successfully.")
        print("No parking bill generated.")

        return

    # If vehicle is parked
    entry_time = record["entry_time"]
    exit_time = datetime.now()

    duration = exit_time - entry_time

    # Calculate billable hours
    total_seconds = duration.total_seconds()
    billed_hours = max(1, math.ceil(total_seconds / 3600))

    # Calculate parking fee
    if billed_hours == 1:
        fee = FIRST_HOUR_CHARGE
    else:
        fee = FIRST_HOUR_CHARGE + (
            (billed_hours - 1) * ADDITIONAL_HOUR_CHARGE
        )

    # Display parking receipt
    print("\n========== PARKING BILL ==========")
    print("Vehicle Number :", vehicle)
    print("Parking Slot   :", record["slot"])
    print("Entry Time     :", entry_time.strftime("%d-%m-%Y %H:%M:%S"))
    print("Exit Time      :", exit_time.strftime("%d-%m-%Y %H:%M:%S"))
    print("Duration       :", str(duration).split(".")[0])
    print("Billable Hours :", billed_hours)
    print("Total Amount   : Rs.", fee)
    print("==================================")

    # Free the parking slot
    slot_number = record["slot"]
    parking_slots[slot_number - 1] = None

    del vehicle_records[vehicle]

    print("\nVehicle removed successfully!")
    print("Slot", slot_number, "is now available.")

    # Allocate slot to first waiting vehicle
    if len(waiting_queue) > 0:

        next_vehicle = waiting_queue.pop(0)

        parking_slots[slot_number - 1] = next_vehicle

        vehicle_records[next_vehicle] = {
            "status": "Parked",
            "slot": slot_number,
            "entry_time": datetime.now()
        }

        print("\nWaiting vehicle allocated successfully!")
        print("Vehicle:", next_vehicle)
        print("Allocated Slot:", slot_number)
        print("Entry Time:", vehicle_records[next_vehicle]["entry_time"])

# 5. Search Vehicle
def search_vehicle():

    vehicle = input("Enter vehicle number to search: ").strip().upper()

    if vehicle not in vehicle_records:
        print("Vehicle not found!")
        return

    record = vehicle_records[vehicle]

    print("\n===== VEHICLE DETAILS =====")
    print("Vehicle Number:", vehicle)
    print("Status:", record["status"])

    if record["status"] == "Parked":

        print("Parking Slot:", record["slot"])
        print("Entry Time:", record["entry_time"])

    else:

        position = waiting_queue.index(vehicle) + 1
        print("Waiting Queue Position:", position)

# Main Menu
while True:

    print("\n===== SMART PARKING SYSTEM =====")
    print("1. Park Vehicle")
    print("2. Display Parking Slots")
    print("3. Display Waiting Queue")
    print("4. Remove Vehicle and Generate Bill")
    print("5. Search Vehicle")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        park_vehicle()

    elif choice == "2":
        display_slots()

    elif choice == "3":
        display_queue()

    elif choice == "4":
        remove_vehicle()

    elif choice == "5":
        search_vehicle()

    elif choice == "6":
        print("Thank you for using Smart Parking System!")
        break

    else:
        print("Invalid choice! Please try again.")