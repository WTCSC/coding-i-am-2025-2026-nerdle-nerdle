#!/usr/bin/env python3
"""
System 32 - Legacy Desktop Environment Simulator
=================================================
A text-based desktop environment inspired by early 2000s systems.
This is intentionally written as monolithic "spaghetti code" for refactoring practice.

WARNING: This code is intentionally poorly structured for educational purposes!
Students should refactor this into proper modules (desktop_logic.py, display.py, data.py, main.py)
"""

import os
import time
import random
import json
from datetime import datetime

# Global variables (spaghetti code alert!)
desktop_state = "main"
current_user = "Guest"
system_time = datetime.now()
running_apps = []
desktop_items = ["My Computer", "Recycle Bin", "My Documents", "Network", "Control Panel"]
taskbar_apps = ["Start", "Calculator", "Notepad", "Paint", "Solitaire"]
open_windows = {}
file_system = {
    "C:\\": {
        "My Documents": {"resume.txt": "Professional resume content", "photos": {"vacation.jpg": "Beach photo"}},
        "Program Files": {"Calculator": "calc.exe", "Notepad": "notepad.exe", "Paint": "paint.exe"},
        "Windows": {"System32": {"important.dll": "Critical system file"}}
    }
}
current_path = "C:\\"
clipboard = ""
system_health = 100
virus_detected = False

def clear_screen():
    """Clear the terminal screen - works on most systems"""
    os.system('cls' if os.name == 'nt' else 'clear')

def draw_desktop():
    """Draw the main desktop interface - this function does too much!"""
    clear_screen()
    print("╔" + "═" * 78 + "╗")
    print("║" + f" System 32 Desktop Environment - User: {current_user}".ljust(77) + "║")
    print("║" + f" Time: {system_time.strftime('%H:%M:%S')} | Health: {system_health}%".ljust(77) + "║")
    if virus_detected:
        print("║" + " ⚠️  VIRUS DETECTED! System may be compromised!".ljust(77) + "║")
    print("╠" + "═" * 78 + "╣")
    
    # Desktop icons (poorly organized code!)
    for i, item in enumerate(desktop_items):
        if i < 5:
            print("║ " + f"📁 {item}".ljust(76) + "║")
    
    # Empty space
    for _ in range(10):
        print("║" + " " * 78 + "║")
    
    # Taskbar (mixing UI and logic - bad practice!)
    print("╠" + "═" * 78 + "╣")
    taskbar_str = "║ "
    for app in taskbar_apps:
        if app in running_apps:
            taskbar_str += f"[{app}] "
        else:
            taskbar_str += f" {app}  "
    taskbar_str = taskbar_str.ljust(77) + "║"
    print(taskbar_str)
    print("╚" + "═" * 78 + "╝")

def show_menu():
    """Show available actions - another function doing too much"""
    print("\nAvailable Actions:")
    print("1. Open Application")
    print("2. Browse Files")
    print("3. System Info")
    print("4. Change Time")
    print("5. Install Software")
    print("6. Run Disk Cleanup")
    print("7. Check for Viruses")
    print("8. Settings")
    print("9. Shutdown")
    print("0. Help")

def open_application():
    """Open an application - messy nested logic ahead!"""
    print("\nAvailable Applications:")
    for i, app in enumerate(taskbar_apps):
        print(f"{i+1}. {app}")
    
    try:
        choice = int(input("Select application (number): ")) - 1
        if 0 <= choice < len(taskbar_apps):
            app_name = taskbar_apps[choice]
            
            # Spaghetti code - each app handled differently!
            if app_name == "Calculator":
                run_calculator()
            elif app_name == "Notepad":
                run_notepad()
            elif app_name == "Paint":
                run_paint()
            elif app_name == "Solitaire":
                run_solitaire()
            elif app_name == "Start":
                show_start_menu()
            else:
                print(f"Opening {app_name}...")
                running_apps.append(app_name)
                time.sleep(1)
        else:
            print("Invalid selection!")
    except ValueError:
        print("Please enter a valid number!")

def run_calculator():
    """Simple calculator app - inline logic everywhere!"""
    print("\n=== CALCULATOR ===")
    print("Simple Calculator (type 'exit' to close)")
    running_apps.append("Calculator")
    
    while True:
        try:
            expr = input("Enter calculation (or 'exit'): ")
            if expr.lower() == 'exit':
                running_apps.remove("Calculator")
                break
            # Dangerous eval usage - bad practice!
            result = eval(expr)
            print(f"Result: {result}")
        except:
            print("Error in calculation!")

def run_notepad():
    """Text editor - more spaghetti code!"""
    print("\n=== NOTEPAD ===")
    running_apps.append("Notepad")
    text_content = ""
    
    while True:
        print(f"\nCurrent text:\n{text_content}")
        print("\n1. Add text  2. Clear  3. Save  4. Load  5. Exit")
        choice = input("Choose action: ")
        
        if choice == "1":
            new_text = input("Enter text to add: ")
            text_content += new_text + "\n"
        elif choice == "2":
            text_content = ""
            print("Text cleared!")
        elif choice == "3":
            filename = input("Enter filename: ")
            # Hardcoded file saving - bad design!
            if "My Documents" not in file_system["C:\\"]:
                file_system["C:\\"]["My Documents"] = {}
            file_system["C:\\"]["My Documents"][filename] = text_content
            print(f"Saved as {filename}")
        elif choice == "4":
            print("Available files:")
            if "My Documents" in file_system["C:\\"]:
                for fname in file_system["C:\\"]["My Documents"]:
                    if isinstance(file_system["C:\\"]["My Documents"][fname], str):
                        print(f"  {fname}")
                filename = input("Enter filename to load: ")
                if filename in file_system["C:\\"]["My Documents"]:
                    text_content = file_system["C:\\"]["My Documents"][filename]
                    print("File loaded!")
                else:
                    print("File not found!")
        elif choice == "5":
            running_apps.remove("Notepad")
            break

def run_paint():
    """ASCII art editor - terrible code organization!"""
    print("\n=== PAINT ===")
    running_apps.append("Paint")
    canvas = [["." for _ in range(20)] for _ in range(10)]
    
    while True:
        # Display canvas
        print("\nCanvas:")
        for row in canvas:
            print(" ".join(row))
        
        print("\n1. Draw  2. Clear  3. Save Art  4. Exit")
        choice = input("Choose action: ")
        
        if choice == "1":
            try:
                x = int(input("X position (0-19): "))
                y = int(input("Y position (0-9): "))
                char = input("Character to draw: ")[0] if input("Character to draw: ") else "*"
                if 0 <= x < 20 and 0 <= y < 10:
                    canvas[y][x] = char
                    print("Drawn!")
                else:
                    print("Position out of bounds!")
            except:
                print("Invalid input!")
        elif choice == "2":
            canvas = [["." for _ in range(20)] for _ in range(10)]
            print("Canvas cleared!")
        elif choice == "3":
            filename = input("Enter filename for artwork: ")
            artwork = "\n".join([" ".join(row) for row in canvas])
            if "My Documents" not in file_system["C:\\"]:
                file_system["C:\\"]["My Documents"] = {}
            file_system["C:\\"]["My Documents"][filename] = artwork
            print("Artwork saved!")
        elif choice == "4":
            running_apps.remove("Paint")
            break

def run_solitaire():
    """Simple card game - more messy code!"""
    print("\n=== SOLITAIRE ===")
    running_apps.append("Solitaire")
    score = 0
    cards_left = 52
    
    print("Welcome to Solitaire! (Simplified version)")
    
    while cards_left > 0:
        print(f"\nCards left: {cards_left}, Score: {score}")
        print("1. Draw card  2. Quit game")
        choice = input("Choose action: ")
        
        if choice == "1":
            # Random card logic - terrible randomness handling!
            card_value = random.randint(1, 13)
            suits = ["♠", "♥", "♣", "♦"]
            suit = random.choice(suits)
            
            if card_value == 1:
                card_name = "Ace"
            elif card_value == 11:
                card_name = "Jack"
            elif card_value == 12:
                card_name = "Queen"
            elif card_value == 13:
                card_name = "King"
            else:
                card_name = str(card_value)
            
            print(f"You drew: {card_name} of {suit}")
            score += card_value
            cards_left -= 1
            
            # Random win condition - bad game design!
            if card_value > 10:
                print("High card! Bonus points!")
                score += 10
                
        elif choice == "2":
            break
        else:
            print("Invalid choice!")
    
    print(f"Game over! Final score: {score}")
    running_apps.remove("Solitaire")

def show_start_menu():
    """Start menu - more terrible organization!"""
    print("\n=== START MENU ===")
    print("1. Programs")
    print("2. Settings")
    print("3. Search")
    print("4. Run...")
    print("5. Shutdown")
    
    choice = input("Select option: ")
    if choice == "1":
        print("Programs: Calculator, Notepad, Paint, Solitaire")
    elif choice == "2":
        system_settings()
    elif choice == "3":
        search_files()
    elif choice == "4":
        run_command()
    elif choice == "5":
        shutdown_system()

def browse_files():
    """File browser - spaghetti navigation logic!"""
    global current_path
    print(f"\n=== FILE BROWSER ===")
    print(f"Current path: {current_path}")
    
    # Terrible path handling!
    path_parts = current_path.split("\\")
    current_dir = file_system
    for part in path_parts:
        if part and part in current_dir:
            current_dir = current_dir[part]
    
    if isinstance(current_dir, dict):
        print("Contents:")
        items = list(current_dir.keys())
        for i, item in enumerate(items):
            if isinstance(current_dir[item], dict):
                print(f"{i+1}. 📁 {item}")
            else:
                print(f"{i+1}. 📄 {item}")
        
        print(f"{len(items)+1}. .. (go back)")
        print(f"{len(items)+2}. Exit browser")
        
        try:
            choice = int(input("Select item: ")) - 1
            if 0 <= choice < len(items):
                selected = items[choice]
                if isinstance(current_dir[selected], dict):
                    current_path += "\\" + selected if not current_path.endswith("\\") else selected
                    browse_files()  # Recursive call - potential stack overflow!
                else:
                    print(f"\nFile content:\n{current_dir[selected]}")
                    input("Press Enter to continue...")
            elif choice == len(items):
                # Go back logic - messy!
                if "\\" in current_path[:-1]:
                    current_path = "\\".join(current_path.split("\\")[:-1])
                    if not current_path:
                        current_path = "C:\\"
                browse_files()
            elif choice == len(items) + 1:
                return
        except ValueError:
            print("Invalid selection!")

def system_info():
    """Display system information - hardcoded values everywhere!"""
    print("\n=== SYSTEM INFORMATION ===")
    print(f"Operating System: System 32")
    print(f"Version: 1.0.0")
    print(f"Current User: {current_user}")
    print(f"System Time: {system_time}")
    print(f"System Health: {system_health}%")
    print(f"Running Applications: {len(running_apps)}")
    print(f"Total Files: {count_files(file_system)}")  # Inefficient counting!
    print(f"Memory Usage: {random.randint(30, 90)}%")  # Fake memory usage!
    input("Press Enter to continue...")

def count_files(directory):
    """Recursively count files - inefficient implementation!"""
    count = 0
    if isinstance(directory, dict):
        for item in directory.values():
            if isinstance(item, dict):
                count += count_files(item)
            else:
                count += 1
    return count

def change_time():
    """Change system time - no validation!"""
    global system_time
    print(f"\nCurrent time: {system_time}")
    new_time = input("Enter new time (HH:MM): ")
    try:
        # Terrible time parsing!
        hour, minute = map(int, new_time.split(":"))
        system_time = system_time.replace(hour=hour, minute=minute)
        print("Time updated!")
    except:
        print("Invalid time format!")

def install_software():
    """Software installation simulator - random everything!"""
    global system_health, virus_detected
    print("\n=== SOFTWARE INSTALLATION ===")
    fake_software = ["SuperCodec", "ScreenSaver3D", "GameBooster", "VirusProtector", "SpeedUpTool"]
    
    print("Available software:")
    for i, software in enumerate(fake_software):
        print(f"{i+1}. {software}")
    
    try:
        choice = int(input("Select software to install: ")) - 1
        if 0 <= choice < len(fake_software):
            software = fake_software[choice]
            print(f"Installing {software}...")
            
            # Fake installation progress
            for i in range(0, 101, 20):
                print(f"Progress: {i}%")
                time.sleep(0.3)
            
            print(f"{software} installed successfully!")
            
            # Random effects - terrible design!
            if random.random() < 0.3:  # 30% chance of virus
                virus_detected = True
                system_health -= random.randint(10, 30)
                print("⚠️ Warning: This software may contain malware!")
            else:
                system_health = min(100, system_health + random.randint(1, 5))
        else:
            print("Invalid selection!")
    except ValueError:
        print("Please enter a valid number!")

def disk_cleanup():
    """Disk cleanup utility - fake functionality!"""
    global system_health
    print("\n=== DISK CLEANUP ===")
    print("Scanning for junk files...")
    time.sleep(2)
    
    junk_files = random.randint(50, 500)
    print(f"Found {junk_files} junk files ({junk_files * 0.1:.1f} MB)")
    
    if input("Clean up files? (y/n): ").lower() == 'y':
        print("Cleaning up...")
        for i in range(0, 101, 10):
            print(f"Progress: {i}%")
            time.sleep(0.2)
        print("Cleanup complete!")
        system_health = min(100, system_health + 5)
    else:
        print("Cleanup cancelled.")

def virus_scan():
    """Virus scanner - random detection!"""
    global virus_detected, system_health
    print("\n=== VIRUS SCANNER ===")
    print("Scanning system for viruses...")
    
    # Fake scanning progress
    files_scanned = 0
    total_files = count_files(file_system) * 10  # Fake multiplier
    
    while files_scanned < total_files:
        files_scanned += random.randint(1, 5)
        progress = min(100, (files_scanned / total_files) * 100)
        print(f"Scanning... {progress:.1f}% ({files_scanned}/{total_files} files)")
        time.sleep(0.1)
    
    if virus_detected:
        print("🦠 VIRUSES DETECTED!")
        if input("Remove viruses? (y/n): ").lower() == 'y':
            print("Removing viruses...")
            time.sleep(1)
            virus_detected = False
            system_health = min(100, system_health + 20)
            print("✅ Viruses removed successfully!")
        else:
            print("Viruses left on system.")
    else:
        print("✅ No viruses detected. System is clean!")

def system_settings():
    """System settings - global variable madness!"""
    global current_user, desktop_items
    print("\n=== SYSTEM SETTINGS ===")
    print("1. Change Username")
    print("2. Desktop Items")
    print("3. System Colors (not implemented)")
    print("4. Audio Settings (not implemented)")
    print("5. Back")
    
    choice = input("Select option: ")
    if choice == "1":
        new_user = input("Enter new username: ")
        if new_user.strip():
            current_user = new_user.strip()
            print(f"Username changed to {current_user}")
    elif choice == "2":
        print("Current desktop items:")
        for i, item in enumerate(desktop_items):
            print(f"{i+1}. {item}")
        print("Desktop customization not fully implemented!")
    else:
        print("Option not available or invalid selection!")

def search_files():
    """File search - terrible search algorithm!"""
    query = input("Enter search term: ").lower()
    print(f"Searching for '{query}'...")
    
    results = []
    # Nested function inside function - bad structure!
    def search_recursive(directory, path="C:\\"):
        if isinstance(directory, dict):
            for name, content in directory.items():
                if query in name.lower():
                    results.append(f"{path}\\{name}")
                if isinstance(content, dict):
                    search_recursive(content, f"{path}\\{name}")
                elif isinstance(content, str) and query in content.lower():
                    results.append(f"{path}\\{name} (content match)")
    
    search_recursive(file_system["C:\\"])
    
    if results:
        print("Search results:")
        for result in results:
            print(f"  {result}")
    else:
        print("No results found.")

def run_command():
    """Command runner - dangerous eval usage!"""
    print("\n=== RUN COMMAND ===")
    command = input("Enter command: ").strip().lower()
    
    # Hardcoded command handling - terrible design!
    if command == "calc":
        run_calculator()
    elif command == "notepad":
        run_notepad()
    elif command == "paint":
        run_paint()
    elif command == "time":
        print(f"Current time: {system_time}")
    elif command == "help":
        print("Available commands: calc, notepad, paint, time, help, exit")
    elif command == "exit":
        return
    else:
        print(f"'{command}' is not recognized as a command.")

def shutdown_system():
    """System shutdown - abrupt exit!"""
    print("\n=== SHUTTING DOWN ===")
    print("Saving system state...")
    time.sleep(1)
    print("Closing applications...")
    running_apps.clear()
    time.sleep(1)
    print("System 32 is shutting down...")
    time.sleep(1)
    print("Goodbye!")
    exit(0)  # Abrupt exit - bad practice!

def main_loop():
    """Main program loop - everything mixed together!"""
    global system_time, system_health
    
    print("🖥️  Welcome to System 32!")
    print("A retro desktop environment simulator")
    print("=" * 50)
    
    # Main loop with no proper state management!
    while True:
        # Update system time randomly - terrible time handling!
        if random.random() < 0.1:
            system_time = datetime.now()
        
        # Random system health degradation - why?!
        if random.random() < 0.05:
            system_health = max(0, system_health - 1)
            if system_health < 20:
                print("⚠️ System health is critically low!")
        
        draw_desktop()
        show_menu()
        
        try:
            choice = input("\nSelect action (0-9): ").strip()
            
            if choice == "1":
                open_application()
            elif choice == "2":
                browse_files()
            elif choice == "3":
                system_info()
            elif choice == "4":
                change_time()
            elif choice == "5":
                install_software()
            elif choice == "6":
                disk_cleanup()
            elif choice == "7":
                virus_scan()
            elif choice == "8":
                system_settings()
            elif choice == "9":
                shutdown_system()
            elif choice == "0":
                print("\n=== HELP ===")
                print("This is System 32, a retro desktop simulator!")
                print("Navigate through the menu to explore different features.")
                print("Each application and utility simulates early 2000s software.")
                print("Try installing software, scanning for viruses, or playing solitaire!")
                input("Press Enter to continue...")
            else:
                print("Invalid choice! Please select 0-9.")
                time.sleep(1)
                
        except KeyboardInterrupt:
            print("\n\nForce shutdown detected!")
            shutdown_system()
        except Exception as e:
            # Generic exception handling - bad practice!
            print(f"System error occurred: {e}")
            print("System may be unstable!")
            time.sleep(2)

# Program entry point - no proper main guard!
if __name__ == "__main__":
    main_loop()