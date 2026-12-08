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
2. Add Print Job (enqueue) = done
3. Edit Print Job = done
4. Cancel Print Job (confirmation) = done
5. Process Next Document (dequeue) = not done (placeholder in menu)
6. Display Pending Documents = done basic version
7. Peek = not done (placeholder in menu)
8. Count Jobs = not done (placeholder in menu)
9. Reprint Last Document (stack) = not done (no menu option yet)
10. Input Validation = done

"""



from collections import deque
import time

MENU_DELAY = 1.0 # pampa dramatic effect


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
print_history = []      # finished jobs (stack, lifo) - not used yet, needed for feature 9


# Initialize - done
def initialize_system():
    print_queue.clear()
    print_history.clear()
    print("System initialized. The print queue is empty.")


#  input helpers (validation) - Input Validation: done
def get_text(prompt, default=None):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        if default is not None:
            return default
        print("This field cannot be empty.")


def get_positive_int(prompt, default=None):
    while True:
        value = input(prompt).strip()
        if value == "" and default is not None:
            return default
        try:
            number = int(value)
            if number > 0:
                return number
        except ValueError:
            pass
        print("Please enter a whole number greater than 0.")


# Search helper used by Add, Edit, and Cancel - done
def find_job(print_id):
    print_id = print_id.strip().upper()
    for job in print_queue:
        if job.print_id == print_id:
            return job
    return None


# Add print job (enqueue) - done
def add_job():
    print_id = get_text("Enter Print ID: ").upper()

    if find_job(print_id) is not None:
        print("Print ID already exists! Use a different ID.")
        return

    owner = get_text("Enter Owner: ")
    name = get_text("Enter Document Name: ")
    pages = get_positive_int("Enter Number of Pages: ")
    copies = get_positive_int("Enter Number of Copies: ")

    job = PrintJob(print_id, owner, name, pages, copies)
    print_queue.append(job)

    print("Print job added successfully!")


# Edit and Cancel

# Edit print job - done
def edit_job():
    if not print_queue:
        print("The queue is empty. Nothing to edit.")
        return

    print_id = get_text("Enter Print ID to edit: ")
    job = find_job(print_id)

    if job is None:
        print("Job not found!")
        return

    print("Job Found!")
    print(job)
    print("(Press Enter to keep the current value)")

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

    print_id = get_text("Enter Print ID to cancel: ")
    job = find_job(print_id)

    if job is None:
        print("Job not found!")
        return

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


# Display pending documents - done basic version
def display_jobs():
    if not print_queue:
        print("The queue is empty.")
        return
    
    line = "-" * 52 

    print(line)
    print(f"{"NO.":<5}{"ID":<8}{'Name':<15}{'Pages':>7}{'Copies':>8}{'Total':>9}")
    print(line)

    print("\n--- Pending Print Jobs ---")
    for position, job in enumerate(print_queue, start=1):
        marker = "<-- NEXT" if position == 1 else ""
        total = job.pages * job.copies
        print(f"{position:<5}{job.print_id:<8}{job.name:<15}{job.pages:>7}{job.copies:>8}{total:>9}")
        
    print(line)
    print("Total jobs:", len(print_queue))

# Count jobs - not done
def count_job():
    print("All jobs count:", len(print_queue))
    for position, job in enumerate(print_queue, start=1):
        print(f"{position}, {job.name}")

# Process next document (dequeue) - not done
def process_next_job():                                                         
    if not print_queue:
        print("Queue is empty.")
        return

    while print_queue:    
        printed_docs = print_queue.popleft()
        print_history.append(printed_docs)
        print("Successfully printed", printed_docs.name)
    print("All successfully printed")

# Peek next document - not done
def peek_job():
    if not print_queue:
        print("Queue is empty.")
        return

    next_job = print_queue[0]
    print("Next Job to be printed is", next_job.name)


# Reprint last document (pop from print_history, then enqueue) - not done
def history_job():
    if not print_queue:
            print("Queue is empty.")
            return
    
    last_document = print_history.pop()
    print("The last document:", last_document.name)
    print_history.append(last_document)

#  Main Menu

# Placeholder for the features that are not done yet (Process Next, Peek, Count)
def not_yet_implemented(feature):
    print(f"{feature} is not implemented yet.")


def main():
    initialize_system()

    while True:
        print("\n[BluePrint: Print Job Management System]")
        print("1. Add Print Job")                  # Add print job - done
        print("2. Edit Print Job")                 # Edit print job - done
        print("3. Cancel Print Job")               # Cancel print job - done
        print("4. Display Pending Documents")      # Display pending documents - done basic version
        print("5. Process Next Document")          # Process next document - not done Front end
        print("6. Peek Next Document")             # Peek - not done Front end
        print("7. Count Jobs")                     # Count jobs - not done Front end
        # Reprint last document - not done no menu option yet
        print("0. Exit")
        choice = input("Choose: ").strip()

        if choice == "1":
            add_job()
        elif choice == "2":
            edit_job()
        elif choice == "3":
            cancel_job()
        elif choice == "4":
            display_jobs()
        elif choice == "5":
            not_yet_implemented("Process Next Document")
        elif choice == "6":
            not_yet_implemented("Peek")
        elif choice == "7":
            not_yet_implemented("Count Jobs")
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from the menu.")

        time.sleep(MENU_DELAY)  


if __name__ == "__main__":
    main()
