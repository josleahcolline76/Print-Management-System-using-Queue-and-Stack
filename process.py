def count_queue():                                                      #this count the jobs that got stored
    print("All jobs count:", len(print_queue))


def printed():                                                          # this print all items until nothing is left
    while print_queue:
        printed_docs = print_queue.popleft()
        print("Successfully printed", printed_docs.name)

        if print_queue:                                                 #this line is the peek
            next_job = print_queue[0]
            print("Next job to be printed is:", next_job.name)
        else:
            print("No more job in queue")
    print("All successfully printed")
