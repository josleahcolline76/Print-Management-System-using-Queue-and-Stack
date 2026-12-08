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
8. Count Jobs = not done (placeholder in menu)
9. Reprint Last Document (stack) = not done (placeholder in menu)
10. Input Validation = done

"""



from collections import deque
import random
import time

MENU_DELAY = 1.0 # pampa dramatic effect


#  Core Queue
class PrintJob:
    """One print job: Print ID, owner, document name, pages, and copies."""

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
    """Initialize: create an empty print queue and an empty history stack."""
    print_queue.clear()
    print_history.clear()
    print("System initialized. The print queue is empty.")


#  input helpers (validation) - Input Validation: done
def get_text(prompt, default=None):
    """Ask for non-empty text. If a default is given, pressing Enter keeps it."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        if default is not None:
            return default
        print("This field cannot be empty.")


def get_positive_int(prompt, default=None):
    """Ask for a whole number greater than 0. If a default is given, pressing Enter keeps it."""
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


# Search helper used by Edit, Cancel, and the ID generator - done
def find_job(print_id):
    """Search the queue for a Print ID (ignores spaces and letter case). Returns the job or None."""
    print_id = print_id.strip().upper()
    for job in print_queue:
        if job.print_id == print_id:
            return job
    return None


# Random Print ID generator (P + 5 digits, never repeats an ID in the queue or history) - done
def generate_print_id():
    """Return a random Print ID that is not used by any job in the queue or the history."""
    while True:
        print_id = f"P{random.randint(10000, 99999)}"
        in_history = any(job.print_id == print_id for job in print_history)
        if find_job(print_id) is None and not in_history:
            return print_id


# Add print job (enqueue) - done
def add_job():
    """Add: generate a Print ID, ask for the details, and enqueue the job at the back."""
    print_id = generate_print_id()
    print("Generated Print ID:", print_id)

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
    """Edit: show the queue, then update a job. Press Enter to keep a current value."""
    if not print_queue:
        print("The queue is empty. Nothing to edit.")
        return

    display_jobs()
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
    """Cancel (Delete): show the queue, then remove a job after a y/n confirmation."""
    if not print_queue:
        print("The queue is empty. Nothing to cancel.")
        return

    display_jobs()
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


# Display pending documents - done
def display_jobs():
    """Display all pending jobs as a table, with the next job marked and the totals."""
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
        print(f"{position:<5}{job.print_id:<8}{job.owner[:12]:<14}{job.name[:14]:<16}"
              f"{job.pages:>6}{job.copies:>8}{total:>8}{marker}")

    print(line)
    print("Total jobs:", len(print_queue))
    print("Total pages to print:", total_pages)


# Process next document (dequeue) - done
def process_next_job():
    """Process Next: dequeue the front job and push it to the history stack."""
    if not print_queue:
        print("The queue is empty. Nothing to process.")
        return

    printed_doc = print_queue.popleft()     # dequeue: front of the line
    print_history.append(printed_doc)       # push to the history stack
    print(f"Successfully printed: {printed_doc.name} "
          f"({printed_doc.pages} pages x {printed_doc.copies} copies)")


# Peek next document - done
def peek_job():
    """Peek: show the next job to be printed without removing it."""
    if not print_queue:
        print("The queue is empty. Nothing to peek.")
        return

    next_job = print_queue[0]
    print("Next job to be printed:")
    print(next_job)


# Count jobs - not done
# Reprint last document (pop from print_history, then enqueue) - not done


#  Main Menu

# Placeholder for the features that are not done yet (Count, Reprint)
def not_yet_implemented(feature):
    """Placeholder message for features that are not built yet."""
    print(f"{feature} is not implemented yet.")


def main():
    """Run the menu loop and call the function that matches each choice."""
    initialize_system()

    while True:
        print("\n[BluePrint: Print Job Management System]")
        print("1. Add Print Job")                  # Add print job - done
        print("2. Edit Print Job")                 # Edit print job - done
        print("3. Cancel Print Job")               # Cancel print job - done
        print("4. Display Pending Documents")      # Display pending documents - done
        print("5. Process Next Document")          # Process next document - done
        print("6. Peek Next Document")             # Peek - done
        print("7. Count Jobs")                     # Count jobs - not done
        print("8. Reprint Last Document")          # Reprint last document - not done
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
            process_next_job()
        elif choice == "6":
            peek_job()
        elif choice == "7":
            not_yet_implemented("Count Jobs")
        elif choice == "8":
            not_yet_implemented("Reprint Last Document")
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from the menu.")

        time.sleep(MENU_DELAY)


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye!")
