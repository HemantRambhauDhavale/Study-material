# -*- coding: utf-8 -*-
# DATA STRUCTURES USING PYTHON | 26MCACL102 | OFFLINE EXAM MASTER
# 11 Assignments | 33 Practicals | Python 3 | No external packages
#
# HOW TO USE (VS Code, no extension required):
# 1. Open this .py file. Search a topic with Ctrl+F, or use Ctrl+G and the line below.
# 2. Open Terminal > New Terminal. In the folder containing this file run:
#       python DS_Offline_Master.py 7
#    (Windows alternative: py -3 DS_Offline_Master.py 7)
#    Replace 7 with any practical number 1-33; omit it for the selection menu.
# 3. Type values as requested. Sample output is a comment below each program.
# 4. To submit a standalone program, use the matching .py from the optional ZIP.
#    Only Python 3 must be installed; no Jupyter, extension or internet required.
#    File tasks auto-create sample TXT data if absent in the working directory.
#    Infix conversion uses single-character operands as in the reference notebook.
#    Line numbers refer to this original file; editing above a section shifts them.
#
# TABLE OF CONTENTS - ALL 33 FULL SYLLABUS QUESTIONS
# Each entry gives the question heading line, code line, and sample output line.
# ---------------------------------------------------------------------------
# P01 | A01 Q01 | Bubble Sort - Integers | Question: 0150 | Code: 0155 | Output: 0171
#   Write a Python program to sort an array of n integers (accept the value of n from user) in
#   ascending order using Bubble Sort.
#
# P02 | A01 Q02 | Bubble Sort - Employee Names | Question: 0178 | Code: 0183 | Output: 0200
#   Read the data from the file “employee.txt” and sort names in alphabetical order using Bubble
#   Sort.
#
# P03 | A01 Q03 | Insertion Sort - Integers | Question: 0208 | Code: 0213 | Output: 0228
#   Write a Python program to sort an array of n integers (accept the value of n from user) using
#   Insertion Sort.
#
# P04 | A01 Q04 | Insertion Sort - Student Names | Question: 0235 | Code: 0240 | Output: 0260
#   Read the data from the file “student.txt” and sort names in alphabetical order using Insertion
#   Sort.
#
# P05 | A01 Q05 | Merge Sort - Integers | Question: 0268 | Code: 0273 | Output: 0298
#   Write a Python program to sort an array of n integers (accept the value of n from user) using
#   Merge Sort.
#
# P06 | A01 Q06 | Quick Sort - Integers | Question: 0305 | Code: 0310 | Output: 0326
#   Write a Python program to sort an array of n integers (accept the value of n from user) in
#   ascending order using Quick Sort.
#
# P07 | A01 Q07 | Heap Sort - Integers | Question: 0333 | Code: 0338 | Output: 0366
#   Write a Python program to sort an array of n integers (accept the value of n from user) in
#   ascending order using Heap Sort.
#
# P08 | A02 Q01 | Linear Search | Question: 0373 | Code: 0379 | Output: 0393
#   Write a Python program to create an array of n integers. Accept a value x from the user and
#   use Linear Search to check whether the number is present; if present, output its position.
#
# P09 | A02 Q02 | Bubble Sort followed by Binary Search | Question: 0401 | Code: 0407 | Output: 0432
#   Create an array of n integers and sort it using Bubble Sort. Accept a value x from the user
#   and use Binary Search to check whether the number is present; if present, output its position.
#
# P10 | A02 Q03 | City Name and STD Code - File Search | Question: 0441 | Code: 0447 | Output: 0482
#   Read the file 'cities.txt' containing names of 100 cities and their STD codes. Accept a city
#   name and use Linear Search to find it and output its STD code; otherwise output “city not in
#   the list”.
#
# P11 | A03 Q01 | Dynamic Singly Linked List - Basic Operations | Question: 0488 | Code: 0493 | Output: 0565
#   Dynamic implementation of a Singly Linked List to perform Create, Insert, Delete and Display
#   operations.
#
# P12 | A03 Q02 | Singly Linked List - Search and Reverse | Question: 0590 | Code: 0594 | Output: 0663
#   Write a menu-driven program to call the Search and Reverse operations.
#
# P13 | A03 Q03 | Static Sorted Singly Linked List | Question: 0685 | Code: 0690 | Output: 0752
#   Create a static list in sorted order. Implement Create, Insert and Display operations for a
#   Singly Linked List. Write a menu-driven driver program to call the operations.
#
# P14 | A04 Q01 | Dynamic Doubly Linked List | Question: 0770 | Code: 0775 | Output: 0866
#   Create a dynamic Doubly Linked List to perform Create, Insert, Delete, Display and Search
#   operations.
#
# P15 | A04 Q02 | Doubly Linked List - Insert and Display | Question: 0895 | Code: 0900 | Output: 0957
#   Implement Insert and Display operations for a Doubly Linked List. Write a menu-driven Python
#   driver program to call the operations.
#
# P16 | A05 Q01 | Circular Doubly Linked List | Question: 0978 | Code: 0983 | Output: 1086
#   Create a dynamic Doubly Circular Linked List to perform Create, Insert, Delete, Display and
#   Search operations.
#
# P17 | A05 Q02 | Circular Singly Linked List | Question: 1115 | Code: 1120 | Output: 1213
#   Create a dynamic Singly Circular Linked List to perform Create, Insert, Delete and Display
#   operations.
#
# P18 | A06 Q01 | Merge Two Sorted Linked Lists | Question: 1241 | Code: 1245 | Output: 1284
#   Merge two sorted lists.
#
# P19 | A06 Q02 | Addition of Two Polynomials | Question: 1291 | Code: 1295 | Output: 1341
#   Perform addition of two polynomials in a single variable.
#
# P20 | A06 Q03 | Multiplication of Two Polynomials | Question: 1348 | Code: 1352 | Output: 1399
#   Perform multiplication of two polynomials in a single variable.
#
# P21 | A07 Q01 | Binary Search Tree - Menu-Driven Operations | Question: 1406 | Code: 1411 | Output: 1484
#   Write a menu-driven Python program to implement a Binary Search Tree with Create, Insert,
#   Delete, Display and Search operations.
#
# P22 | A07 Q02 | Count Leaf Nodes in a BST | Question: 1512 | Code: 1516 | Output: 1543
#   Write a Python program to count the number of leaf nodes in the tree.
#
# P23 | A08 Q01 | Static and Dynamic Stacks | Question: 1549 | Code: 1554 | Output: 1637
#   Implement static and dynamic stacks to perform Init, Push, Pop, Peek, IsEmpty and IsFull
#   operations.
#
# P24 | A09 Q01 | Reverse a String and Check Palindrome | Question: 1719 | Code: 1724 | Output: 1736
#   Implement an algorithm that reverses a string of characters using a stack and checks whether a
#   string is a palindrome.
#
# P25 | A09 Q02 | Infix to Postfix Conversion | Question: 1743 | Code: 1747 | Output: 1801
#   Convert an infix expression to postfix notation.
#
# P26 | A09 Q03 | Evaluation of Postfix Expression | Question: 1807 | Code: 1811 | Output: 1848
#   Evaluate a postfix expression.
#
# P27 | A10 Q01 | Static and Dynamic Linear Queues | Question: 1854 | Code: 1859 | Output: 1944
#   Implement static and dynamic linear queues to perform Init, Enqueue, Dequeue, Peek, IsEmpty
#   and IsFull operations.
#
# P28 | A10 Q02 | Circular Queue | Question: 2026 | Code: 2030 | Output: 2082
#   Implement a circular queue.
#
# P29 | A10 Q03 | Priority Queue | Question: 2107 | Code: 2111 | Output: 2138
#   Implement a priority queue.
#
# P30 | A11 Q01 | Matrix to List, BFS and DFS | Question: 2158 | Code: 2164 | Output: 2215
#   Write a Python program that accepts a graph as an adjacency matrix and converts it to an
#   adjacency-list representation. Write a function to display the graph in adjacency-list form
#   and perform BFS and DFS traversal.
#
# P31 | A11 Q02 | Directed Graph: Matrix, Degrees, BFS and DFS | Question: 2231 | Code: 2237 | Output: 2293
#   Write a Python program that accepts the vertices and edges for a graph and stores it as an
#   adjacency matrix. Implement functions to print indegree, outdegree, display the adjacency
#   matrix, and perform BFS and DFS traversal.
#
# P32 | A11 Q03 | Adjacency Matrix to Adjacency List | Question: 2315 | Code: 2321 | Output: 2342
#   Write a Python program that accepts a graph as an adjacency matrix and converts it to
#   adjacency-list representation. Write a function to display the graph in adjacency-list form.
#
# P33 | A11 Q04 | Check Whether a Graph is Undirected | Question: 2355 | Code: 2360 | Output: 2375
#   Write a Python program that accepts a graph as an adjacency matrix and checks whether the
#   graph is undirected. The matrix for an undirected graph is symmetric.
#
# END OF TABLE OF CONTENTS
#
# ========================================================================================
# PRACTICAL 01 | A01 Q01 | Bubble Sort - Integers
# Question: Write a Python program to sort an array of n integers (accept the value of n from
#           user) in ascending order using Bubble Sort.
# ----------------------------------------------------------------------------------------

def practical_01():  # Define the function for this practical.
    n = int(input("Number of elements: "))  # Read the number of integers from the user.
    a = list(map(int, input("Enter integers: ").split()))  # Split the input and convert each value to an integer.
    if len(a) != n:  # Check whether the entered count differs from n.
        print("Invalid number of elements")  # Inform the user that the supplied input is invalid.
    else:  # Run this alternative when the preceding condition does not hold.
        for i in range(n - 1):  # Repeat the sorting passes at most n minus 1 times.
            swapped = False  # Start this pass with no swaps recorded.
            for j in range(n - i - 1):  # Compare adjacent elements in the remaining unsorted part.
                if a[j] > a[j + 1]:  # Check whether the adjacent pair is out of order.
                    a[j], a[j + 1] = a[j + 1], a[j]  # Swap the two elements to place the smaller one first.
                    swapped = True  # Record that a swap occurred in this pass.
            if not swapped:  # If no swap occurred, the array is already sorted.
                break  # Exit the current loop.
        print("Sorted array:", a)  # Display the integers after sorting.

# SAMPLE OUTPUT (executed with the inputs shown):
# Number of elements: 5
# Enter integers: 9 3 7 1 5
# Sorted array: [1, 3, 5, 7, 9]


# ========================================================================================
# PRACTICAL 02 | A01 Q02 | Bubble Sort - Employee Names
# Question: Read the data from the file “employee.txt” and sort names in alphabetical order using
#           Bubble Sort.
# ----------------------------------------------------------------------------------------

def practical_02():  # Define the function for this practical.
    from pathlib import Path  # Import Path to check and create local input files.

    path = Path("employee.txt")  # Set the local text file path for this practical.
    if not path.exists():  # Create sample data only if the required file is missing.
        path.write_text('Ravi\nAsha\nMeena\n', encoding="utf-8")  # Create the sample input file using the supplied names.

    with open(path, encoding="utf-8") as file:  # Open the file for reading and close it automatically afterwards.
        names = [line.strip() for line in file if line.strip()]  # Read nonempty names and remove surrounding whitespace.
    for i in range(len(names) - 1):  # Make one Bubble Sort pass for each unsorted position.
        for j in range(len(names) - i - 1):  # Compare neighboring names in the unsorted portion.
            if names[j].casefold() > names[j + 1].casefold():  # Compare names alphabetically without case differences.
                names[j], names[j + 1] = names[j + 1], names[j]  # Swap names that are in the wrong alphabetical order.
    print("Employee names in alphabetical order:")  # Display employee names in alphabetical order.
    for name in names:  # Visit the sorted names one by one.
        print(name)  # Display the next name in alphabetical order.

# SAMPLE OUTPUT (executed with the inputs shown):
# Employee names in alphabetical order:
# Asha
# Meena
# Ravi


# ========================================================================================
# PRACTICAL 03 | A01 Q03 | Insertion Sort - Integers
# Question: Write a Python program to sort an array of n integers (accept the value of n from
#           user) using Insertion Sort.
# ----------------------------------------------------------------------------------------

def practical_03():  # Define the function for this practical.
    n = int(input("Number of elements: "))  # Read the number of integers from the user.
    a = list(map(int, input("Enter integers: ").split()))  # Split the input and convert each value to an integer.
    if len(a) != n:  # Check whether the entered count differs from n.
        print("Invalid number of elements")  # Inform the user that the supplied input is invalid.
    else:  # Run this alternative when the preceding condition does not hold.
        for i in range(1, n):  # Take each element after the first for insertion.
            key = a[i]  # Save the current value before shifting larger values.
            j = i - 1  # Start comparing with the preceding element.
            while j >= 0 and a[j] > key:  # Move left while earlier elements are larger than the key.
                a[j + 1] = a[j]  # Shift the larger element one position to the right.
                j -= 1  # Move to the previous position.
            a[j + 1] = key  # Insert the saved value into its correct position.
        print("Sorted array:", a)  # Display the integers after sorting.

# SAMPLE OUTPUT (executed with the inputs shown):
# Number of elements: 5
# Enter integers: 9 3 7 1 5
# Sorted array: [1, 3, 5, 7, 9]


# ========================================================================================
# PRACTICAL 04 | A01 Q04 | Insertion Sort - Student Names
# Question: Read the data from the file “student.txt” and sort names in alphabetical order using
#           Insertion Sort.
# ----------------------------------------------------------------------------------------

def practical_04():  # Define the function for this practical.
    from pathlib import Path  # Import Path to check and create local input files.

    path = Path("student.txt")  # Set the local text file path for this practical.
    if not path.exists():  # Create sample data only if the required file is missing.
        path.write_text('Zara\nAmit\nNeha\n', encoding="utf-8")  # Create the sample input file using the supplied names.

    with open(path, encoding="utf-8") as file:  # Open the file for reading and close it automatically afterwards.
        names = [line.strip() for line in file if line.strip()]  # Read nonempty names and remove surrounding whitespace.
    for i in range(1, len(names)):  # Take each name after the first for insertion.
        key = names[i]  # Save the current name before shifting other names.
        j = i - 1  # Start comparing with the preceding element.
        while j >= 0 and names[j].casefold() > key.casefold():  # Move left while earlier names come after the key alphabetically.
            names[j + 1] = names[j]  # Shift the name one position to the right.
            j -= 1  # Move to the previous position.
        names[j + 1] = key  # Insert the saved name into its correct position.
    print("Student names in alphabetical order:")  # Display student names in alphabetical order.
    for name in names:  # Visit the sorted names one by one.
        print(name)  # Display the next name in alphabetical order.

# SAMPLE OUTPUT (executed with the inputs shown):
# Student names in alphabetical order:
# Amit
# Neha
# Zara


# ========================================================================================
# PRACTICAL 05 | A01 Q05 | Merge Sort - Integers
# Question: Write a Python program to sort an array of n integers (accept the value of n from
#           user) using Merge Sort.
# ----------------------------------------------------------------------------------------

def practical_05():  # Define the function for this practical.
    def merge_sort(a):  # Sort the list by dividing it and merging sorted halves.
        if len(a) <= 1:  # Stop recursion for an empty or single-element list.
            return a  # Return the already sorted list.
        mid = len(a) // 2  # Find the middle index to divide the list.
        left = merge_sort(a[:mid])  # Recursively sort the left half.
        right = merge_sort(a[mid:])  # Recursively sort the right half.
        result = []  # Create an empty list to store items.
        i = j = 0  # Start at the first element of both sorted halves.
        while i < len(left) and j < len(right):  # Merge while both halves still contain elements.
            if left[i] <= right[j]:  # Choose the smaller element, preferring the left on a tie.
                result.append(left[i])  # Add the next left element to the merged list.
                i += 1  # Move to the next element in the left half.
            else:  # Take the next element from the right half instead.
                result.append(right[j])  # Add the next right element to the merged list.
                j += 1  # Move to the next element in the right half.
        return result + left[i:] + right[j:]  # Append leftover elements and return the merged list.

    n = int(input("Number of elements: "))  # Read the number of integers from the user.
    a = list(map(int, input("Enter integers: ").split()))  # Split the input and convert each value to an integer.
    if len(a) == n:  # Continue only if the number of inputs is correct.
        print("Sorted array:", merge_sort(a))  # Display the integers after sorting.
    else:  # Handle a mismatch between the requested and entered count.
        print("Invalid number of elements")  # Inform the user that the supplied input is invalid.

# SAMPLE OUTPUT (executed with the inputs shown):
# Number of elements: 5
# Enter integers: 9 3 7 1 5
# Sorted array: [1, 3, 5, 7, 9]


# ========================================================================================
# PRACTICAL 06 | A01 Q06 | Quick Sort - Integers
# Question: Write a Python program to sort an array of n integers (accept the value of n from
#           user) in ascending order using Quick Sort.
# ----------------------------------------------------------------------------------------

def practical_06():  # Define the function for this practical.
    def quick_sort(a):  # Sort the list by partitioning around a pivot.
        if len(a) <= 1:  # Stop recursion for an empty or single-element list.
            return a  # Return the already sorted list.
        pivot = a[-1]  # Choose the last element as the partition pivot.
        left = [x for x in a[:-1] if x <= pivot]  # Collect all other values less than or equal to the pivot.
        right = [x for x in a[:-1] if x > pivot]  # Collect all other values greater than the pivot.
        return quick_sort(left) + [pivot] + quick_sort(right)  # Sort both partitions recursively and combine around the pivot.

    n = int(input("Number of elements: "))  # Read the number of integers from the user.
    a = list(map(int, input("Enter integers: ").split()))  # Split the input and convert each value to an integer.
    if len(a) == n:  # Continue only if the number of inputs is correct.
        print("Sorted array:", quick_sort(a))  # Display the integers after sorting.
    else:  # Handle a mismatch between the requested and entered count.
        print("Invalid number of elements")  # Inform the user that the supplied input is invalid.

# SAMPLE OUTPUT (executed with the inputs shown):
# Number of elements: 5
# Enter integers: 9 3 7 1 5
# Sorted array: [1, 3, 5, 7, 9]


# ========================================================================================
# PRACTICAL 07 | A01 Q07 | Heap Sort - Integers
# Question: Write a Python program to sort an array of n integers (accept the value of n from
#           user) in ascending order using Heap Sort.
# ----------------------------------------------------------------------------------------

def practical_07():  # Define the function for this practical.
    def heapify(a, size, i):  # Restore the max-heap rule below the given index.
        largest = i  # Initially assume the parent is the largest element.
        left, right = 2 * i + 1, 2 * i + 2  # Calculate the left and right child indices in the heap.
        if left < size and a[left] > a[largest]:  # Check whether the left child exists and is larger.
            largest = left  # Remember the left child as the largest so far.
        if right < size and a[right] > a[largest]:  # Check whether the right child exists and is larger.
            largest = right  # Remember the right child as the largest so far.
        if largest != i:  # Check whether the parent must move down the heap.
            a[i], a[largest] = a[largest], a[i]  # Swap the parent with the largest child.
            heapify(a, size, largest)  # Restore the heap property in the affected subtree.

    def heap_sort(a):  # Sort the array by repeatedly extracting the heap maximum.
        n = len(a)  # Get the number of elements in the array.
        for i in range(n // 2 - 1, -1, -1):  # Visit internal nodes from bottom to top to build a max heap.
            heapify(a, n, i)  # Restore the max heap at this internal node.
        for end in range(n - 1, 0, -1):  # Move the current maximum to each final position in turn.
            a[0], a[end] = a[end], a[0]  # Move the largest remaining value to the end of the heap.
            heapify(a, end, 0)  # Restore the heap in the smaller unsorted part.

    n = int(input("Number of elements: "))  # Read the number of integers from the user.
    a = list(map(int, input("Enter integers: ").split()))  # Split the input and convert each value to an integer.
    if len(a) == n:  # Continue only if the number of inputs is correct.
        heap_sort(a)  # Sort the array in place using a max heap.
        print("Sorted array:", a)  # Display the integers after sorting.
    else:  # Handle a mismatch between the requested and entered count.
        print("Invalid number of elements")  # Inform the user that the supplied input is invalid.

# SAMPLE OUTPUT (executed with the inputs shown):
# Number of elements: 5
# Enter integers: 9 3 7 1 5
# Sorted array: [1, 3, 5, 7, 9]


# ========================================================================================
# PRACTICAL 08 | A02 Q01 | Linear Search
# Question: Write a Python program to create an array of n integers. Accept a value x from the
#           user and use Linear Search to check whether the number is present; if present, output
#           its position.
# ----------------------------------------------------------------------------------------

def practical_08():  # Define the function for this practical.
    n = int(input("Number of elements: "))  # Read the number of integers from the user.
    a = list(map(int, input("Enter integers: ").split()))  # Split the input and convert each value to an integer.
    x = int(input("Value to search: "))  # Read value to search as an integer.
    if len(a) != n:  # Check whether the entered count differs from n.
        print("Invalid number of elements")  # Inform the user that the supplied input is invalid.
    else:  # Run this alternative when the preceding condition does not hold.
        for i, value in enumerate(a):  # Visit every value together with its zero-based index.
            if value == x:  # Check whether this value matches the search key.
                print("Found at position", i + 1)  # Print the matching one-based position.
                break  # Exit the current loop.
        else:  # Run only when the search loop finishes without a break.
            print("Number not found")  # Display number not found.

# SAMPLE OUTPUT (executed with the inputs shown):
# Number of elements: 5
# Enter integers: 10 20 30 40 50
# Value to search: 30
# Found at position 3


# ========================================================================================
# PRACTICAL 09 | A02 Q02 | Bubble Sort followed by Binary Search
# Question: Create an array of n integers and sort it using Bubble Sort. Accept a value x from the
#           user and use Binary Search to check whether the number is present; if present, output
#           its position.
# ----------------------------------------------------------------------------------------

def practical_09():  # Define the function for this practical.
    n = int(input("Number of elements: "))  # Read the number of integers from the user.
    a = list(map(int, input("Enter integers: ").split()))  # Split the input and convert each value to an integer.
    if len(a) != n:  # Check whether the entered count differs from n.
        print("Invalid number of elements")  # Inform the user that the supplied input is invalid.
    else:  # Run this alternative when the preceding condition does not hold.
        for i in range(n - 1):  # Repeat the sorting passes at most n minus 1 times.
            for j in range(n - i - 1):  # Compare adjacent elements in the remaining unsorted part.
                if a[j] > a[j + 1]:  # Check whether the adjacent pair is out of order.
                    a[j], a[j + 1] = a[j + 1], a[j]  # Swap the two elements to place the smaller one first.
        print("Sorted array:", a)  # Display the integers after sorting.
        x = int(input("Value to search: "))  # Read value to search as an integer.
        low, high = 0, n - 1  # Set the first and last indices of the search range.
        while low <= high:  # Continue while a valid search range remains.
            mid = (low + high) // 2  # Find the middle index of the current search range.
            if a[mid] == x:  # Check whether the middle value is the target.
                print("Found at sorted position", mid + 1)  # Print the matching one-based position.
                break  # Exit the current loop.
            if x < a[mid]:  # Choose the lower half when the key is smaller.
                high = mid - 1  # Discard the middle and right half of the search range.
            else:  # Search the other half of the remaining range.
                low = mid + 1  # Discard the middle and left half of the search range.
        else:  # Run only when the search loop finishes without a break.
            print("Number not found")  # Display number not found.

# SAMPLE OUTPUT (executed with the inputs shown):
# Number of elements: 5
# Enter integers: 40 10 50 20 30
# Sorted array: [10, 20, 30, 40, 50]
# Value to search: 30
# Found at sorted position 3


# ========================================================================================
# PRACTICAL 10 | A02 Q03 | City Name and STD Code - File Search
# Question: Read the file 'cities.txt' containing names of 100 cities and their STD codes. Accept
#           a city name and use Linear Search to find it and output its STD code; otherwise output
#           “city not in the list”.
# ----------------------------------------------------------------------------------------

def practical_10():  # Define the function for this practical.
    from pathlib import Path  # Import Path to check and create local input files.

    path = Path("cities.txt")  # Set the local text file path for this practical.
    if not path.exists():  # Create sample data only if the required file is missing.
        # Sample 100 city/town records for lab practice.
        path.write_text(  # Start writing the sample city records into the local text file.
            'Delhi 011\nMumbai 022\nBengaluru 080\nHyderabad 040\nAhmedabad 079\nChennai 044\nKolkata 033\nSurat 0261\nPune 020\nJaipur 0141\n'  # Include the next group of sample city names and STD codes.
            'Lucknow 0522\nKanpur 0512\nNagpur 0712\nIndore 0731\nBhopal 0755\nVisakhapatnam 0891\nPatna 0612\nVadodara 0265\nGhaziabad 0120\nLudhiana 0161\n'  # Include the next group of sample city names and STD codes.
            'Agra 0562\nNashik 0253\nFaridabad 0129\nMeerut 0121\nRajkot 0281\nVaranasi 0542\nSrinagar 0194\nDhanbad 0326\nAmritsar 0183\nPrayagraj 0532\n'  # Include the next group of sample city names and STD codes.
            'Canacona 08346\nMargao 08342\nPanaji 0832\nPonda 08343\nSanguem 08345\nBasmathnagar 02454\nGangakhed 02453\nHingoli 02456\nKalamnuri 02455\nParbhani 02452\n'  # Include the next group of sample city names and STD codes.
            'Pathari 02451\nAlibag 02141\nKarjat 02148\nKhopoli 02192\nMahad 02145\nMhasala 02149\nMangaon 02140\nMurud 02144\nPali 02142\nPen 02143\n'  # Include the next group of sample city names and STD codes.
            'Poladpur 02191\nRoha 02194\nShrivardhan 02147\nBaramati 02112\nBhor 02113\nDaund 02117\nIndapur 02111\nJunnar 02132\nKedgaon 02119\nLonavala 02114\n'  # Include the next group of sample city names and STD codes.
            'Manchar 02133\nNahavara 02137\nPirangut 02139\nRajgurunagar 02135\nSaswad 02115\nShirur 02138\nUruli Kanchan 02136\nVelhe 02130\nWalchandnagar 02118\nChiplun 02355\n'  # Include the next group of sample city names and STD codes.
            'Dapoli 02358\nGuhagar 02359\nKhed 02356\nLanja 02351\nMalgund 02357\nRajapur 02353\nRatnagiri 02352\nSanganeshwar 02354\nAtpadi 02343\nIslampur 02342\n'  # Include the next group of sample city names and STD codes.
            'Jath 02344\nSangli 0233\nShirala 02345\nTasgaon 02346\nVita 02347\nDhiwadi 02165\nKarad 02164\nKoregaon 02163\nMahabaleshwar 02168\nMhaswad 02373\n'  # Include the next group of sample city names and STD codes.
            'Medha 02378\nPatan 02372\nPhaltan 02166\nPusegaon 02375\nSakarwadi 02160\nSatara 02162\nShirwal 02169\nVaduj 02161\nWai 02167\nWathar 02371\n',  # Include the next group of sample city names and STD codes.
            encoding="utf-8"  # Use UTF-8 encoding when writing the file.
        )  # Finish the multiline function call.

    query = input("Enter city name: ").strip().casefold()  # Read the city name and normalize spaces and letter case.
    found = False  # Record that no matching city has been found yet.
    with open(path, encoding="utf-8") as file:  # Open the file for reading and close it automatically afterwards.
        for line in file:  # Read each record from the file in order.
            parts = line.strip().rsplit(maxsplit=1)  # Split from the right so multiword city names stay together.
            if len(parts) != 2:  # Skip a record if it does not contain both fields.
                continue  # Skip the remaining statements and start the next iteration.
            city, std_code = parts  # Separate the city name and its STD code as text.
            if city.casefold() == query:  # Compare the city name without case differences.
                print("STD code:", std_code)  # Display the matched STD code as text, keeping leading zeros.
                found = True  # Record that a matching city was found.
                break  # Exit the current loop.
    if not found:  # Check whether the whole search ended without a match.
        print("city not in the list")  # Display city not in the list.

# SAMPLE OUTPUT (executed with the inputs shown):
# Enter city name: Pune
# STD code: 020


# ========================================================================================
# PRACTICAL 11 | A03 Q01 | Dynamic Singly Linked List - Basic Operations
# Question: Dynamic implementation of a Singly Linked List to perform Create, Insert, Delete and
#           Display operations.
# ----------------------------------------------------------------------------------------

def practical_11():  # Define the function for this practical.
    class Node:  # Define the node structure used by this practical.
        def __init__(self, data):  # Initialize the new object and its attributes.
            self.data = data  # Store the value carried by this node.
            self.next = None  # Start with no reference to a next node.

    class SinglyList:  # Define a singly linked list with a head reference.
        def __init__(self):  # Initialize the new object and its attributes.
            self.head = None  # Set the list head to empty.

        def size(self):  # Count the nodes in the list.
            count, node = 0, self.head  # Start counting at zero from the first node.
            while node:  # Continue traversal until the end of the list.
                count += 1  # Count the current node.
                node = node.next  # Advance to the next node.
            return count  # Return the number of nodes counted.

        def insert(self, value, position):  # Insert a value into the data structure.
            if not 1 <= position <= self.size() + 1:  # Reject a position outside the valid range for this operation.
                print("Invalid position")  # Inform the user that the supplied input is invalid.
                return  # Finish this function without returning a value.
            node = Node(value)  # Create a new node containing the given value.
            if position == 1:  # Handle insertion or deletion at the first position separately.
                node.next, self.head = self.head, node  # Link the new node to the old head and make it the head.
                return  # Finish this function without returning a value.
            cur = self.head  # Begin at the first node.
            for _ in range(position - 2):  # Move to the node just before the requested one-based position.
                cur = cur.next  # Advance to the next node.
            node.next, cur.next = cur.next, node  # Insert the new node between the current node and its successor.

        def create(self):  # Build a new list from user input.
            self.head = None  # Set the list head to empty.
            n = int(input("How many nodes? "))  # Read how many nodes as an integer.
            for _ in range(n):  # Repeat once for each requested node or input item.
                self.insert(int(input("Value: ")), self.size() + 1)  # Read the value and insert it at the appropriate position.

        def delete(self, position):  # Remove the requested value or position.
            if not 1 <= position <= self.size():  # Reject a position outside the valid range for this operation.
                print("Invalid position")  # Inform the user that the supplied input is invalid.
                return  # Finish this function without returning a value.
            if position == 1:  # Handle insertion or deletion at the first position separately.
                self.head = self.head.next  # Remove the first node by moving the head forward.
                return  # Finish this function without returning a value.
            cur = self.head  # Begin at the first node.
            for _ in range(position - 2):  # Move to the node just before the requested one-based position.
                cur = cur.next  # Advance to the next node.
            cur.next = cur.next.next  # Skip the node to be deleted and reconnect the list.

        def display(self):  # Show the current data structure contents.
            cur, values = self.head, []  # Start at the head and prepare a list of values for display.
            while cur:  # Walk through the linked list while a current node exists.
                values.append(str(cur.data))  # Convert the current node value to text for display.
                cur = cur.next  # Advance to the next node.
            print(" -> ".join(values + ["None"]))  # Join the collected values with link arrows and display the structure.

    s = SinglyList()  # Create an empty singly linked list.
    while True:  # Repeat until an explicit break or return stops the loop.
        print("1.Create 2.Insert 3.Delete 4.Display 5.Exit")  # Display the numbered choices for the user.
        choice = input("Choice: ")  # Read choice from the user.
        if choice == "1":  # Select the create operation from the menu.
            s.create()  # Build the list using the entered values.
        elif choice == "2":  # Select the insert operation from the menu.
            s.insert(int(input("Value: ")), int(input("Position: ")))  # Read the value and required position, then insert it into the structure.
        elif choice == "3":  # Select the delete operation from the menu.
            s.delete(int(input("Position: ")))  # Read the requested position and delete that node.
        elif choice == "4":  # Select the display operation from the menu.
            s.display()  # Show the stored values in order.
        elif choice == "5":  # Select the exit option to leave this menu.
            break  # Exit the current loop.
        else:  # Handle a menu choice that was not recognized.
            print("Invalid choice")  # Inform the user that the supplied input is invalid.

# SAMPLE OUTPUT (executed with the inputs shown):
# 1.Create 2.Insert 3.Delete 4.Display 5.Exit
# Choice: 1
# How many nodes? 3
# Value: 10
# Value: 20
# Value: 30
# 1.Create 2.Insert 3.Delete 4.Display 5.Exit
# Choice: 2
# Value: 15
# Position: 2
# 1.Create 2.Insert 3.Delete 4.Display 5.Exit
# Choice: 4
# 10 -> 15 -> 20 -> 30 -> None
# 1.Create 2.Insert 3.Delete 4.Display 5.Exit
# Choice: 3
# Position: 3
# 1.Create 2.Insert 3.Delete 4.Display 5.Exit
# Choice: 4
# 10 -> 15 -> 30 -> None
# 1.Create 2.Insert 3.Delete 4.Display 5.Exit
# Choice: 5


# ========================================================================================
# PRACTICAL 12 | A03 Q02 | Singly Linked List - Search and Reverse
# Question: Write a menu-driven program to call the Search and Reverse operations.
# ----------------------------------------------------------------------------------------

def practical_12():  # Define the function for this practical.
    class Node:  # Define the node structure used by this practical.
        def __init__(self, value):  # Initialize the new object and its attributes.
            self.data = value  # Store the value carried by this node.
            self.next = None  # Start with no reference to a next node.

    class SinglyList:  # Define a singly linked list with a head reference.
        def __init__(self):  # Initialize the new object and its attributes.
            self.head = None  # Set the list head to empty.

        def append(self, value):  # Add a node at the end of the list.
            new = Node(value)  # Create a new node containing the given value.
            if self.head is None:  # Check whether the linked list is empty.
                self.head = new  # Make the new node the first node.
                return  # Finish this function without returning a value.
            current = self.head  # Begin at the first node.
            while current.next:  # Continue until the last node is reached.
                current = current.next  # Advance to the next node.
            current.next = new  # Link the new node after the current node.

        def create(self):  # Build a new list from user input.
            self.head = None  # Set the list head to empty.
            n = int(input("Number of nodes: "))  # Read number of nodes as an integer.
            for _ in range(n):  # Repeat once for each requested node or input item.
                self.append(int(input("Value: ")))  # Read a value and append a new node to the list.

        def search(self, key):  # Find the requested value.
            pos, current = 1, self.head  # Start the search at position one and the head node.
            while current:  # Walk through the linked list while a current node exists.
                if current.data == key:  # Check whether the current node contains the search key.
                    return pos  # Return the one-based position of the matching node.
                current = current.next  # Advance to the next node.
                pos += 1  # Increase the one-based search position.
            return -1  # Return minus one to indicate that the value was not found.

        def reverse(self):  # Reverse the links of the singly linked list.
            prev, current = None, self.head  # Start reversal with no previous node and the original head.
            while current:  # Walk through the linked list while a current node exists.
                nxt = current.next  # Save the next node before changing the current link.
                current.next = prev  # Reverse the current node's next reference.
                prev, current = current, nxt  # Advance both pointers to process the next node.
            self.head = prev  # Make the original last node the new head.

        def display(self):  # Show the current data structure contents.
            current, output = self.head, []  # Start at the head and prepare an empty output list.
            while current:  # Walk through the linked list while a current node exists.
                output.append(str(current.data))  # Collect the current node value as display text.
                current = current.next  # Advance to the next node.
            print(" -> ".join(output + ["None"]))  # Join the collected values with link arrows and display the structure.

    s = SinglyList()  # Create an empty singly linked list.
    while True:  # Repeat until an explicit break or return stops the loop.
        print("1.Create 2.Search 3.Reverse 4.Display 5.Exit")  # Display the numbered choices for the user.
        choice = input("Choice: ")  # Read choice from the user.
        if choice == "1":  # Select the create operation from the menu.
            s.create()  # Build the list using the entered values.
        elif choice == "2":  # Select the search operation from the menu.
            p = s.search(int(input("Search value: ")))  # Read the search key and save the matching position.
            print("Not found" if p == -1 else f"Found at position {p}")  # Display the found position or a not-found message.
        elif choice == "3":  # Select the reverse operation from the menu.
            s.reverse()  # Reverse the direction of the list links.
            print("List reversed")  # Display list reversed.
        elif choice == "4":  # Select the display operation from the menu.
            s.display()  # Show the stored values in order.
        elif choice == "5":  # Select the exit option to leave this menu.
            break  # Exit the current loop.
        else:  # Handle a menu choice that was not recognized.
            print("Invalid choice")  # Inform the user that the supplied input is invalid.

# SAMPLE OUTPUT (executed with the inputs shown):
# 1.Create 2.Search 3.Reverse 4.Display 5.Exit
# Choice: 1
# Number of nodes: 3
# Value: 10
# Value: 20
# Value: 30
# 1.Create 2.Search 3.Reverse 4.Display 5.Exit
# Choice: 2
# Search value: 20
# Found at position 2
# 1.Create 2.Search 3.Reverse 4.Display 5.Exit
# Choice: 3
# List reversed
# 1.Create 2.Search 3.Reverse 4.Display 5.Exit
# Choice: 4
# 30 -> 20 -> 10 -> None
# 1.Create 2.Search 3.Reverse 4.Display 5.Exit
# Choice: 5


# ========================================================================================
# PRACTICAL 13 | A03 Q03 | Static Sorted Singly Linked List
# Question: Create a static list in sorted order. Implement Create, Insert and Display operations
#           for a Singly Linked List. Write a menu-driven driver program to call the operations.
# ----------------------------------------------------------------------------------------

def practical_13():  # Define the function for this practical.
    class StaticSortedList:  # Define an index-based fixed-capacity sorted linked list.
        def __init__(self, capacity=20):  # Initialize the new object and its attributes.
            self.capacity = capacity  # Save the maximum capacity, or None for no fixed limit.
            self.init()  # Reset the object to its initial empty state.

        def init(self):  # Reset the structure to its empty state.
            self.nodes = [None] * self.capacity  # Allocate a fixed number of slots for static nodes.
            self.count = 0  # Reset the stored element count to zero.
            self.head = -1  # Use minus one to mark an empty index-based list.

        def insert(self, value):  # Insert a value into the data structure.
            if self.count >= self.capacity:  # Check whether the static list has no unused slots.
                print("List is full")  # Display list is full.
                return  # Finish this function without returning a value.
            index = self.count  # Use the next unused array slot for the new node.
            self.nodes[index] = [value, -1]  # Store the value with minus one as its initial next index.
            self.count += 1  # Increase the number of stored elements by one.
            if self.head == -1 or value < self.nodes[self.head][0]:  # Insert at the head if empty or the new value is smaller than the first.
                self.nodes[index][1] = self.head  # Link the new slot to the previous head index.
                self.head = index  # Make the new slot the head of the static list.
                return  # Finish this function without returning a value.
            current = self.head  # Begin at the first node.
            while self.nodes[current][1] != -1:  # Follow stored links while a next node exists.
                nxt = self.nodes[current][1]  # Read the next node index from the current slot.
                if self.nodes[nxt][0] > value:  # Stop searching when the next value is larger than the inserted value.
                    break  # Exit the current loop.
                current = nxt  # Advance to the next stored node index.
            self.nodes[index][1] = self.nodes[current][1]  # Set the new node's next index to the current successor.
            self.nodes[current][1] = index  # Link the current node to the new node's index.

        def create(self):  # Build a new list from user input.
            self.init()  # Reset the object to its initial empty state.
            n = int(input("Number of values (max 20): "))  # Read number of values (max 20) as an integer.
            if not 0 <= n <= self.capacity:  # Reject a node count outside the fixed storage capacity.
                print("Invalid number of values")  # Inform the user that the supplied input is invalid.
                return  # Finish this function without returning a value.
            for _ in range(n):  # Repeat once for each requested node or input item.
                self.insert(int(input("Value: ")))  # Read the value and insert it at the appropriate position.

        def display(self):  # Show the current data structure contents.
            current, values = self.head, []  # Start at the head and prepare an empty display list.
            while current != -1:  # Follow indices until the end-of-list marker is reached.
                values.append(str(self.nodes[current][0]))  # Collect the value stored at this static node index.
                current = self.nodes[current][1]  # Follow the stored next index rather than the physical array order.
            print(" -> ".join(values + ["None"]))  # Join the collected values with link arrows and display the structure.

    s = StaticSortedList()  # Create an empty sorted static list with the default capacity.
    while True:  # Repeat until an explicit break or return stops the loop.
        print("1.Create 2.Insert 3.Display 4.Exit")  # Display the numbered choices for the user.
        choice = input("Choice: ")  # Read choice from the user.
        if choice == "1":  # Select the create operation from the menu.
            s.create()  # Build the list using the entered values.
        elif choice == "2":  # Select the insert operation from the menu.
            s.insert(int(input("Value: ")))  # Read the value and insert it at the appropriate position.
        elif choice == "3":  # Select the display operation from the menu.
            s.display()  # Show the stored values in order.
        elif choice == "4":  # Select the exit option to leave this menu.
            break  # Exit the current loop.
        else:  # Handle a menu choice that was not recognized.
            print("Invalid choice")  # Inform the user that the supplied input is invalid.

# SAMPLE OUTPUT (executed with the inputs shown):
# 1.Create 2.Insert 3.Display 4.Exit
# Choice: 1
# Number of values (max 20): 3
# Value: 30
# Value: 10
# Value: 20
# 1.Create 2.Insert 3.Display 4.Exit
# Choice: 2
# Value: 15
# 1.Create 2.Insert 3.Display 4.Exit
# Choice: 3
# 10 -> 15 -> 20 -> 30 -> None
# 1.Create 2.Insert 3.Display 4.Exit
# Choice: 4


# ========================================================================================
# PRACTICAL 14 | A04 Q01 | Dynamic Doubly Linked List
# Question: Create a dynamic Doubly Linked List to perform Create, Insert, Delete, Display and
#           Search operations.
# ----------------------------------------------------------------------------------------

def practical_14():  # Define the function for this practical.
    class Node:  # Define the node structure used by this practical.
        def __init__(self, data):  # Initialize the new object and its attributes.
            self.data = data  # Store the value carried by this node.
            self.prev = None  # Start with no reference to a previous node.
            self.next = None  # Start with no reference to a next node.

    class DoublyList:  # Define a linked list with forward and backward references.
        def __init__(self):  # Initialize the new object and its attributes.
            self.head = None  # Set the list head to empty.

        def length(self):  # Count the nodes in the list.
            cur, n = self.head, 0  # Start counting from the head with a count of zero.
            while cur:  # Walk through the linked list while a current node exists.
                cur, n = cur.next, n + 1  # Move to the next node and increase the count.
            return n  # Return the number of nodes counted.

        def insert(self, value, pos):  # Insert a value into the data structure.
            if not 1 <= pos <= self.length() + 1:  # Reject a position outside the valid range for this operation.
                print("Invalid position")  # Inform the user that the supplied input is invalid.
                return  # Finish this function without returning a value.
            node = Node(value)  # Create a new node containing the given value.
            if pos == 1:  # Handle the first position separately.
                node.next = self.head  # Link the new node to the existing first node.
                if self.head:  # Check whether an existing first node needs to be updated.
                    self.head.prev = node  # Set the old head's previous link to the new node.
                self.head = node  # Make the new node the first node.
                return  # Finish this function without returning a value.
            cur = self.head  # Begin at the first node.
            for _ in range(pos - 2):  # Move to the predecessor of the requested one-based position.
                cur = cur.next  # Advance to the next node.
            node.prev, node.next = cur, cur.next  # Set the new node's previous and next references.
            if cur.next:  # Check whether a following node exists before accessing it.
                cur.next.prev = node  # Update the following node's previous link.
            cur.next = node  # Update the preceding node to point to the new node.

        def create(self):  # Build a new list from user input.
            self.head = None  # Set the list head to empty.
            n = int(input("Number of nodes: "))  # Read number of nodes as an integer.
            for _ in range(n):  # Repeat once for each requested node or input item.
                self.insert(int(input("Value: ")), self.length() + 1)  # Read the value and insert it at the appropriate position.

        def delete(self, pos):  # Remove the requested value or position.
            if not 1 <= pos <= self.length():  # Reject a position outside the valid range for this operation.
                print("Invalid position")  # Inform the user that the supplied input is invalid.
                return  # Finish this function without returning a value.
            cur = self.head  # Begin at the first node.
            for _ in range(pos - 1):  # Move from the head to the requested one-based position.
                cur = cur.next  # Advance to the next node.
            if cur.prev:  # Check whether a previous node exists before updating it.
                cur.prev.next = cur.next  # Link the previous node to the deleted node's successor.
            else:  # The node has no predecessor, so update the head.
                self.head = cur.next  # Move the head to the next node when deleting the first node.
            if cur.next:  # Check whether a following node exists before accessing it.
                cur.next.prev = cur.prev  # Link the next node back to the deleted node's predecessor.

        def search(self, value):  # Find the requested value.
            cur, pos = self.head, 1  # Start the search at the head with position one.
            while cur:  # Walk through the linked list while a current node exists.
                if cur.data == value:  # Check whether the current node contains the requested value.
                    return pos  # Return the one-based position of the matching node.
                cur, pos = cur.next, pos + 1  # Move to the next node and increment the position.
            return -1  # Return minus one to indicate that the value was not found.

        def display(self):  # Show the current data structure contents.
            cur, values = self.head, []  # Start at the head and prepare a list of values for display.
            while cur:  # Walk through the linked list while a current node exists.
                values.append(str(cur.data))  # Convert the current node value to text for display.
                cur = cur.next  # Advance to the next node.
            print(" <-> ".join(values + ["None"]))  # Join the collected values with link arrows and display the structure.

    d = DoublyList()  # Create an empty doubly linked list.
    while True:  # Repeat until an explicit break or return stops the loop.
        print("1.Create 2.Insert 3.Delete 4.Display 5.Search 6.Exit")  # Display the numbered choices for the user.
        ch = input("Choice: ")  # Read choice from the user.
        if ch == "1":  # Select the create operation from the menu.
            d.create()  # Build the list using the entered values.
        elif ch == "2":  # Select the insert operation from the menu.
            d.insert(int(input("Value: ")), int(input("Position: ")))  # Read the value and required position, then insert it into the structure.
        elif ch == "3":  # Select the delete operation from the menu.
            d.delete(int(input("Position: ")))  # Read the requested position and delete that node.
        elif ch == "4":  # Select the display operation from the menu.
            d.display()  # Show the stored values in order.
        elif ch == "5":  # Select the search operation from the menu.
            p = d.search(int(input("Search value: ")))  # Read the search key and save the matching position.
            print("Not found" if p == -1 else f"Found at position {p}")  # Display the found position or a not-found message.
        elif ch == "6":  # Select the exit option to leave this menu.
            break  # Exit the current loop.
        else:  # Handle a menu choice that was not recognized.
            print("Invalid choice")  # Inform the user that the supplied input is invalid.

# SAMPLE OUTPUT (executed with the inputs shown):
# 1.Create 2.Insert 3.Delete 4.Display 5.Search 6.Exit
# Choice: 1
# Number of nodes: 3
# Value: 10
# Value: 20
# Value: 30
# 1.Create 2.Insert 3.Delete 4.Display 5.Search 6.Exit
# Choice: 2
# Value: 15
# Position: 2
# 1.Create 2.Insert 3.Delete 4.Display 5.Search 6.Exit
# Choice: 4
# 10 <-> 15 <-> 20 <-> 30 <-> None
# 1.Create 2.Insert 3.Delete 4.Display 5.Search 6.Exit
# Choice: 5
# Search value: 15
# Found at position 2
# 1.Create 2.Insert 3.Delete 4.Display 5.Search 6.Exit
# Choice: 3
# Position: 3
# 1.Create 2.Insert 3.Delete 4.Display 5.Search 6.Exit
# Choice: 4
# 10 <-> 15 <-> 30 <-> None
# 1.Create 2.Insert 3.Delete 4.Display 5.Search 6.Exit
# Choice: 6


# ========================================================================================
# PRACTICAL 15 | A04 Q02 | Doubly Linked List - Insert and Display
# Question: Implement Insert and Display operations for a Doubly Linked List. Write a menu-driven
#           Python driver program to call the operations.
# ----------------------------------------------------------------------------------------

def practical_15():  # Define the function for this practical.
    class Node:  # Define the node structure used by this practical.
        def __init__(self, data):  # Initialize the new object and its attributes.
            self.data = data  # Store the value carried by this node.
            self.prev = None  # Start with no reference to a previous node.
            self.next = None  # Start with no reference to a next node.

    class DoublyList:  # Define a linked list with forward and backward references.
        def __init__(self):  # Initialize the new object and its attributes.
            self.head = None  # Set the list head to empty.

        def insert(self, data, position):  # Insert a value into the data structure.
            new = Node(data)  # Create a new node containing the given data.
            if position == 1:  # Handle insertion or deletion at the first position separately.
                new.next = self.head  # Link the new node to the existing first node.
                if self.head:  # Check whether an existing first node needs to be updated.
                    self.head.prev = new  # Set the old head's previous link to the new node.
                self.head = new  # Make the new node the first node.
                return  # Finish this function without returning a value.
            current = self.head  # Begin at the first node.
            for _ in range(position - 2):  # Move to the node just before the requested one-based position.
                if current is None:  # Check whether traversal has gone beyond the list.
                    break  # Exit the current loop.
                current = current.next  # Advance to the next node.
            if current is None:  # Check whether traversal has gone beyond the list.
                print("Invalid position")  # Inform the user that the supplied input is invalid.
                return  # Finish this function without returning a value.
            new.next, new.prev = current.next, current  # Connect the new node to both surrounding nodes.
            if current.next:  # Check whether a following node exists before accessing it.
                current.next.prev = new  # Update the following node's previous link.
            current.next = new  # Link the new node after the current node.

        def display(self):  # Show the current data structure contents.
            current, values = self.head, []  # Start at the head and prepare an empty display list.
            while current:  # Walk through the linked list while a current node exists.
                values.append(str(current.data))  # Convert the current node value to text for display.
                current = current.next  # Advance to the next node.
            print(" <-> ".join(values + ["None"]))  # Join the collected values with link arrows and display the structure.

    d = DoublyList()  # Create an empty doubly linked list.
    while True:  # Repeat until an explicit break or return stops the loop.
        print("1.Insert 2.Display 3.Exit")  # Display the numbered choices for the user.
        choice = input("Choice: ")  # Read choice from the user.
        if choice == "1":  # Run the menu operation selected by option 1.
            value = int(input("Value: "))  # Read value as an integer.
            position = int(input("Position: "))  # Read position as an integer.
            if position < 1:  # Reject positions below the first valid position.
                print("Invalid position")  # Inform the user that the supplied input is invalid.
            else:  # Run this alternative when the preceding condition does not hold.
                d.insert(value, position)  # Insert the new value at the requested location.
        elif choice == "2":  # Select the display operation from the menu.
            d.display()  # Show the stored values in order.
        elif choice == "3":  # Select the exit option to leave this menu.
            break  # Exit the current loop.
        else:  # Handle a menu choice that was not recognized.
            print("Invalid choice")  # Inform the user that the supplied input is invalid.

# SAMPLE OUTPUT (executed with the inputs shown):
# 1.Insert 2.Display 3.Exit
# Choice: 1
# Value: 10
# Position: 1
# 1.Insert 2.Display 3.Exit
# Choice: 1
# Value: 30
# Position: 2
# 1.Insert 2.Display 3.Exit
# Choice: 1
# Value: 20
# Position: 2
# 1.Insert 2.Display 3.Exit
# Choice: 2
# 10 <-> 20 <-> 30 <-> None
# 1.Insert 2.Display 3.Exit
# Choice: 3


# ========================================================================================
# PRACTICAL 16 | A05 Q01 | Circular Doubly Linked List
# Question: Create a dynamic Doubly Circular Linked List to perform Create, Insert, Delete,
#           Display and Search operations.
# ----------------------------------------------------------------------------------------

def practical_16():  # Define the function for this practical.
    class Node:  # Define the node structure used by this practical.
        def __init__(self, data):  # Initialize the new object and its attributes.
            self.data = data  # Store the value carried by this node.
            self.prev = self.next = None  # Initialize both node references as empty.

    class CircularDoublyList:  # Define a doubly linked list whose ends connect in a circle.
        def __init__(self):  # Initialize the new object and its attributes.
            self.head = None  # Set the list head to empty.

        def length(self):  # Count the nodes in the list.
            if self.head is None:  # Check whether the linked list is empty.
                return 0  # Return zero because there are no nodes to count.
            n, cur = 1, self.head.next  # Count the head and begin at the second node.
            while cur != self.head:  # Traverse until the circular list returns to its head.
                n, cur = n + 1, cur.next  # Count this node and advance around the circle.
            return n  # Return the number of nodes counted.

        def insert(self, value, pos):  # Insert a value into the data structure.
            size = self.length()  # Find the current list length for position validation.
            if not 1 <= pos <= size + 1:  # Reject a position outside the valid range for this operation.
                print("Invalid position")  # Inform the user that the supplied input is invalid.
                return  # Finish this function without returning a value.
            node = Node(value)  # Create a new node containing the given value.
            if self.head is None:  # Check whether the linked list is empty.
                node.prev = node.next = node  # Make a one-node doubly circular list link to itself in both directions.
                self.head = node  # Make the new node the first node.
                return  # Finish this function without returning a value.
            if pos == 1:  # Handle the first position separately.
                before, after = self.head.prev, self.head  # Choose the tail and old head as the two neighbors.
                self.head = node  # Make the new node the first node.
            else:  # Handle a position other than the first node.
                before = self.head  # Start finding the insertion predecessor at the head.
                for _ in range(pos - 2):  # Move to the predecessor of the requested one-based position.
                    before = before.next  # Move forward to locate the predecessor.
                after = before.next  # Save the successor of the insertion position.
            node.prev, node.next = before, after  # Connect the new node to its two neighbors.
            before.next, after.prev = node, node  # Connect both neighbors back to the new node.

        def create(self):  # Build a new list from user input.
            self.head = None  # Set the list head to empty.
            n = int(input("Number of nodes: "))  # Read number of nodes as an integer.
            for _ in range(n):  # Repeat once for each requested node or input item.
                self.insert(int(input("Value: ")), self.length() + 1)  # Read the value and insert it at the appropriate position.

        def delete(self, pos):  # Remove the requested value or position.
            size = self.length()  # Find the current list length for position validation.
            if not 1 <= pos <= size:  # Reject a position outside the valid range for this operation.
                print("Invalid position")  # Inform the user that the supplied input is invalid.
                return  # Finish this function without returning a value.
            cur = self.head  # Begin at the first node.
            for _ in range(pos - 1):  # Move from the head to the requested one-based position.
                cur = cur.next  # Advance to the next node.
            if size == 1:  # Handle deletion when only one node remains.
                self.head = None  # Set the list head to empty.
                return  # Finish this function without returning a value.
            cur.prev.next, cur.next.prev = cur.next, cur.prev  # Bypass the deleted node in both directions.
            if cur == self.head:  # Check whether traversal returned to the head or the head is being deleted.
                self.head = cur.next  # Move the head to the next node when deleting the first node.

        def search(self, value):  # Find the requested value.
            if self.head is None:  # Check whether the linked list is empty.
                return -1  # Return minus one to indicate that the value was not found.
            cur, pos = self.head, 1  # Start the search at the head with position one.
            while True:  # Repeat until an explicit break or return stops the loop.
                if cur.data == value:  # Check whether the current node contains the requested value.
                    return pos  # Return the one-based position of the matching node.
                cur, pos = cur.next, pos + 1  # Move to the next node and increment the position.
                if cur == self.head:  # Check whether traversal returned to the head or the head is being deleted.
                    return -1  # Return minus one to indicate that the value was not found.

        def display(self):  # Show the current data structure contents.
            if self.head is None:  # Check whether the linked list is empty.
                print("List is empty")  # Display list is empty.
                return  # Finish this function without returning a value.
            values, cur = [], self.head  # Prepare display values and start the traversal at the head.
            while True:  # Repeat until an explicit break or return stops the loop.
                values.append(str(cur.data))  # Convert the current node value to text for display.
                cur = cur.next  # Advance to the next node.
                if cur == self.head:  # Check whether traversal returned to the head or the head is being deleted.
                    break  # Exit the current loop.
            print(" <-> ".join(values) + " <-> (head)")  # Join the collected values with link arrows and display the structure.

    c = CircularDoublyList()  # Create an empty circular doubly linked list.
    while True:  # Repeat until an explicit break or return stops the loop.
        print("1.Create 2.Insert 3.Delete 4.Display 5.Search 6.Exit")  # Display the numbered choices for the user.
        ch = input("Choice: ")  # Read choice from the user.
        if ch == "1":  # Select the create operation from the menu.
            c.create()  # Build the list using the entered values.
        elif ch == "2":  # Select the insert operation from the menu.
            c.insert(int(input("Value: ")), int(input("Position: ")))  # Read the value and required position, then insert it into the structure.
        elif ch == "3":  # Select the delete operation from the menu.
            c.delete(int(input("Position: ")))  # Read the requested position and delete that node.
        elif ch == "4":  # Select the display operation from the menu.
            c.display()  # Show the stored values in order.
        elif ch == "5":  # Select the search operation from the menu.
            pos = c.search(int(input("Search value: ")))  # Read the search key and save the matching position.
            print("Not found" if pos == -1 else f"Found at position {pos}")  # Display the found position or a not-found message.
        elif ch == "6":  # Select the exit option to leave this menu.
            break  # Exit the current loop.
        else:  # Handle a menu choice that was not recognized.
            print("Invalid choice")  # Inform the user that the supplied input is invalid.

# SAMPLE OUTPUT (executed with the inputs shown):
# 1.Create 2.Insert 3.Delete 4.Display 5.Search 6.Exit
# Choice: 1
# Number of nodes: 3
# Value: 10
# Value: 20
# Value: 30
# 1.Create 2.Insert 3.Delete 4.Display 5.Search 6.Exit
# Choice: 2
# Value: 15
# Position: 2
# 1.Create 2.Insert 3.Delete 4.Display 5.Search 6.Exit
# Choice: 4
# 10 <-> 15 <-> 20 <-> 30 <-> (head)
# 1.Create 2.Insert 3.Delete 4.Display 5.Search 6.Exit
# Choice: 5
# Search value: 20
# Found at position 3
# 1.Create 2.Insert 3.Delete 4.Display 5.Search 6.Exit
# Choice: 3
# Position: 1
# 1.Create 2.Insert 3.Delete 4.Display 5.Search 6.Exit
# Choice: 4
# 15 <-> 20 <-> 30 <-> (head)
# 1.Create 2.Insert 3.Delete 4.Display 5.Search 6.Exit
# Choice: 6


# ========================================================================================
# PRACTICAL 17 | A05 Q02 | Circular Singly Linked List
# Question: Create a dynamic Singly Circular Linked List to perform Create, Insert, Delete and
#           Display operations.
# ----------------------------------------------------------------------------------------

def practical_17():  # Define the function for this practical.
    class Node:  # Define the node structure used by this practical.
        def __init__(self, data):  # Initialize the new object and its attributes.
            self.data = data  # Store the value carried by this node.
            self.next = None  # Start with no reference to a next node.

    class CircularSinglyList:  # Define a singly linked list whose last node points to the head.
        def __init__(self):  # Initialize the new object and its attributes.
            self.head = None  # Set the list head to empty.

        def length(self):  # Count the nodes in the list.
            if self.head is None:  # Check whether the linked list is empty.
                return 0  # Return zero because there are no nodes to count.
            n, cur = 1, self.head.next  # Count the head and begin at the second node.
            while cur != self.head:  # Traverse until the circular list returns to its head.
                n, cur = n + 1, cur.next  # Count this node and advance around the circle.
            return n  # Return the number of nodes counted.

        def insert(self, value, pos):  # Insert a value into the data structure.
            size = self.length()  # Find the current list length for position validation.
            if not 1 <= pos <= size + 1:  # Reject a position outside the valid range for this operation.
                print("Invalid position")  # Inform the user that the supplied input is invalid.
                return  # Finish this function without returning a value.
            node = Node(value)  # Create a new node containing the given value.
            if self.head is None:  # Check whether the linked list is empty.
                node.next = node  # Make a one-node circular list link to itself.
                self.head = node  # Make the new node the first node.
            elif pos == 1:  # Handle the first position in a nonempty or multi-node list.
                tail = self.head  # Start looking for the tail from the head.
                while tail.next != self.head:  # Search until the next reference points back to the head.
                    tail = tail.next  # Move the tail reference to the newly appended node.
                node.next, tail.next = self.head, node  # Link the new first node and reconnect the tail.
                self.head = node  # Make the new node the first node.
            else:  # Handle a position other than the first node.
                prev = self.head  # Start locating the predecessor at the head.
                for _ in range(pos - 2):  # Move to the predecessor of the requested one-based position.
                    prev = prev.next  # Move to the next possible predecessor.
                node.next, prev.next = prev.next, node  # Insert the new node after the predecessor.

        def create(self):  # Build a new list from user input.
            self.head = None  # Set the list head to empty.
            n = int(input("Number of nodes: "))  # Read number of nodes as an integer.
            for _ in range(n):  # Repeat once for each requested node or input item.
                self.insert(int(input("Value: ")), self.length() + 1)  # Read the value and insert it at the appropriate position.

        def delete(self, pos):  # Remove the requested value or position.
            size = self.length()  # Find the current list length for position validation.
            if not 1 <= pos <= size:  # Reject a position outside the valid range for this operation.
                print("Invalid position")  # Inform the user that the supplied input is invalid.
                return  # Finish this function without returning a value.
            if size == 1:  # Handle deletion when only one node remains.
                self.head = None  # Set the list head to empty.
            elif pos == 1:  # Handle the first position in a nonempty or multi-node list.
                tail = self.head  # Start looking for the tail from the head.
                while tail.next != self.head:  # Search until the next reference points back to the head.
                    tail = tail.next  # Move the tail reference to the newly appended node.
                self.head = self.head.next  # Remove the first node by moving the head forward.
                tail.next = self.head  # Reconnect the last node to the new head.
            else:  # Handle a position other than the first node.
                prev = self.head  # Start locating the predecessor at the head.
                for _ in range(pos - 2):  # Move to the predecessor of the requested one-based position.
                    prev = prev.next  # Move to the next possible predecessor.
                prev.next = prev.next.next  # Bypass the target node to remove it from the chain.

        def display(self):  # Show the current data structure contents.
            if self.head is None:  # Check whether the linked list is empty.
                print("List is empty")  # Display list is empty.
                return  # Finish this function without returning a value.
            cur, values = self.head, []  # Start at the head and prepare a list of values for display.
            while True:  # Repeat until an explicit break or return stops the loop.
                values.append(str(cur.data))  # Convert the current node value to text for display.
                cur = cur.next  # Advance to the next node.
                if cur == self.head:  # Check whether traversal returned to the head or the head is being deleted.
                    break  # Exit the current loop.
            print(" -> ".join(values) + " -> (head)")  # Join the collected values with link arrows and display the structure.

    c = CircularSinglyList()  # Create an empty circular singly linked list.
    while True:  # Repeat until an explicit break or return stops the loop.
        print("1.Create 2.Insert 3.Delete 4.Display 5.Exit")  # Display the numbered choices for the user.
        ch = input("Choice: ")  # Read choice from the user.
        if ch == "1":  # Select the create operation from the menu.
            c.create()  # Build the list using the entered values.
        elif ch == "2":  # Select the insert operation from the menu.
            c.insert(int(input("Value: ")), int(input("Position: ")))  # Read the value and required position, then insert it into the structure.
        elif ch == "3":  # Select the delete operation from the menu.
            c.delete(int(input("Position: ")))  # Read the requested position and delete that node.
        elif ch == "4":  # Select the display operation from the menu.
            c.display()  # Show the stored values in order.
        elif ch == "5":  # Select the exit option to leave this menu.
            break  # Exit the current loop.
        else:  # Handle a menu choice that was not recognized.
            print("Invalid choice")  # Inform the user that the supplied input is invalid.

# SAMPLE OUTPUT (executed with the inputs shown):
# 1.Create 2.Insert 3.Delete 4.Display 5.Exit
# Choice: 1
# Number of nodes: 3
# Value: 10
# Value: 20
# Value: 30
# 1.Create 2.Insert 3.Delete 4.Display 5.Exit
# Choice: 4
# 10 -> 20 -> 30 -> (head)
# 1.Create 2.Insert 3.Delete 4.Display 5.Exit
# Choice: 2
# Value: 15
# Position: 1
# 1.Create 2.Insert 3.Delete 4.Display 5.Exit
# Choice: 4
# 15 -> 10 -> 20 -> 30 -> (head)
# 1.Create 2.Insert 3.Delete 4.Display 5.Exit
# Choice: 3
# Position: 2
# 1.Create 2.Insert 3.Delete 4.Display 5.Exit
# Choice: 4
# 15 -> 20 -> 30 -> (head)
# 1.Create 2.Insert 3.Delete 4.Display 5.Exit
# Choice: 5


# ========================================================================================
# PRACTICAL 18 | A06 Q01 | Merge Two Sorted Linked Lists
# Question: Merge two sorted lists.
# ----------------------------------------------------------------------------------------

def practical_18():  # Define the function for this practical.
    class Node:  # Define the node structure used by this practical.
        def __init__(self, data):  # Initialize the new object and its attributes.
            self.data = data  # Store the value carried by this node.
            self.next = None  # Start with no reference to a next node.

    def make_list(values):  # Convert input values to a linked list.
        dummy = tail = Node(0)  # Create a temporary dummy head and a tail reference for building the list.
        for value in values:  # Process each supplied value in order.
            tail.next = Node(value)  # Append a newly created node to the result list.
            tail = tail.next  # Move the tail reference to the newly appended node.
        return dummy.next  # Return the real list after skipping the dummy head.

    def merge(a, b):  # Merge two sorted linked lists.
        dummy = tail = Node(0)  # Create a temporary dummy head and a tail reference for building the list.
        while a and b:  # Merge while both sorted linked lists have nodes remaining.
            if a.data <= b.data:  # Choose the smaller front value, preferring the first list on a tie.
                tail.next, a = a, a.next  # Attach the first list's node and advance its pointer.
            else:  # Take the smaller node from the second list instead.
                tail.next, b = b, b.next  # Attach the second list's node and advance its pointer.
            tail = tail.next  # Move the tail reference to the newly appended node.
        tail.next = a if a else b  # Attach the remaining nodes from whichever list is not empty.
        return dummy.next  # Return the real list after skipping the dummy head.

    def values(head):  # Collect linked-list values in a Python list.
        output = []  # Create an empty list to store items.
        while head:  # Process nodes until the list ends.
            output.append(head.data)  # Collect the value stored in the current node.
            head = head.next  # Advance to the next linked node.
        return output  # Return the collected node values.

    a = list(map(int, input("First sorted list: ").split()))  # Read space-separated integers for first sorted list.
    b = list(map(int, input("Second sorted list: ").split()))  # Read space-separated integers for second sorted list.
    if a != sorted(a) or b != sorted(b):  # Reject lists that are not already in ascending order.
        print("Both input lists must be sorted")  # Display both input lists must be sorted.
    else:  # Run this alternative when the preceding condition does not hold.
        result = merge(make_list(a), make_list(b))  # Build both linked lists and merge them in sorted order.
        print("Merged list:", values(result))  # Display the merged linked list as a Python list.

# SAMPLE OUTPUT (executed with the inputs shown):
# First sorted list: 1 3 5
# Second sorted list: 2 4 6
# Merged list: [1, 2, 3, 4, 5, 6]


# ========================================================================================
# PRACTICAL 19 | A06 Q02 | Addition of Two Polynomials
# Question: Perform addition of two polynomials in a single variable.
# ----------------------------------------------------------------------------------------

def practical_19():  # Define the function for this practical.
    class Term:  # Define a polynomial term with coefficient, power and next link.
        def __init__(self, coefficient, power):  # Initialize the new object and its attributes.
            self.coefficient = coefficient  # Store the numeric multiplier of this polynomial term.
            self.power = power  # Store the exponent of this polynomial term.
            self.next = None  # Start with no reference to a next node.

    def from_coeffs(coeffs):  # Build linked polynomial terms from coefficient indices.
        dummy = tail = Term(0, 0)  # Create a temporary polynomial node and a tail reference.
        for power, coeff in enumerate(coeffs):  # Use each coefficient's index as its power of x.
            if coeff != 0:  # Keep only terms whose coefficient is nonzero.
                tail.next = Term(coeff, power)  # Append a term containing its coefficient and power.
                tail = tail.next  # Move the tail reference to the newly appended node.
        return dummy.next  # Return the real list after skipping the dummy head.

    def add_poly(a, b):  # Add two linked polynomials by matching powers.
        dummy = tail = Term(0, 0)  # Create a temporary polynomial node and a tail reference.
        while a or b:  # Continue until all terms from both polynomials are processed.
            if b is None or (a and a.power < b.power):  # Take the first polynomial's term if its power comes first.
                power, coeff = a.power, a.coefficient  # Copy the power and coefficient of the first term.
                a = a.next  # Advance to the next term in the first polynomial.
            elif a is None or b.power < a.power:  # Take the second polynomial's term if its power comes first.
                power, coeff = b.power, b.coefficient  # Copy the power and coefficient of the second term.
                b = b.next  # Advance to the next term in the second polynomial.
            else:  # Combine the terms because their powers are equal.
                power, coeff = a.power, a.coefficient + b.coefficient  # Add coefficients of terms with equal powers.
                a, b = a.next, b.next  # Advance both polynomial pointers after combining matching powers.
            if coeff != 0:  # Keep only terms whose coefficient is nonzero.
                tail.next = Term(coeff, power)  # Append a term containing its coefficient and power.
                tail = tail.next  # Move the tail reference to the newly appended node.
        return dummy.next  # Return the real list after skipping the dummy head.

    def to_coeffs(head):  # Convert linked terms back into a coefficient list.
        result = []  # Create an empty list to store items.
        while head:  # Process nodes until the list ends.
            while len(result) < head.power:  # Fill missing lower powers with zero coefficients.
                result.append(0)  # Insert zero for a missing power.
            result.append(head.coefficient)  # Store the current term's coefficient at its power index.
            head = head.next  # Advance to the next linked node.
        return result or [0]  # Return the coefficient list or zero for an empty polynomial.

    a = list(map(int, input("Polynomial A coefficients: ").split()))  # Read space-separated integers for polynomial a coefficients.
    b = list(map(int, input("Polynomial B coefficients: ").split()))  # Read space-separated integers for polynomial b coefficients.
    result = add_poly(from_coeffs(a), from_coeffs(b))  # Build both polynomials and add terms with matching powers.
    print("Sum coefficients (constant first):", to_coeffs(result))  # Display sum coefficients from the constant term upward.

# SAMPLE OUTPUT (executed with the inputs shown):
# Polynomial A coefficients: 2 3 1
# Polynomial B coefficients: 4 1 5
# Sum coefficients (constant first): [6, 4, 6]


# ========================================================================================
# PRACTICAL 20 | A06 Q03 | Multiplication of Two Polynomials
# Question: Perform multiplication of two polynomials in a single variable.
# ----------------------------------------------------------------------------------------

def practical_20():  # Define the function for this practical.
    class Term:  # Define a polynomial term with coefficient, power and next link.
        def __init__(self, coefficient, power):  # Initialize the new object and its attributes.
            self.coefficient = coefficient  # Store the numeric multiplier of this polynomial term.
            self.power = power  # Store the exponent of this polynomial term.
            self.next = None  # Start with no reference to a next node.

    def from_coeffs(coeffs):  # Build linked polynomial terms from coefficient indices.
        dummy = tail = Term(0, 0)  # Create a temporary polynomial node and a tail reference.
        for power, coeff in enumerate(coeffs):  # Use each coefficient's index as its power of x.
            if coeff:  # Skip terms whose coefficient is zero.
                tail.next = Term(coeff, power)  # Append a term containing its coefficient and power.
                tail = tail.next  # Move the tail reference to the newly appended node.
        return dummy.next  # Return the real list after skipping the dummy head.

    def multiply(a, b):  # Multiply all pairs of polynomial terms.
        sums = {}  # Create a dictionary to accumulate coefficients by power.
        first = a  # Start at the first term of the first polynomial.
        while first:  # Process each term of the first polynomial.
            second = b  # Restart the second polynomial for each first-polynomial term.
            while second:  # Multiply the current first term by each second term.
                power = first.power + second.power  # Add exponents when multiplying terms.
                product = first.coefficient * second.coefficient  # Multiply the two coefficients.
                sums[power] = sums.get(power, 0) + product  # Combine products having the same exponent.
                second = second.next  # Move to the next term of the second polynomial.
            first = first.next  # Move to the next term of the first polynomial.
        dummy = tail = Term(0, 0)  # Create a temporary polynomial node and a tail reference.
        for power in sorted(sums):  # Visit accumulated powers in increasing order.
            if sums[power] != 0:  # Omit result terms with a zero coefficient.
                tail.next = Term(sums[power], power)  # Append a nonzero result term to the polynomial list.
                tail = tail.next  # Move the tail reference to the newly appended node.
        return dummy.next  # Return the real list after skipping the dummy head.

    def coefficients(head):  # Convert linked polynomial terms to coefficients.
        result = []  # Create an empty list to store items.
        while head:  # Process nodes until the list ends.
            while len(result) < head.power:  # Fill missing lower powers with zero coefficients.
                result.append(0)  # Insert zero for a missing power.
            result.append(head.coefficient)  # Store the current term's coefficient at its power index.
            head = head.next  # Advance to the next linked node.
        return result or [0]  # Return the coefficient list or zero for an empty polynomial.

    a = list(map(int, input("Polynomial A coefficients: ").split()))  # Read space-separated integers for polynomial a coefficients.
    b = list(map(int, input("Polynomial B coefficients: ").split()))  # Read space-separated integers for polynomial b coefficients.
    product = multiply(from_coeffs(a), from_coeffs(b))  # Build both polynomials and multiply their terms.
    print("Product coefficients (constant first):", coefficients(product))  # Display product coefficients from the constant term upward.

# SAMPLE OUTPUT (executed with the inputs shown):
# Polynomial A coefficients: 1 2
# Polynomial B coefficients: 3 4
# Product coefficients (constant first): [3, 10, 8]


# ========================================================================================
# PRACTICAL 21 | A07 Q01 | Binary Search Tree - Menu-Driven Operations
# Question: Write a menu-driven Python program to implement a Binary Search Tree with Create,
#           Insert, Delete, Display and Search operations.
# ----------------------------------------------------------------------------------------

def practical_21():  # Define the function for this practical.
    class Node:  # Define the node structure used by this practical.
        def __init__(self, data):  # Initialize the new object and its attributes.
            self.data = data  # Store the value carried by this node.
            self.left = self.right = None  # Start with no left or right child.

    def insert(root, value):  # Insert a value into the data structure.
        if root is None:  # Check for an empty tree or subtree.
            return Node(value)  # Create a node at the empty position.
        if value < root.data:  # Choose the left subtree for a smaller value.
            root.left = insert(root.left, value)  # Recursively insert into the left subtree and reconnect it.
        elif value > root.data:  # Choose the right subtree for a larger value.
            root.right = insert(root.right, value)  # Recursively insert into the right subtree and reconnect it.
        return root  # Return the current root reference after the operation.

    def minimum(root):  # Find the smallest node in a BST subtree.
        while root.left:  # Follow left children to locate the smallest value.
            root = root.left  # Move to the left child.
        return root  # Return the current root reference after the operation.

    def delete(root, value):  # Remove the requested value or position.
        if root is None:  # Check for an empty tree or subtree.
            return None  # Return an empty subtree because the target was not found here.
        if value < root.data:  # Choose the left subtree for a smaller value.
            root.left = delete(root.left, value)  # Delete from the left subtree and reconnect the result.
        elif value > root.data:  # Choose the right subtree for a larger value.
            root.right = delete(root.right, value)  # Delete from the right subtree and reconnect the result.
        else:  # The target tree node has been found; handle its deletion.
            if root.left is None:  # Check whether the target node has no left child.
                return root.right  # Replace the deleted node with its right child.
            if root.right is None:  # Check whether the target node has no right child.
                return root.left  # Replace the deleted node with its left child.
            successor = minimum(root.right)  # Find the inorder successor in the right subtree.
            root.data = successor.data  # Copy the successor value into the node being deleted.
            root.right = delete(root.right, successor.data)  # Remove the duplicate successor from the right subtree.
        return root  # Return the current root reference after the operation.

    def search(root, value):  # Find the requested value.
        while root:  # Continue searching while a tree node exists.
            if root.data == value:  # Check whether the current tree node matches the target.
                return True  # Report that the requested value was found.
            root = root.left if value < root.data else root.right  # Choose the next subtree according to the BST ordering rule.
        return False  # Report that the search ended without finding the value.

    def inorder(root):  # Traverse left subtree, root, then right subtree.
        if root:  # Visit the subtree only when its root exists.
            yield from inorder(root.left)  # Visit all values in the left subtree first.
            yield root.data  # Produce the current node's value.
            yield from inorder(root.right)  # Visit the right subtree after the current node.

    root = None  # Start with an empty tree or reset the existing tree.
    while True:  # Repeat until an explicit break or return stops the loop.
        print("1.Create 2.Insert 3.Delete 4.Display 5.Search 6.Exit")  # Display the numbered choices for the user.
        ch = input("Choice: ")  # Read choice from the user.
        if ch == "1":  # Run the menu operation selected by option 1.
            root = None  # Start with an empty tree or reset the existing tree.
            data = list(map(int, input("Tree values: ").split()))  # Read space-separated integers for tree values.
            for value in data:  # Insert each entered tree value in order.
                root = insert(root, value)  # Insert the value and keep the updated root reference.
        elif ch == "2":  # Run the menu operation selected by option 2.
            root = insert(root, int(input("Insert value: ")))  # Read the new key, insert it into the BST and update the root.
        elif ch == "3":  # Run the menu operation selected by option 3.
            root = delete(root, int(input("Delete value: ")))  # Read the key to delete and keep the updated BST root.
        elif ch == "4":  # Run the menu operation selected by option 4.
            print("Inorder:", list(inorder(root)))  # Show the BST values in ascending inorder traversal.
        elif ch == "5":  # Run the menu operation selected by option 5.
            print("Found" if search(root, int(input("Search value: ")))  # Display whether the BST search succeeds.
                  else "Not found")  # Show Not found when the BST search returns False.
        elif ch == "6":  # Select the exit option to leave this menu.
            break  # Exit the current loop.
        else:  # Handle a menu choice that was not recognized.
            print("Invalid choice")  # Inform the user that the supplied input is invalid.

# SAMPLE OUTPUT (executed with the inputs shown):
# 1.Create 2.Insert 3.Delete 4.Display 5.Search 6.Exit
# Choice: 1
# Tree values: 50 30 70 20 40 60 80
# 1.Create 2.Insert 3.Delete 4.Display 5.Search 6.Exit
# Choice: 4
# Inorder: [20, 30, 40, 50, 60, 70, 80]
# 1.Create 2.Insert 3.Delete 4.Display 5.Search 6.Exit
# Choice: 5
# Search value: 40
# Found
# 1.Create 2.Insert 3.Delete 4.Display 5.Search 6.Exit
# Choice: 3
# Delete value: 30
# 1.Create 2.Insert 3.Delete 4.Display 5.Search 6.Exit
# Choice: 4
# Inorder: [20, 40, 50, 60, 70, 80]
# 1.Create 2.Insert 3.Delete 4.Display 5.Search 6.Exit
# Choice: 2
# Insert value: 35
# 1.Create 2.Insert 3.Delete 4.Display 5.Search 6.Exit
# Choice: 4
# Inorder: [20, 35, 40, 50, 60, 70, 80]
# 1.Create 2.Insert 3.Delete 4.Display 5.Search 6.Exit
# Choice: 6


# ========================================================================================
# PRACTICAL 22 | A07 Q02 | Count Leaf Nodes in a BST
# Question: Write a Python program to count the number of leaf nodes in the tree.
# ----------------------------------------------------------------------------------------

def practical_22():  # Define the function for this practical.
    class Node:  # Define the node structure used by this practical.
        def __init__(self, value):  # Initialize the new object and its attributes.
            self.data = value  # Store the value carried by this node.
            self.left = self.right = None  # Start with no left or right child.

    def insert(root, value):  # Insert a value into the data structure.
        if root is None:  # Check for an empty tree or subtree.
            return Node(value)  # Create a node at the empty position.
        if value < root.data:  # Choose the left subtree for a smaller value.
            root.left = insert(root.left, value)  # Recursively insert into the left subtree and reconnect it.
        elif value > root.data:  # Choose the right subtree for a larger value.
            root.right = insert(root.right, value)  # Recursively insert into the right subtree and reconnect it.
        return root  # Return the current root reference after the operation.

    def count_leaves(root):  # Count nodes without children recursively.
        if root is None:  # Check for an empty tree or subtree.
            return 0  # Return zero because there are no nodes to count.
        if root.left is None and root.right is None:  # A node with no children is a leaf.
            return 1  # Count this childless node as one leaf.
        return count_leaves(root.left) + count_leaves(root.right)  # Add the leaf counts of the two subtrees.

    root = None  # Start with an empty tree or reset the existing tree.
    for value in map(int, input("BST values: ").split()):  # Read space-separated integers and process each BST value.
        root = insert(root, value)  # Insert the value and keep the updated root reference.
    print("Number of leaf nodes:", count_leaves(root))  # Count and display all childless nodes in the tree.

# SAMPLE OUTPUT (executed with the inputs shown):
# BST values: 50 30 70 20 40 60 80
# Number of leaf nodes: 4


# ========================================================================================
# PRACTICAL 23 | A08 Q01 | Static and Dynamic Stacks
# Question: Implement static and dynamic stacks to perform Init, Push, Pop, Peek, IsEmpty and
#           IsFull operations.
# ----------------------------------------------------------------------------------------

def practical_23():  # Define the function for this practical.
    class Stack:  # Define a stack supporting fixed and growing storage.
        def __init__(self, capacity=None):  # Initialize the new object and its attributes.
            self.capacity = capacity  # Save the maximum capacity, or None for no fixed limit.
            self.init()  # Reset the object to its initial empty state.

        def init(self):  # Reset the structure to its empty state.
            self._data = [None] * self.capacity if self.capacity is not None else []  # Allocate fixed slots for static mode or an empty growing list for dynamic mode.
            self.top = -1  # Mark the stack as empty with a top index of minus one.

        @property  # Allow this method to be accessed like an attribute.
        def items(self):  # Expose the active stack elements.
            return self._data[:self.top + 1]  # Return only the active elements of the stack.

        def is_empty(self):  # Check whether there are no stored elements.
            return self.top == -1  # Report whether the stack contains no elements.

        def is_full(self):  # Check whether the fixed capacity has been reached.
            return self.capacity is not None and self.top + 1 >= self.capacity  # Report full only when a fixed-capacity stack has no free slot.

        def push(self, value):  # Add a new value to the top of the stack.
            if self.is_full():  # Prevent insertion if the fixed-capacity structure is full.
                print("Stack overflow")  # Report that no free slot is available.
                return  # Finish this function without returning a value.
            self.top += 1  # Move the top index to the next stack position.
            if self.capacity is None:  # Select dynamic storage when no fixed capacity was specified.
                self._data.append(value)  # Append the new value in dynamic mode.
            else:  # Use the fixed-capacity storage branch.
                self._data[self.top] = value  # Store the new value in the fixed-capacity stack slot.

        def pop(self):  # Remove the top stack value.
            if self.is_empty():  # Prevent removal when the structure has no elements.
                print("Stack underflow")  # Report that removal is impossible from an empty structure.
                return  # Finish this function without returning a value.
            value = self._data[self.top]  # Read the most recently pushed value.
            if self.capacity is None:  # Select dynamic storage when no fixed capacity was specified.
                self._data.pop()  # Remove the last value from the dynamic list.
            else:  # Use the fixed-capacity storage branch.
                self._data[self.top] = None  # Clear the occupied slot in the static stack.
            self.top -= 1  # Move the top index down after removing a value.
            print("Popped:", value)  # Display the element just removed from the stack.

        def peek(self):  # Show the next removable element without deleting it.
            print("Top:", self._data[self.top] if not self.is_empty() else "Empty")  # Display whether the structure is empty.

    while True:  # Repeat until an explicit break or return stops the loop.
        mode = input("Choose 1.Static, 2.Dynamic or 3.Exit: ")  # Read choose 1.static, 2.dynamic or 3.exit from the user.
        if mode == "3":  # Exit the outer mode-selection menu.
            break  # Exit the current loop.
        if mode not in ("1", "2"):  # Reject any mode other than static or dynamic.
            print("Invalid choice")  # Inform the user that the supplied input is invalid.
            continue  # Skip the remaining statements and start the next iteration.
        if mode == "1":  # Select the fixed-capacity implementation.
            size = int(input("Capacity: "))  # Read capacity as an integer.
            if size <= 0:  # Reject a nonpositive storage capacity.
                print("Capacity must be positive")  # Display capacity must be positive.
                continue  # Skip the remaining statements and start the next iteration.
            stack = Stack(size)  # Create a static stack with the requested fixed capacity.
        else:  # Select the growing implementation without a fixed capacity.
            stack = Stack()  # Create a dynamic stack with no fixed capacity. No fixed size; limited by system memory.
        while True:  # Repeat until an explicit break or return stops the loop.
            print("1.Init 2.Push 3.Pop 4.Peek 5.IsEmpty 6.IsFull")  # Display the numbered choices for the user.
            print("7.Display 8.Exit")  # Display the numbered choices for the user.
            ch = input("Choice: ")  # Read choice from the user.
            if ch == "1":  # Select the init operation from the menu.
                stack.init()  # Reset the structure to empty.
            elif ch == "2":  # Select the push operation from the menu.
                stack.push(input("Value: "))  # Read the value and push it onto the stack.
            elif ch == "3":  # Select the pop operation from the menu.
                stack.pop()  # Remove the top item; here it discards the matching opening parenthesis.
            elif ch == "4":  # Select the peek operation from the menu.
                stack.peek()  # Show the next item without removing it.
            elif ch == "5":  # Run the menu operation selected by option 5.
                print("IsEmpty:", stack.is_empty())  # Display whether the structure is empty.
            elif ch == "6":  # Run the menu operation selected by option 6.
                print("IsFull:", stack.is_full())  # Display whether the fixed capacity is full.
            elif ch == "7":  # Run the menu operation selected by option 7.
                print("Stack:", stack.items)  # Display the active stack values from bottom to top.
            elif ch == "8":  # Select the exit option to leave this menu.
                break  # Exit the current loop.
            else:  # Handle a menu choice that was not recognized.
                print("Invalid choice")  # Inform the user that the supplied input is invalid.

# SAMPLE OUTPUT (executed with the inputs shown):
# Choose 1.Static, 2.Dynamic or 3.Exit: 1
# Capacity: 2
# 1.Init 2.Push 3.Pop 4.Peek 5.IsEmpty 6.IsFull
# 7.Display 8.Exit
# Choice: 2
# Value: 10
# 1.Init 2.Push 3.Pop 4.Peek 5.IsEmpty 6.IsFull
# 7.Display 8.Exit
# Choice: 2
# Value: 20
# 1.Init 2.Push 3.Pop 4.Peek 5.IsEmpty 6.IsFull
# 7.Display 8.Exit
# Choice: 6
# IsFull: True
# 1.Init 2.Push 3.Pop 4.Peek 5.IsEmpty 6.IsFull
# 7.Display 8.Exit
# Choice: 2
# Value: 30
# Stack overflow
# 1.Init 2.Push 3.Pop 4.Peek 5.IsEmpty 6.IsFull
# 7.Display 8.Exit
# Choice: 7
# Stack: ['10', '20']
# 1.Init 2.Push 3.Pop 4.Peek 5.IsEmpty 6.IsFull
# 7.Display 8.Exit
# Choice: 3
# Popped: 20
# 1.Init 2.Push 3.Pop 4.Peek 5.IsEmpty 6.IsFull
# 7.Display 8.Exit
# Choice: 4
# Top: 10
# 1.Init 2.Push 3.Pop 4.Peek 5.IsEmpty 6.IsFull
# 7.Display 8.Exit
# Choice: 8
# Choose 1.Static, 2.Dynamic or 3.Exit: 2
# 1.Init 2.Push 3.Pop 4.Peek 5.IsEmpty 6.IsFull
# 7.Display 8.Exit
# Choice: 5
# IsEmpty: True
# 1.Init 2.Push 3.Pop 4.Peek 5.IsEmpty 6.IsFull
# 7.Display 8.Exit
# Choice: 2
# Value: X
# 1.Init 2.Push 3.Pop 4.Peek 5.IsEmpty 6.IsFull
# 7.Display 8.Exit
# Choice: 2
# Value: Y
# 1.Init 2.Push 3.Pop 4.Peek 5.IsEmpty 6.IsFull
# 7.Display 8.Exit
# Choice: 6
# IsFull: False
# 1.Init 2.Push 3.Pop 4.Peek 5.IsEmpty 6.IsFull
# 7.Display 8.Exit
# Choice: 4
# Top: Y
# 1.Init 2.Push 3.Pop 4.Peek 5.IsEmpty 6.IsFull
# 7.Display 8.Exit
# Choice: 3
# Popped: Y
# 1.Init 2.Push 3.Pop 4.Peek 5.IsEmpty 6.IsFull
# 7.Display 8.Exit
# Choice: 7
# Stack: ['X']
# 1.Init 2.Push 3.Pop 4.Peek 5.IsEmpty 6.IsFull
# 7.Display 8.Exit
# Choice: 1
# 1.Init 2.Push 3.Pop 4.Peek 5.IsEmpty 6.IsFull
# 7.Display 8.Exit
# Choice: 5
# IsEmpty: True
# 1.Init 2.Push 3.Pop 4.Peek 5.IsEmpty 6.IsFull
# 7.Display 8.Exit
# Choice: 3
# Stack underflow
# 1.Init 2.Push 3.Pop 4.Peek 5.IsEmpty 6.IsFull
# 7.Display 8.Exit
# Choice: 8
# Choose 1.Static, 2.Dynamic or 3.Exit: 3


# ========================================================================================
# PRACTICAL 24 | A09 Q01 | Reverse a String and Check Palindrome
# Question: Implement an algorithm that reverses a string of characters using a stack and checks
#           whether a string is a palindrome.
# ----------------------------------------------------------------------------------------

def practical_24():  # Define the function for this practical.
    text = input("Enter string: ")  # Read enter string from the user.
    stack = list(text)  # Turn the string characters into a stack.
    reversed_text = ""  # Start with an empty reversed string.
    while stack:  # Continue while the stack has items to process.
        reversed_text += stack.pop()  # Pop the last character and append it to the reversed text.
    print("Reversed string:", reversed_text)  # Display the characters in reverse order.
    if text.casefold() == reversed_text.casefold():  # Compare original and reversed strings without letter-case differences.
        print("Palindrome")  # Report that the original and reversed strings match ignoring case.
    else:  # Handle the case where the reversed text does not match.
        print("Not a palindrome")  # Report that the strings differ when reversed.

# SAMPLE OUTPUT (executed with the inputs shown):
# Enter string: Madam
# Reversed string: madaM
# Palindrome


# ========================================================================================
# PRACTICAL 25 | A09 Q02 | Infix to Postfix Conversion
# Question: Convert an infix expression to postfix notation.
# ----------------------------------------------------------------------------------------

def practical_25():  # Define the function for this practical.
    def precedence(op):  # Return the priority level of an arithmetic operator.
        return {'+': 1, '-': 1, '*': 2, '/': 2, '^': 3}.get(op, 0)  # Give higher priority to multiplication and division than addition; power is highest.

    def infix_to_postfix(expr):  # Convert infix notation to postfix using an operator stack.
        result, stack = [], []  # Create an output list and an operator stack.
        expect_operand = True  # Require an operand or opening bracket next.
        for ch in expr.replace(" ", ""):  # Process the expression one non-space character at a time.
            if ch.isalnum():  # Identify a single-letter or single-digit operand.
                if not expect_operand:  # Detect a missing operator between operands or groups.
                    raise ValueError("Missing operator")  # Reject invalid input by raising a ValueError.
                result.append(ch)  # Send the operand directly to the postfix output.
                expect_operand = False  # An operand is complete, so require an operator or closing bracket next.
            elif ch == '(':  # Handle an opening parenthesis.
                if not expect_operand:  # Detect a missing operator between operands or groups.
                    raise ValueError("Missing operator")  # Reject invalid input by raising a ValueError.
                stack.append(ch)  # Push this operator or opening bracket onto the stack.
            elif ch == ')':  # Handle a closing parenthesis.
                if expect_operand:  # Reject an operator or closing bracket when an operand is required.
                    raise ValueError("Missing operand")  # Reject invalid input by raising a ValueError.
                while stack and stack[-1] != '(':  # Pop operators until reaching the matching opening bracket.
                    result.append(stack.pop())  # Move the top operator from the stack to the output.
                if not stack:  # Check whether the matching opening bracket is missing.
                    raise ValueError("Unbalanced parentheses")  # Reject invalid input by raising a ValueError.
                stack.pop()  # Remove the top item; here it discards the matching opening parenthesis.
            elif ch in '+-*/^':  # Handle a supported arithmetic operator.
                if expect_operand:  # Reject an operator or closing bracket when an operand is required.
                    raise ValueError("Missing operand")  # Reject invalid input by raising a ValueError.
                expect_operand = True  # Require an operand or opening bracket next.
                while stack and stack[-1] != '(':  # Pop operators until reaching the matching opening bracket.
                    top = stack[-1]  # Inspect the top operator without removing it.
                    if (precedence(top) > precedence(ch) or  # Pop a stacked operator when it has higher priority,
                        (precedence(top) == precedence(ch) and ch != '^')):  # or equal priority except for right-associative exponentiation.
                        result.append(stack.pop())  # Move the top operator from the stack to the output.
                    else:  # Run this alternative when the preceding condition does not hold.
                        break  # Exit the current loop.
                stack.append(ch)  # Push this operator or opening bracket onto the stack.
            else:  # Run this alternative when the preceding condition does not hold.
                raise ValueError("Unsupported character: " + ch)  # Reject invalid input by raising a ValueError.
        if expect_operand:  # Reject an operator or closing bracket when an operand is required.
            raise ValueError("Missing operand")  # Reject invalid input by raising a ValueError.
        while stack:  # Continue while the stack has items to process.
            op = stack.pop()  # Remove the next remaining operator from the stack.
            if op == '(':  # Detect an unmatched opening parenthesis while emptying the stack.
                raise ValueError("Unbalanced parentheses")  # Reject invalid input by raising a ValueError.
            result.append(op)  # Append the operator to the postfix output.
        return ''.join(result)  # Join the output symbols to form the postfix expression.

    try:  # Attempt the operation and handle expected errors below.
        expression = input("Infix (single-character operands): ")  # Read infix (single-character operands) from the user.
        print("Postfix:", infix_to_postfix(expression))  # Convert and display the postfix form of the expression.
    except ValueError as exc:  # Handle the specified error instead of stopping with a traceback.
        print("Error:", exc)  # Display the caught input or expression error.

# SAMPLE OUTPUT (executed with the inputs shown):
# Infix (single-character operands): A+B*C
# Postfix: ABC*+


# ========================================================================================
# PRACTICAL 26 | A09 Q03 | Evaluation of Postfix Expression
# Question: Evaluate a postfix expression.
# ----------------------------------------------------------------------------------------

def practical_26():  # Define the function for this practical.
    OPERATORS = {'+', '-', '*', '/', '^'}  # Define the supported arithmetic operators.

    def evaluate(tokens):  # Evaluate a postfix expression using an operand stack.
        stack = []  # Create an empty list to store items.
        for token in tokens:  # Read each postfix token from left to right.
            if token not in OPERATORS:  # Treat a non-operator token as a numeric operand.
                stack.append(float(token))  # Convert an operand to a number and push it onto the stack.
                continue  # Skip the remaining statements and start the next iteration.
            if len(stack) < 2:  # Check that an operator has two available operands.
                raise ValueError("Missing operands")  # Reject invalid input by raising a ValueError.
            right = stack.pop()  # Pop the right operand first to preserve operand order.
            left = stack.pop()  # Pop the left operand second.
            if token == '+':  # Select addition for this operator.
                stack.append(left + right)  # Add the operands and push the result.
            elif token == '-':  # Select subtraction for this operator.
                stack.append(left - right)  # Subtract right from left and push the result.
            elif token == '*':  # Select multiplication for this operator.
                stack.append(left * right)  # Multiply the operands and push the result.
            elif token == '/':  # Select division for this operator.
                stack.append(left / right)  # Divide left by right and push the result.
            elif token == '^':  # Select exponentiation for this operator.
                stack.append(left ** right)  # Raise the left operand to the right power and push the result.
        if len(stack) != 1:  # A valid postfix expression must leave exactly one result.
            raise ValueError("Invalid postfix expression")  # Reject invalid input by raising a ValueError.
        return stack[0]  # Return the final value remaining on the stack.

    try:  # Attempt the operation and handle expected errors below.
        expression = input("Postfix expression: ").strip()  # Read postfix expression from the user.
        tokens = expression.split()  # Split a space-separated postfix expression into tokens.
        # Also accept compact single-digit expressions, e.g. 234*+.
        if len(tokens) == 1 and any(ch in OPERATORS for ch in expression[1:]):  # Detect compact postfix notation containing an operator after the first character.
            tokens = list(expression)  # Use individual characters for compact postfix notation.
        print("Result:", evaluate(tokens))  # Evaluate the postfix tokens and display the final number.
    except (ValueError, ZeroDivisionError) as exc:  # Handle the specified error instead of stopping with a traceback.
        print("Error:", exc)  # Display the caught input or expression error.

# SAMPLE OUTPUT (executed with the inputs shown):
# Postfix expression: 2 3 4 * +
# Result: 14.0


# ========================================================================================
# PRACTICAL 27 | A10 Q01 | Static and Dynamic Linear Queues
# Question: Implement static and dynamic linear queues to perform Init, Enqueue, Dequeue, Peek,
#           IsEmpty and IsFull operations.
# ----------------------------------------------------------------------------------------

def practical_27():  # Define the function for this practical.
    class LinearQueue:  # Define a FIFO queue using fixed or growing Python-list storage.
        def __init__(self, capacity=None):  # Initialize the new object and its attributes.
            self.capacity = capacity  # Save the maximum capacity, or None for no fixed limit.
            self.init()  # Reset the object to its initial empty state.

        def init(self):  # Reset the structure to its empty state.
            self._data = [None] * self.capacity if self.capacity is not None else []  # Allocate fixed slots for static mode or an empty growing list for dynamic mode.
            self.count = 0  # Reset the stored element count to zero.

        @property  # Allow this method to be accessed like an attribute.
        def data(self):  # Expose the active queue elements.
            return self._data[:self.count]  # Return only the currently occupied queue elements.

        def is_empty(self):  # Check whether there are no stored elements.
            return self.count == 0  # Report whether the queue contains no items.

        def is_full(self):  # Check whether the fixed capacity has been reached.
            return self.capacity is not None and self.count >= self.capacity  # Report full only when a fixed-capacity queue has no free slot.

        def enqueue(self, item):  # Add an item at the rear of the queue.
            if self.is_full():  # Prevent insertion if the fixed-capacity structure is full.
                print("Queue overflow")  # Report that no free slot is available.
                return  # Finish this function without returning a value.
            if self.capacity is None:  # Select dynamic storage when no fixed capacity was specified.
                self._data.append(item)  # Append the item at the rear in dynamic mode.
            else:  # Use the fixed-capacity storage branch.
                self._data[self.count] = item  # Store the item in the next fixed-capacity slot.
            self.count += 1  # Increase the number of stored elements by one.

        def dequeue(self):  # Remove an item from the front of the queue.
            if self.is_empty():  # Prevent removal when the structure has no elements.
                print("Queue underflow")  # Report that removal is impossible from an empty structure.
                return  # Finish this function without returning a value.
            item = self._data[0]  # Read the first queued item.
            if self.capacity is None:  # Select dynamic storage when no fixed capacity was specified.
                self._data.pop(0)  # Remove the front item from the dynamic Python list.
            else:  # Run this alternative when the preceding condition does not hold.
                for i in range(1, self.count):  # Visit remaining items after the removed front element.
                    self._data[i - 1] = self._data[i]  # Shift each remaining item one slot toward the front.
                self._data[self.count - 1] = None  # Clear the unused final slot of the static queue.
            self.count -= 1  # Decrease the number of stored items after removal.
            print("Removed:", item)  # Display the element just removed from the front of the queue.

        def peek(self):  # Show the next removable element without deleting it.
            print("Front:", self._data[0] if not self.is_empty() else "Empty")  # Display whether the structure is empty.

    while True:  # Repeat until an explicit break or return stops the loop.
        mode = input("Choose 1.Static, 2.Dynamic or 3.Exit: ")  # Read choose 1.static, 2.dynamic or 3.exit from the user.
        if mode == "3":  # Exit the outer mode-selection menu.
            break  # Exit the current loop.
        if mode not in ("1", "2"):  # Reject any mode other than static or dynamic.
            print("Invalid choice")  # Inform the user that the supplied input is invalid.
            continue  # Skip the remaining statements and start the next iteration.
        if mode == "1":  # Select the fixed-capacity implementation.
            size = int(input("Capacity: "))  # Read capacity as an integer.
            if size <= 0:  # Reject a nonpositive storage capacity.
                print("Capacity must be positive")  # Display capacity must be positive.
                continue  # Skip the remaining statements and start the next iteration.
            q = LinearQueue(size)  # Create a static queue with the requested fixed capacity.
        else:  # Select the growing implementation without a fixed capacity.
            q = LinearQueue()  # Create a dynamic queue with no fixed capacity.
        while True:  # Repeat until an explicit break or return stops the loop.
            print("1.Init 2.Enqueue 3.Dequeue 4.Peek 5.IsEmpty")  # Display the numbered choices for the user.
            print("6.IsFull 7.Display 8.Exit")  # Display the numbered choices for the user.
            ch = input("Choice: ")  # Read choice from the user.
            if ch == "1":  # Select the init operation from the menu.
                q.init()  # Reset the structure to empty.
            elif ch == "2":  # Select the enqueue operation from the menu.
                q.enqueue(input("Value: "))  # Read the value and add it to the queue.
            elif ch == "3":  # Select the dequeue operation from the menu.
                q.dequeue()  # Remove the first item from the queue.
            elif ch == "4":  # Select the peek operation from the menu.
                q.peek()  # Show the next item without removing it.
            elif ch == "5":  # Run the menu operation selected by option 5.
                print("IsEmpty:", q.is_empty())  # Display whether the structure is empty.
            elif ch == "6":  # Run the menu operation selected by option 6.
                print("IsFull:", q.is_full())  # Display whether the fixed capacity is full.
            elif ch == "7":  # Run the menu operation selected by option 7.
                print("Queue:", q.data)  # Display the active queue items from front to rear.
            elif ch == "8":  # Select the exit option to leave this menu.
                break  # Exit the current loop.
            else:  # Handle a menu choice that was not recognized.
                print("Invalid choice")  # Inform the user that the supplied input is invalid.

# SAMPLE OUTPUT (executed with the inputs shown):
# Choose 1.Static, 2.Dynamic or 3.Exit: 1
# Capacity: 2
# 1.Init 2.Enqueue 3.Dequeue 4.Peek 5.IsEmpty
# 6.IsFull 7.Display 8.Exit
# Choice: 2
# Value: A
# 1.Init 2.Enqueue 3.Dequeue 4.Peek 5.IsEmpty
# 6.IsFull 7.Display 8.Exit
# Choice: 2
# Value: B
# 1.Init 2.Enqueue 3.Dequeue 4.Peek 5.IsEmpty
# 6.IsFull 7.Display 8.Exit
# Choice: 6
# IsFull: True
# 1.Init 2.Enqueue 3.Dequeue 4.Peek 5.IsEmpty
# 6.IsFull 7.Display 8.Exit
# Choice: 2
# Value: C
# Queue overflow
# 1.Init 2.Enqueue 3.Dequeue 4.Peek 5.IsEmpty
# 6.IsFull 7.Display 8.Exit
# Choice: 7
# Queue: ['A', 'B']
# 1.Init 2.Enqueue 3.Dequeue 4.Peek 5.IsEmpty
# 6.IsFull 7.Display 8.Exit
# Choice: 3
# Removed: A
# 1.Init 2.Enqueue 3.Dequeue 4.Peek 5.IsEmpty
# 6.IsFull 7.Display 8.Exit
# Choice: 4
# Front: B
# 1.Init 2.Enqueue 3.Dequeue 4.Peek 5.IsEmpty
# 6.IsFull 7.Display 8.Exit
# Choice: 8
# Choose 1.Static, 2.Dynamic or 3.Exit: 2
# 1.Init 2.Enqueue 3.Dequeue 4.Peek 5.IsEmpty
# 6.IsFull 7.Display 8.Exit
# Choice: 5
# IsEmpty: True
# 1.Init 2.Enqueue 3.Dequeue 4.Peek 5.IsEmpty
# 6.IsFull 7.Display 8.Exit
# Choice: 2
# Value: X
# 1.Init 2.Enqueue 3.Dequeue 4.Peek 5.IsEmpty
# 6.IsFull 7.Display 8.Exit
# Choice: 2
# Value: Y
# 1.Init 2.Enqueue 3.Dequeue 4.Peek 5.IsEmpty
# 6.IsFull 7.Display 8.Exit
# Choice: 6
# IsFull: False
# 1.Init 2.Enqueue 3.Dequeue 4.Peek 5.IsEmpty
# 6.IsFull 7.Display 8.Exit
# Choice: 4
# Front: X
# 1.Init 2.Enqueue 3.Dequeue 4.Peek 5.IsEmpty
# 6.IsFull 7.Display 8.Exit
# Choice: 3
# Removed: X
# 1.Init 2.Enqueue 3.Dequeue 4.Peek 5.IsEmpty
# 6.IsFull 7.Display 8.Exit
# Choice: 7
# Queue: ['Y']
# 1.Init 2.Enqueue 3.Dequeue 4.Peek 5.IsEmpty
# 6.IsFull 7.Display 8.Exit
# Choice: 1
# 1.Init 2.Enqueue 3.Dequeue 4.Peek 5.IsEmpty
# 6.IsFull 7.Display 8.Exit
# Choice: 5
# IsEmpty: True
# 1.Init 2.Enqueue 3.Dequeue 4.Peek 5.IsEmpty
# 6.IsFull 7.Display 8.Exit
# Choice: 3
# Queue underflow
# 1.Init 2.Enqueue 3.Dequeue 4.Peek 5.IsEmpty
# 6.IsFull 7.Display 8.Exit
# Choice: 8
# Choose 1.Static, 2.Dynamic or 3.Exit: 3


# ========================================================================================
# PRACTICAL 28 | A10 Q02 | Circular Queue
# Question: Implement a circular queue.
# ----------------------------------------------------------------------------------------

def practical_28():  # Define the function for this practical.
    class CircularQueue:  # Define a fixed-size queue that wraps around its buffer.
        def __init__(self, capacity):  # Initialize the new object and its attributes.
            if capacity <= 0:  # Reject a circular queue with nonpositive capacity.
                raise ValueError("Capacity must be positive")  # Reject invalid input by raising a ValueError.
            self.data = [None] * capacity  # Allocate the fixed-size circular buffer.
            self.capacity = capacity  # Save the maximum capacity, or None for no fixed limit.
            self.front, self.rear, self.count = 0, -1, 0  # Initialize front, rear and item count for an empty circular queue.

        def enqueue(self, value):  # Add an item at the rear of the queue.
            if self.count == self.capacity:  # Check whether every circular buffer slot is occupied.
                print("Queue is full")  # Display queue is full.
                return  # Finish this function without returning a value.
            self.rear = (self.rear + 1) % self.capacity  # Move rear forward and wrap to index zero when needed.
            self.data[self.rear] = value  # Store the new value at the rear index.
            self.count += 1  # Increase the number of stored elements by one.

        def dequeue(self):  # Remove an item from the front of the queue.
            if self.count == 0:  # Check whether the queue has no elements.
                print("Queue is empty")  # Display queue is empty.
                return  # Finish this function without returning a value.
            print("Removed:", self.data[self.front])  # Display the front value before clearing its slot.
            self.data[self.front] = None  # Clear the slot of the removed front item.
            self.front = (self.front + 1) % self.capacity  # Advance front with wraparound to reuse available slots.
            self.count -= 1  # Decrease the number of stored items after removal.

        def display(self):  # Show the current data structure contents.
            values = [self.data[(self.front + i) % self.capacity]  # Read circular queue items starting at front, with wraparound.
                      for i in range(self.count)]  # Collect exactly the number of occupied queue slots.
            print("Queue:", values)  # Display circular queue items in FIFO order.

    capacity = int(input("Capacity: "))  # Read capacity as an integer.
    while capacity <= 0:  # Keep asking until the user enters a positive capacity.
        print("Capacity must be positive")  # Display capacity must be positive.
        capacity = int(input("Capacity: "))  # Read capacity as an integer.
    q = CircularQueue(capacity)  # Create an empty circular queue with the requested capacity.
    while True:  # Repeat until an explicit break or return stops the loop.
        print("1.Enqueue 2.Dequeue 3.Peek 4.Display 5.Exit")  # Display the numbered choices for the user.
        ch = input("Choice: ")  # Read choice from the user.
        if ch == "1":  # Select the enqueue operation from the menu.
            q.enqueue(input("Value: "))  # Read the value and add it to the queue.
        elif ch == "2":  # Select the dequeue operation from the menu.
            q.dequeue()  # Remove the first item from the queue.
        elif ch == "3":  # Run the menu operation selected by option 3.
            print("Front:", q.data[q.front] if q.count else "Empty")  # Show the next removable item without changing the structure.
        elif ch == "4":  # Select the display operation from the menu.
            q.display()  # Show the stored values in order.
        elif ch == "5":  # Select the exit option to leave this menu.
            break  # Exit the current loop.
        else:  # Handle a menu choice that was not recognized.
            print("Invalid choice")  # Inform the user that the supplied input is invalid.

# SAMPLE OUTPUT (executed with the inputs shown):
# Capacity: 3
# 1.Enqueue 2.Dequeue 3.Peek 4.Display 5.Exit
# Choice: 1
# Value: A
# 1.Enqueue 2.Dequeue 3.Peek 4.Display 5.Exit
# Choice: 1
# Value: B
# 1.Enqueue 2.Dequeue 3.Peek 4.Display 5.Exit
# Choice: 1
# Value: C
# 1.Enqueue 2.Dequeue 3.Peek 4.Display 5.Exit
# Choice: 2
# Removed: A
# 1.Enqueue 2.Dequeue 3.Peek 4.Display 5.Exit
# Choice: 1
# Value: D
# 1.Enqueue 2.Dequeue 3.Peek 4.Display 5.Exit
# Choice: 4
# Queue: ['B', 'C', 'D']
# 1.Enqueue 2.Dequeue 3.Peek 4.Display 5.Exit
# Choice: 5


# ========================================================================================
# PRACTICAL 29 | A10 Q03 | Priority Queue
# Question: Implement a priority queue.
# ----------------------------------------------------------------------------------------

def practical_29():  # Define the function for this practical.
    import heapq  # Import Python's min-heap operations for the priority queue.

    queue = []  # Create an empty list to store items.
    sequence = 0  # Start a sequence counter to preserve insertion order for equal priorities.
    while True:  # Repeat until an explicit break or return stops the loop.
        print("1.Insert 2.Remove 3.Display 4.Exit")  # Display the numbered choices for the user.
        ch = input("Choice: ")  # Read choice from the user.
        if ch == "1":  # Run the menu operation selected by option 1.
            priority = int(input("Priority (smaller is higher): "))  # Read priority (smaller is higher) as an integer.
            value = input("Value: ")  # Read value from the user.
            heapq.heappush(queue, (priority, sequence, value))  # Push a priority record into the min-heap; sequence breaks ties.
            sequence += 1  # Advance the tie-breaking insertion counter.
        elif ch == "2":  # Run the menu operation selected by option 2.
            if queue:  # Check whether at least one priority item is available.
                priority, _, value = heapq.heappop(queue)  # Remove the highest-priority item (smallest priority number).
                print("Removed:", value, "(priority", priority, ")")  # Display the removed value and its priority.
            else:  # Run this alternative when the preceding condition does not hold.
                print("Queue is empty")  # Display queue is empty.
        elif ch == "3":  # Run the menu operation selected by option 3.
            items = sorted(queue)  # Sort heap records for display without changing the heap.
            print("Queue:", [(p, v) for p, _, v in items])  # Display priority and value for each sorted record, hiding the sequence number.
        elif ch == "4":  # Select the exit option to leave this menu.
            break  # Exit the current loop.
        else:  # Handle a menu choice that was not recognized.
            print("Invalid choice")  # Inform the user that the supplied input is invalid.

# SAMPLE OUTPUT (executed with the inputs shown):
# 1.Insert 2.Remove 3.Display 4.Exit
# Choice: 1
# Priority (smaller is higher): 2
# Value: TaskB
# 1.Insert 2.Remove 3.Display 4.Exit
# Choice: 1
# Priority (smaller is higher): 1
# Value: TaskA
# 1.Insert 2.Remove 3.Display 4.Exit
# Choice: 2
# Removed: TaskA (priority 1 )
# 1.Insert 2.Remove 3.Display 4.Exit
# Choice: 3
# Queue: [(2, 'TaskB')]
# 1.Insert 2.Remove 3.Display 4.Exit
# Choice: 4


# ========================================================================================
# PRACTICAL 30 | A11 Q01 | Matrix to List, BFS and DFS
# Question: Write a Python program that accepts a graph as an adjacency matrix and converts it to
#           an adjacency-list representation. Write a function to display the graph in
#           adjacency-list form and perform BFS and DFS traversal.
# ----------------------------------------------------------------------------------------

def practical_30():  # Define the function for this practical.
    from collections import deque  # Import deque for efficient FIFO queue operations.

    def matrix_to_list(matrix):  # Convert matrix rows into lists of neighboring vertices.
        return {i: [j for j, edge in enumerate(row) if edge == 1]  # Build a dictionary entry containing the neighbor indices for each vertex.
                for i, row in enumerate(matrix)}  # Repeat for every row of the adjacency matrix.

    def bfs(graph, start):  # Perform breadth-first traversal using a FIFO queue.
        visited, order = {start}, []  # Mark the start visited and prepare the BFS output list.
        queue = deque([start])  # Initialize the FIFO queue with the start vertex.
        while queue:  # Continue while vertices are waiting to be explored.
            node = queue.popleft()  # Remove the oldest waiting vertex for BFS.
            order.append(node)  # Record this vertex in traversal order.
            for nxt in graph[node]:  # Examine every neighbor of the current vertex.
                if nxt not in visited:  # Process only neighbors that have not been discovered.
                    visited.add(nxt)  # Mark the neighbor visited before adding it to the queue.
                    queue.append(nxt)  # Schedule the neighbor for later BFS processing.
        return order  # Return the vertices in the order they were visited.

    def dfs(graph, start):  # Perform depth-first traversal using a LIFO stack.
        visited, order, stack = set(), [], [start]  # Prepare an empty visited set and output, with start on the DFS stack.
        while stack:  # Continue while the stack has items to process.
            node = stack.pop()  # Remove the most recently added vertex for DFS.
            if node in visited:  # Skip vertices already processed to avoid cycles.
                continue  # Skip the remaining statements and start the next iteration.
            visited.add(node)  # Mark the current vertex as visited.
            order.append(node)  # Record this vertex in traversal order.
            stack.extend(reversed(graph[node]))  # Push neighbors in reverse order to visit the first listed neighbor next.
        return order  # Return the vertices in the order they were visited.

    def display_graph(graph):  # Print every vertex and its neighbors.
        print("Adjacency list:")  # Display adjacency list.
        for vertex, neighbors in graph.items():  # Visit each vertex with its list of neighbors.
            print(vertex, ":", neighbors)  # Display the vertex number and its neighbor list.

    n = int(input("Number of vertices: "))  # Read number of vertices as an integer.
    print("Enter matrix rows (space-separated 0/1):")  # Display enter matrix rows (space-separated 0/1).
    matrix = [list(map(int, input().split())) for _ in range(n)]  # Read n matrix rows and convert every entry to an integer.
    if any(len(row) != n or any(x not in (0, 1) for x in row)  # Check for a row with incorrect length or entries other than 0 and 1.
           for row in matrix):  # Apply the validation to every matrix row.
        print("Invalid adjacency matrix")  # Inform the user that the supplied input is invalid.
    else:  # Run this alternative when the preceding condition does not hold.
        graph = matrix_to_list(matrix)  # Convert the matrix into a dictionary of neighbor lists.
        display_graph(graph)  # Print all vertices and their neighbors.
        start = int(input("Starting vertex: "))  # Read starting vertex as an integer.
        if 0 <= start < n:  # Validate the starting vertex before traversal.
            print("BFS:", bfs(graph, start))  # Run breadth-first traversal and display the visit order.
            print("DFS:", dfs(graph, start))  # Run depth-first traversal and display the visit order.
        else:  # Run this alternative when the preceding condition does not hold.
            print("Invalid start vertex")  # Inform the user that the supplied input is invalid.

# SAMPLE OUTPUT (executed with the inputs shown):
# Number of vertices: 3
# Enter matrix rows (space-separated 0/1):
# 0 1 1
# 1 0 0
# 1 0 0
# Adjacency list:
# 0 : [1, 2]
# 1 : [0]
# 2 : [0]
# Starting vertex: 0
# BFS: [0, 1, 2]
# DFS: [0, 1, 2]


# ========================================================================================
# PRACTICAL 31 | A11 Q02 | Directed Graph: Matrix, Degrees, BFS and DFS
# Question: Write a Python program that accepts the vertices and edges for a graph and stores it
#           as an adjacency matrix. Implement functions to print indegree, outdegree, display the
#           adjacency matrix, and perform BFS and DFS traversal.
# ----------------------------------------------------------------------------------------

def practical_31():  # Define the function for this practical.
    from collections import deque  # Import deque for efficient FIFO queue operations.

    def bfs(graph, start):  # Perform breadth-first traversal using a FIFO queue.
        queue, seen, order = deque([start]), {start}, []  # Initialize the BFS queue, visited set and traversal result.
        while queue:  # Continue while vertices are waiting to be explored.
            v = queue.popleft()  # Remove the oldest waiting vertex for BFS.
            order.append(v)  # Record the current vertex in traversal order.
            for w in graph[v]:  # Examine all neighbors of the current vertex.
                if w not in seen:  # Check that this neighbor has not been discovered.
                    seen.add(w)  # Mark the neighbor before queuing it.
                    queue.append(w)  # Add the discovered neighbor to the BFS queue.
        return order  # Return the vertices in the order they were visited.

    def dfs(graph, start):  # Perform depth-first traversal using a LIFO stack.
        stack, seen, order = [start], set(), []  # Initialize the DFS stack, visited set and traversal result.
        while stack:  # Continue while the stack has items to process.
            v = stack.pop()  # Pop the most recently added vertex for DFS.
            if v in seen:  # Skip a vertex that has already been visited.
                continue  # Skip the remaining statements and start the next iteration.
            seen.add(v)  # Mark the vertex as visited.
            order.append(v)  # Record the current vertex in traversal order.
            stack.extend(reversed(graph[v]))  # Push neighbors in reverse order for the intended DFS visit order.
        return order  # Return the vertices in the order they were visited.

    n = int(input("Number of vertices: "))  # Read number of vertices as an integer.
    e = int(input("Number of directed edges: "))  # Read number of directed edges as an integer.
    matrix = [[0] * n for _ in range(n)]  # Create an n by n matrix initially containing no edges.
    for _ in range(e):  # Read one directed edge per iteration.
        u, v = map(int, input("Edge u v: ").split())  # Read the source and destination vertex indices for a directed edge.
        if 0 <= u < n and 0 <= v < n:  # Ensure both endpoints are valid vertex indices.
            matrix[u][v] = 1  # Record a directed edge from vertex u to vertex v.
        else:  # Run this alternative when the preceding condition does not hold.
            print("Ignoring invalid edge")  # Inform the user that the supplied input is invalid.
    def display_matrix(matrix):  # Print the graph adjacency matrix.
        print("Adjacency matrix:")  # Display adjacency matrix.
        for row in matrix:  # Process every row of the adjacency matrix.
            print(row)  # Display one row of the adjacency matrix.

    def print_degrees(matrix):  # Calculate and show incoming and outgoing edge counts.
        n = len(matrix)  # Get the number of vertices from the matrix size.
        for v in range(n):  # Calculate degree counts for each vertex.
            indegree = sum(matrix[u][v] for u in range(n))  # Sum column v to count incoming edges.
            outdegree = sum(matrix[v])  # Sum row v to count outgoing edges.
            print(f"Vertex {v}: in={indegree}, out={outdegree}")  # Display incoming and outgoing edge counts for this vertex.

    display_matrix(matrix)  # Print the adjacency matrix row by row.
    print_degrees(matrix)  # Print the indegree and outdegree of each vertex.
    graph = {i: [j for j in range(n) if matrix[i][j]] for i in range(n)}  # Build each vertex's neighbor list from its matrix row.
    start = int(input("Starting vertex: "))  # Read starting vertex as an integer.
    if 0 <= start < n:  # Validate the starting vertex before traversal.
        print("BFS:", bfs(graph, start))  # Run breadth-first traversal and display the visit order.
        print("DFS:", dfs(graph, start))  # Run depth-first traversal and display the visit order.
    else:  # Run this alternative when the preceding condition does not hold.
        print("Invalid start vertex")  # Inform the user that the supplied input is invalid.

# SAMPLE OUTPUT (executed with the inputs shown):
# Number of vertices: 4
# Number of directed edges: 4
# Edge u v: 0 1
# Edge u v: 0 2
# Edge u v: 1 3
# Edge u v: 2 3
# Adjacency matrix:
# [0, 1, 1, 0]
# [0, 0, 0, 1]
# [0, 0, 0, 1]
# [0, 0, 0, 0]
# Vertex 0: in=0, out=2
# Vertex 1: in=1, out=1
# Vertex 2: in=1, out=1
# Vertex 3: in=2, out=0
# Starting vertex: 0
# BFS: [0, 1, 2, 3]
# DFS: [0, 1, 3, 2]


# ========================================================================================
# PRACTICAL 32 | A11 Q03 | Adjacency Matrix to Adjacency List
# Question: Write a Python program that accepts a graph as an adjacency matrix and converts it to
#           adjacency-list representation. Write a function to display the graph in adjacency-list
#           form.
# ----------------------------------------------------------------------------------------

def practical_32():  # Define the function for this practical.
    def to_adjacency_list(matrix):  # Convert an adjacency matrix to adjacency lists.
        graph = {}  # Create an empty dictionary for key-value entries.
        for i, row in enumerate(matrix):  # Visit each vertex index and its adjacency-matrix row.
            graph[i] = [j for j, edge in enumerate(row) if edge == 1]  # Collect the column indices that contain an edge for vertex i.
        return graph  # Return the completed adjacency-list representation.

    def display(graph):  # Show the current data structure contents.
        print("Adjacency list:")  # Display adjacency list.
        for vertex, neighbors in graph.items():  # Visit each vertex with its list of neighbors.
            print(vertex, ":", neighbors)  # Display the vertex number and its neighbor list.

    n = int(input("Number of vertices: "))  # Read number of vertices as an integer.
    print("Enter adjacency matrix rows:")  # Display enter adjacency matrix rows.
    matrix = [list(map(int, input().split())) for _ in range(n)]  # Read n matrix rows and convert every entry to an integer.
    if any(len(row) != n or any(x not in (0, 1) for x in row)  # Check for a row with incorrect length or entries other than 0 and 1.
           for row in matrix):  # Apply the validation to every matrix row.
        print("Invalid adjacency matrix")  # Inform the user that the supplied input is invalid.
    else:  # Run this alternative when the preceding condition does not hold.
        display(to_adjacency_list(matrix))  # Convert the matrix to an adjacency list and print it.

# SAMPLE OUTPUT (executed with the inputs shown):
# Number of vertices: 3
# Enter adjacency matrix rows:
# 0 1 1
# 1 0 0
# 1 0 0
# Adjacency list:
# 0 : [1, 2]
# 1 : [0]
# 2 : [0]


# ========================================================================================
# PRACTICAL 33 | A11 Q04 | Check Whether a Graph is Undirected
# Question: Write a Python program that accepts a graph as an adjacency matrix and checks whether
#           the graph is undirected. The matrix for an undirected graph is symmetric.
# ----------------------------------------------------------------------------------------

def practical_33():  # Define the function for this practical.
    n = int(input("Number of vertices: "))  # Read number of vertices as an integer.
    print("Enter adjacency matrix rows:")  # Display enter adjacency matrix rows.
    matrix = [list(map(int, input().split())) for _ in range(n)]  # Read n matrix rows and convert every entry to an integer.
    if any(len(row) != n or any(x not in (0, 1) for x in row)  # Check for a row with incorrect length or entries other than 0 and 1.
           for row in matrix):  # Apply the validation to every matrix row.
        print("Invalid adjacency matrix")  # Inform the user that the supplied input is invalid.
    else:  # Run this alternative when the preceding condition does not hold.
        symmetric = all(matrix[i][j] == matrix[j][i]  # Check that each matrix entry equals its transposed entry.
                        for i in range(n) for j in range(i + 1, n))  # Compare all pairs above the diagonal with their reversed entries.
        if symmetric:  # Check whether every edge has a matching reverse edge.
            print("The graph is undirected (symmetric matrix).")  # Report that the matrix is symmetric and the graph is undirected.
        else:  # Handle a nonsymmetric matrix.
            print("The graph is directed (matrix is not symmetric).")  # Report that at least one edge has no matching reverse edge.

# SAMPLE OUTPUT (executed with the inputs shown):
# Number of vertices: 3
# Enter adjacency matrix rows:
# 0 1 1
# 1 0 0
# 1 0 0
# The graph is undirected (symmetric matrix).


# ========================================================================================
# PRACTICAL SELECTOR (runs only the chosen program)

def main():  # Choose and run one practical from the command line or menu.
    import sys  # Import sys to read command-line arguments.
    programs = {  # Create a mapping from each practical number to its title and function.
        1: ('Bubble Sort - Integers', practical_01),  # Map this practical number to its topic and callable function.
        2: ('Bubble Sort - Employee Names', practical_02),  # Map this practical number to its topic and callable function.
        3: ('Insertion Sort - Integers', practical_03),  # Map this practical number to its topic and callable function.
        4: ('Insertion Sort - Student Names', practical_04),  # Map this practical number to its topic and callable function.
        5: ('Merge Sort - Integers', practical_05),  # Map this practical number to its topic and callable function.
        6: ('Quick Sort - Integers', practical_06),  # Map this practical number to its topic and callable function.
        7: ('Heap Sort - Integers', practical_07),  # Map this practical number to its topic and callable function.
        8: ('Linear Search', practical_08),  # Map this practical number to its topic and callable function.
        9: ('Bubble Sort followed by Binary Search', practical_09),  # Map this practical number to its topic and callable function.
        10: ('City Name and STD Code - File Search', practical_10),  # Map this practical number to its topic and callable function.
        11: ('Dynamic Singly Linked List - Basic Operations', practical_11),  # Map this practical number to its topic and callable function.
        12: ('Singly Linked List - Search and Reverse', practical_12),  # Map this practical number to its topic and callable function.
        13: ('Static Sorted Singly Linked List', practical_13),  # Map this practical number to its topic and callable function.
        14: ('Dynamic Doubly Linked List', practical_14),  # Map this practical number to its topic and callable function.
        15: ('Doubly Linked List - Insert and Display', practical_15),  # Map this practical number to its topic and callable function.
        16: ('Circular Doubly Linked List', practical_16),  # Map this practical number to its topic and callable function.
        17: ('Circular Singly Linked List', practical_17),  # Map this practical number to its topic and callable function.
        18: ('Merge Two Sorted Linked Lists', practical_18),  # Map this practical number to its topic and callable function.
        19: ('Addition of Two Polynomials', practical_19),  # Map this practical number to its topic and callable function.
        20: ('Multiplication of Two Polynomials', practical_20),  # Map this practical number to its topic and callable function.
        21: ('Binary Search Tree - Menu-Driven Operations', practical_21),  # Map this practical number to its topic and callable function.
        22: ('Count Leaf Nodes in a BST', practical_22),  # Map this practical number to its topic and callable function.
        23: ('Static and Dynamic Stacks', practical_23),  # Map this practical number to its topic and callable function.
        24: ('Reverse a String and Check Palindrome', practical_24),  # Map this practical number to its topic and callable function.
        25: ('Infix to Postfix Conversion', practical_25),  # Map this practical number to its topic and callable function.
        26: ('Evaluation of Postfix Expression', practical_26),  # Map this practical number to its topic and callable function.
        27: ('Static and Dynamic Linear Queues', practical_27),  # Map this practical number to its topic and callable function.
        28: ('Circular Queue', practical_28),  # Map this practical number to its topic and callable function.
        29: ('Priority Queue', practical_29),  # Map this practical number to its topic and callable function.
        30: ('Matrix to List, BFS and DFS', practical_30),  # Map this practical number to its topic and callable function.
        31: ('Directed Graph: Matrix, Degrees, BFS and DFS', practical_31),  # Map this practical number to its topic and callable function.
        32: ('Adjacency Matrix to Adjacency List', practical_32),  # Map this practical number to its topic and callable function.
        33: ('Check Whether a Graph is Undirected', practical_33),  # Map this practical number to its topic and callable function.
    }  # Finish the practical-number dictionary.
    if len(sys.argv) > 1:  # Check whether a practical number was passed on the command line.
        choice = sys.argv[1]  # Read the first command-line argument as the practical choice.
    else:  # Run this alternative when the preceding condition does not hold.
        print("DATA STRUCTURES USING PYTHON - SELECT A PRACTICAL")  # Display the requested message.
        for number, (title, _) in programs.items():  # Visit each practical number and title for the selection menu.
            print(f"{number:02d}. {title}")  # Display the practical number with two digits and its title.
        choice = input("Practical number (1-33, 0 to exit): ").strip()  # Read practical number (1-33, 0 to exit) from the user.
    if choice == "0":  # Exit when the user selects zero.
        return  # Finish this function without returning a value.
    try:  # Attempt the operation and handle expected errors below.
        number = int(choice)  # Convert the selected practical number to an integer.
        title, program = programs[number]  # Look up the title and function of the selected practical.
    except (ValueError, KeyError):  # Handle the specified error instead of stopping with a traceback.
        print("Invalid practical number. Choose 1 to 33.")  # Inform the user that the supplied input is invalid.
        return  # Finish this function without returning a value.
    print(f"\nPractical {number:02d}: {title}\n")  # Show the selected practical number and title before execution.
    program()  # Execute only the selected practical function.

if __name__ == "__main__":  # Run the menu only when this file is executed directly.
    main()  # Start the practical-selection program.
