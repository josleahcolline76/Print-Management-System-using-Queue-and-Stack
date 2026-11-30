=========Variables Used and its Purpose=======

1. print_id – It is use to store the unique identification number of a print job.
2. name –It is used to store the name of the document or person associated with the print job.
3. pages – It is used to store the total number of pages to be printed.
4. copies – It is used to store the number of copies requested for printing.
5. print_queue – It is used to store and organize all print jobs in the queue.
6. job – It is used to represent and store a specific print job when adding, searching, editing, or canceling.
7. self – It is used to access the attributes (print ID, name, pages, and copies) of the current PrintJob object.




========Function Calls and its Purpose=======

1. add_job() – Used to add a new print job to the queue by asking for its Print ID, name, number of pages, and number of copies.
2. find_job(print_id) – Used to search for a specific print job using its Print ID and locate the matching job in the queue.
3. edit_job() – Used to modify the information of an existing print job, such as its name, number of pages, and number of copies.
4. cancel_job() – Used to remove or cancel a specific print job from the queue using its Print ID.

