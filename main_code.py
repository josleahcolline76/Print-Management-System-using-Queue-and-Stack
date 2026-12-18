"""
BluePrint: Print Job Management
Group 13

Developers
Integrator and Tester   Leader: Miranda
Processing and Display  Front End: De Castro, C
Core Queue              Back End: San Pedro
Edit and Cancel         Secretary: Bernardo

Status of 10 proposed features
1. Initialize = done
2. Add Print Job (enqueue, random Print ID) = done
3. Edit Print Job = done
4. Cancel Print Job (confirmation) = done
5. Process Next Document (dequeue) = done
6. Display Pending Documents = done
7. Peek = done
8. Count Jobs = done
9. Reprint Last Document (stack) = done
10. Input Validation = done

Extra
View Print History (menu option 9) = done
Type 0 to go back to the main menu (Add, Edit, Cancel) = done
Edit and Cancel ask for the Print ID again if it is not found = done

Note
Jobs are kept in memory while the program runs (no file or database).

"""



from collections import deque
import random
import time

MENU_DELAY = 1.0 # pampa dramatic effect

BACK = "0"       # typing this at a prompt returns to the main menu


# Raised when the user types 0 to leave the current action
class BackToMenu(Exception):
    pass


#  Core Queue
class PrintJob:
    def __init__(self, print_id, owner, name, pages, copies):
        self.print_id = print_id
        self.owner = owner
        self.name = name
        self.pages = pages
        self.copies = copies

    def __str__(self):
        return (f"ID: {self.print_id} | Owner: {self.owner} | "
                f"Document: {self.name} | Pages: {self.pages} | Copies: {self.copies}")


print_queue = deque()   # pending jobs (queue, fifo)
print_history = []      # finished jobs (stack, lifo)


# Initialize - done
def initialize_system():
    print_queue.clear()
    print_history.clear()
    print("System initialized. The print queue is empty.")


#  input helpers (validation) - Input Validation: done
#  Both helpers raise BackToMenu when the user types 0
def get_text(prompt, default=None):
    while True:
        value = input(prompt).strip()
        if value == BACK:
            raise BackToMenu
        if value:
            return value
        if default is not None:
            return default
        print("This field cannot be empty.")


def get_positive_int(prompt, default=None):
    while True:
        value = input(prompt).strip()
        if value == BACK:
            raise BackToMenu
        if value == "" and default is not None:
            return default
        try:
            number = int(value)
            if number > 0:
                return number
        except ValueError:
            pass
        print("Please enter a whole number greater than 0.")


# Search helper used by Edit, Cancel, and the ID generator - done
def find_job(print_id):
    print_id = print_id.strip().upper()
    for job in print_queue:
        if job.print_id == print_id:
            return job
    return None


# Asks for a Print ID again and again until a job is found (0 = go back) - done
def ask_for_job(prompt):
    while True:
        print_id = get_text(prompt)
        job = find_job(print_id)
        if job is not None:
            return job
        print("Job not found! Check the ID and try again (or type 0 to go back).")


# Random Print ID generator (P + 5 digits, never repeats an ID in the queue or history) - done
def generate_print_id():
    while True:
        print_id = f"P{random.randint(10000, 99999)}"
        in_history = any(job.print_id == print_id for job in print_history)
        if find_job(print_id) is None and not in_history:
            return print_id


# Shortens long text with "..." so the table columns stay straight - done
def shorten(text, width):
    if len(text) <= width:
        return text
    return text[:width - 3] + "..."


# Add print job (enqueue) - done
def add_job():
    print_id = generate_print_id()
    print("Generated Print ID:", print_id)
    print("(Type 0 anytime to go back to the main menu)")

    owner = get_text("Enter Owner: ")
    name = get_text("Enter Document Name: ")
    pages = get_positive_int("Enter Number of Pages: ")
    copies = get_positive_int("Enter Number of Copies: ")

    job = PrintJob(print_id, owner, name, pages, copies)
    print_queue.append(job)

    print(f"Print job added successfully! Print ID: {print_id}")


# Edit and Cancel

# Edit print job - done
def edit_job():
    if not print_queue:
        print("The queue is empty. Nothing to edit.")
        return

    display_jobs()
    job = ask_for_job("Enter Print ID to edit (0 to go back): ")

    print("Job Found!")
    print(job)
    print("(Press Enter to keep the current value, or type 0 to go back)")

    new_owner = get_text(f"New Owner [{job.owner}]: ", job.owner)
    new_name = get_text(f"New Document Name [{job.name}]: ", job.name)
    new_pages = get_positive_int(f"New Pages [{job.pages}]: ", job.pages)
    new_copies = get_positive_int(f"New Copies [{job.copies}]: ", job.copies)

    job.owner = new_owner
    job.name = new_name
    job.pages = new_pages
    job.copies = new_copies

    print("Job updated successfully!")


# Cancel print job (with y/n confirmation) - done
def cancel_job():
    if not print_queue:
        print("The queue is empty. Nothing to cancel.")
        return

    display_jobs()
    job = ask_for_job("Enter Print ID to cancel (0 to go back): ")

    print(job)
    while True:
        confirm = input("Are you sure you want to cancel this job? (y/n): ").strip().lower()
        if confirm in ("y", "n"):
            break
        print("Please type y or n.")

    if confirm == "y":
        print_queue.remove(job)
        print("Job cancelled successfully!")
    else:
        print("Cancellation aborted.")


# Display pending documents - done
def display_jobs():
    if not print_queue:
        print("The queue is empty. Nothing to display.")
        return

    line = "-" * 70

    print("\n--- Pending Print Jobs ---")
    print(line)
    print(f"{'NO.':<5}{'ID':<8}{'Owner':<14}{'Name':<16}{'Pages':>6}{'Copies':>8}{'Total':>8}")
    print(line)

    total_pages = 0
    for position, job in enumerate(print_queue, start=1):
        marker = "  <-- NEXT" if position == 1 else ""
        total = job.pages * job.copies
        total_pages += total
        print(f"{position:<5}{job.print_id:<8}{shorten(job.owner, 12):<14}{shorten(job.name, 14):<16}"
              f"{job.pages:>6}{job.copies:>8}{total:>8}{marker}")

    print(line)
    print("Total jobs:", len(print_queue))
    print("Total pages to print:", total_pages)


# Process next document (dequeue) - done
def process_next_job():
    if not print_queue:
        print("The queue is empty. Nothing to process.")
        return

    printed_doc = print_queue.popleft()     # dequeue: front of the line
    print_history.append(printed_doc)       # push to the history stack

    page_word = "page" if printed_doc.pages == 1 else "pages"
    copy_word = "copy" if printed_doc.copies == 1 else "copies"
    print(f"Successfully printed: {printed_doc.print_id} | {printed_doc.name} "
          f"({printed_doc.pages} {page_word} x {printed_doc.copies} {copy_word})")


# Peek next document - done
def peek_job():
    if not print_queue:
        print("The queue is empty. Nothing to peek.")
        return

    next_job = print_queue[0]
    print("Next job to be printed:")
    print(next_job)


# Count jobs - done
def count_job():
    if not print_queue:
        print("The queue is empty. Nothing to count.")
        return

    print("All jobs count:", len(print_queue))
    for position, job in enumerate(print_queue, start=1):
        print(f"{position}. {job.name}")


# Reprint last document (pop from print_history, then enqueue) - done
def reprint_job():
    if not print_history:
        print("The history is empty. Nothing to reprint.")
        return

    last_document = print_history.pop()     # pop: most recent finished job (lifo)
    print_queue.append(last_document)       # enqueue: back of the line (fifo)
    print(f"Sent back to the queue: {last_document.print_id} | {last_document.name}")


# View print history (most recent first) - done
def view_history():
    if not print_history:
        print("The history is empty. Nothing to show.")
        return

    print("\n--- Print History (most recent first) ---")
    for position, job in enumerate(reversed(print_history), start=1):
        print(f"{position}. {job}")


#  Main Menu

def main():
    initialize_system()

    while True:
        print("\n[BluePrint: Print Job Management System]")
        print("1. Add Print Job")                  # Add print job - done
        print("2. Edit Print Job")                 # Edit print job - done
        print("3. Cancel Print Job")               # Cancel print job - done
        print("4. Display Pending Documents")      # Display pending documents - done
        print("5. Process Next Document")          # Process next document - done
        print("6. Peek Next Document")             # Peek - done
        print("7. Count Jobs")                     # Count jobs - done
        print("8. Reprint Last Document")          # Reprint last document - done
        print("9. View Print History")             # View print history - done
        print("0. Exit")
        choice = input("Choose: ").strip()

        try:
            if choice == "1":
                add_job()
            elif choice == "2":
                edit_job()
            elif choice == "3":
                cancel_job()
            elif choice == "4":
                display_jobs()
            elif choice == "5":
                process_next_job()
            elif choice == "6":
                peek_job()
            elif choice == "7":
                count_job()
            elif choice == "8":
                reprint_job()
            elif choice == "9":
                view_history()
            elif choice == "0":
                print("Goodbye!")
                break
            else:
                print("Invalid choice. Please enter a number from the menu.")
        except BackToMenu:
            print("Okay, back to the main menu.")

        time.sleep(MENU_DELAY)


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye!")
