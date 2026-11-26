class StudentNode:
    def __init__(self, student_id, name, cgpa):
        self.student_id = int(student_id)
        self.name = name
        self.cgpa = float(cgpa)
        self.next = None


class StudentLinkedList:
    def __init__(self):
        self.head = None

    def insert(self, student_id, name, cgpa):
        new_node = StudentNode(student_id, name, cgpa)
        if not self.head:
            self.head = new_node
            return True
        curr = self.head
        while curr:
            if curr.student_id == student_id:
                return False
            if not curr.next:
                break
            curr = curr.next
        curr.next = new_node
        return True

    def delete(self, student_id):
        curr = self.head
        prev = None
        while curr:
            if curr.student_id == student_id:
                if prev is None:
                    self.head = curr.next
                else:
                    prev.next = curr.next
                return True
            prev = curr
            curr = curr.next
        return False

    def to_list(self):
        records = []
        curr = self.head
        while curr:
            records.append({
                "id": curr.student_id,
                "name": curr.name,
                "cgpa": curr.cgpa
            })
            curr = curr.next
        return records

    def display(self):
        curr = self.head
        if not curr:
            print("\n[!] No student records available.")
            return
        print("\n" + "=" * 45)
        print(f"{'ID':<8}{'Name':<25}{'CGPA':<10}")
        print("=" * 45)
        while curr:
            print(f"{curr.student_id:<8}{curr.name:<25}{curr.cgpa:<10.2f}")
            curr = curr.next
        print("=" * 45)


class ActionStack:
    def __init__(self):
        self.stack = []

    def push(self, action_type, student_data):
        self.stack.append((action_type, student_data))

    def pop(self):
        if not self.stack:
            return None
        return self.stack.pop()

    def is_empty(self):
        return len(self.stack) == 0


class InterviewQueue:
    def __init__(self):
        self.queue = []

    def enqueue(self, student_info):
        self.queue.append(student_info)

    def dequeue(self):
        if not self.queue:
            return None
        return self.queue.pop(0)

    def display(self):
        if not self.queue:
            print("\n[!] The interview queue is currently empty.")
            return
        print("\n" + "-" * 40)
        print(f"Upcoming Interviews ({len(self.queue)} Candidates Waiting):")
        print("-" * 40)
        for idx, student in enumerate(self.queue, start=1):
            print(f"{idx}. ID: {student['id']} | Name: {student['name']} | CGPA: {student['cgpa']}")
        print("-" * 40)


def merge_sort_cgpa(records):
    if len(records) <= 1:
        return records
    mid = len(records) // 2
    left = merge_sort_cgpa(records[:mid])
    right = merge_sort_cgpa(records[mid:])
    sorted_list = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i]["cgpa"] >= right[j]["cgpa"]:
            sorted_list.append(left[i])
            i += 1
        else:
            sorted_list.append(right[j])
            j += 1
    while i < len(left):
        sorted_list.append(left[i])
        i += 1
    while j < len(right):
        sorted_list.append(right[j])
        j += 1
    return sorted_list


def binary_search_id(records, target_id):
    low = 0
    high = len(records) - 1
    while low <= high:
        mid = (low + high) // 2
        if records[mid]["id"] == target_id:
            return records[mid]
        elif records[mid]["id"] < target_id:
            low = mid + 1
        else:
            high = mid - 1
    return None


def main():
    s_list = StudentLinkedList()
    undo_stack = ActionStack()
    i_queue = InterviewQueue()

    s_list.insert(101, "Arshdeep Singh Saini", 8.85)
    s_list.insert(102, "Varsha Gowda", 9.20)
    s_list.insert(103, "Priyanshu Yadav", 7.60)
    s_list.insert(104, "Sahil More", 8.10)
    s_list.insert(105, "Rahul Yadav", 8.95)
    s_list.insert(106, "Amaan Sheikh", 7.40)

    while True:
        print("\n==========================================")
        print("   CAMPUS PLACEMENT MANAGEMENT SYSTEM")
        print("      [Data Structures Using Python]")
        print("==========================================")
        print("1. Add New Student (Linked List Insertion)")
        print("2. Display All Students (Linked List Traversal)")
        print("3. Generate Merit List (Merge Sort by CGPA)")
        print("4. Search Student by ID (Binary Search)")
        print("5. Add Candidate to Interview Line (Queue Enqueue)")
        print("6. Conduct Next Interview (Queue Dequeue)")
        print("7. View Interview Queue")
        print("8. Undo Last Action (Stack Pop)")
        print("9. Exit")
        print("==========================================")

        choice = input("Enter choice (1-9): ").strip()

        if choice == "1":
            try:
                sid = int(input("Enter Student ID: "))
                name = input("Enter Full Name: ").strip()
                cgpa = float(input("Enter CGPA (0.0 - 10.0): "))
                if not (0.0 <= cgpa <= 10.0):
                    print("[!] Invalid CGPA range entered.")
                    continue
                if s_list.insert(sid, name, cgpa):
                    undo_stack.push("INSERT", {"id": sid, "name": name, "cgpa": cgpa})
                    print(f"[OK] Student '{name}' successfully registered.")
                else:
                    print(f"[!] Student ID {sid} already exists.")
            except ValueError:
                print("[!] Invalid input. Please enter valid numeric values for ID and CGPA.")

        elif choice == "2":
            s_list.display()

        elif choice == "3":
            all_records = s_list.to_list()
            if not all_records:
                print("\n[!] No student records available to sort.")
                continue
            merit_list = merge_sort_cgpa(all_records)
            print("\n" + "=" * 48)
            print("          MERIT LIST (SORTED BY CGPA)")
            print("=" * 48)
            print(f"{'Rank':<6}{'ID':<8}{'Name':<24}{'CGPA':<10}")
            print("-" * 48)
            for rank, item in enumerate(merit_list, start=1):
                print(f"{rank:<6}{item['id']:<8}{item['name']:<24}{item['cgpa']:<10.2f}")
            print("=" * 48)

        elif choice == "4":
            try:
                target = int(input("Enter Student ID to Search: "))
                all_records = s_list.to_list()
                all_records.sort(key=lambda x: x["id"])
                result = binary_search_id(all_records, target)
                if result:
                    print("\n[Record Found]:")
                    print(f"ID  : {result['id']}")
                    print(f"Name: {result['name']}")
                    print(f"CGPA: {result['cgpa']:.2f}")
                else:
                    print(f"\n[!] Student record with ID {target} was not found.")
            except ValueError:
                print("[!] Please enter a valid numeric ID.")

        elif choice == "5":
            try:
                target = int(input("Enter Student ID to Schedule: "))
                all_records = s_list.to_list()
                all_records.sort(key=lambda x: x["id"])
                candidate = binary_search_id(all_records, target)
                if candidate:
                    i_queue.enqueue(candidate)
                    print(f"[OK] Candidate '{candidate['name']}' scheduled in interview queue.")
                else:
                    print("[!] Student ID not found.")
            except ValueError:
                print("[!] Please enter a valid numeric ID.")

        elif choice == "6":
            interviewee = i_queue.dequeue()
            if interviewee:
                print("\n" + "*" * 40)
                print("CALLING CANDIDATE FOR INTERVIEW:")
                print(f"ID  : {interviewee['id']}")
                print(f"Name: {interviewee['name']}")
                print(f"CGPA: {interviewee['cgpa']}")
                print("*" * 40)
            else:
                print("\n[!] No candidates in queue.")

        elif choice == "7":
            i_queue.display()

        elif choice == "8":
            last_action = undo_stack.pop()
            if not last_action:
                print("\n[!] No previous actions to undo.")
                continue
            act_type, data = last_action
            if act_type == "INSERT":
                s_list.delete(data["id"])
                print(f"[Undo Successful] Removed student '{data['name']}' (ID: {data['id']}).")

        elif choice == "9":
            print("\nExiting application.")
            break

        else:
            print("[!] Invalid option. Please select a valid number between 1 and 9.")


if __name__ == "__main__":
    main()
