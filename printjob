#===========Core Queue=============
from collections import deque


class PrintJob:
    def __init__(self, print_id, name, pages, copies):
        self.print_id = print_id 
        self.name = name
        self.pages = pages
        self.copies = copies

print_queue = deque()


def add_job():
    print_id = input("Enter Print ID: ")
    name = input("Enter Name: ")
    pages = int(input("Enter Number of Pages: "))
    copies = int(input("Enter Number of Copies: "))

    job = PrintJob(print_id, name, pages, copies)

    print_queue.append(job)

    print("Print job added successfully!")

def find_job(print_id):
    for job in print_queue:
        if job.print_id == print_id:
            return job

#==========End and Cancel Code============
def edit_job():
    print_id = input("Enter Print ID to edit: ")

    job = find_job(print_id)

    if job is not None:
        print("Job Found!")

        job.name = input("Enter New Name: ")
        job.pages = int(input("Enter New Pages: "))
        job.copies = int(input("Enter New Copies: "))

        print("Job updated successfully!")

    else:
        print("Job not found!")



def cancel_job():
    print_id = input("Enter Print ID to cancel: ")

    job = find_job(print_id)

    if job is not None:
        print_queue.remove(job)
        print("Job cancelled successfully!")

    else:
        print("Job not found!")
        
add_job()

find_job(print)

edit_job()

cancel_job()
