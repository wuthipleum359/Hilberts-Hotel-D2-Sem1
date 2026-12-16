#pip install psutil
import psutil
import os
import time

def show_memory():
    process = psutil.Process(os.getpid())
    mem_info = process.memory_info()
    print(f"[Memory] RSS: {mem_info.rss / (1024 ** 2):.2f} MB | VMS: {mem_info.vms / (1024 ** 2):.2f} MB")

class AVLNode:
    def __init__(self, data, left = None, right = None):
        self.data = data
        self.left = None if left == None else left
        self.right = None if right == None else right
        self.height = self.setHeight()
        
    def setHeight(self):
        a = self.getHeight(self.left)
        b = self.getHeight(self.right)
        self.height = 1 + max(a,b)
        return self.height
    
    def getHeight(self,node):
        return -1 if node == None else node.height
    
    def balanceValue(self):
        return self.getHeight(self.left) - self.getHeight(self.right)
    

class AVLTree:
    def __init__(self):
        self.root = None

    def add(self, data):
        root = self._add(self.root, data)
        if root:
            self.root = root
            return True
        else:
            return False

    def _add(self, root, data):
        if root == None:
            return AVLNode(data)
        else:
            if root.data.number == data.number:
                print(f'false {data.number}')
                return False
            if data.number < root.data.number:
                root.left = self._add(root.left, data)
            else:
                root.right = self._add(root.right, data)
            root = self.rebalance(root)
            return root

    def leftRotate(self, node):
        temp = node.left
        node.left = temp.right
        temp.right = node
        node.setHeight()
        temp.setHeight()
        return temp

    def rightRotate(self, node):
        temp = node.right
        node.right = temp.left
        temp.left = node
        node.setHeight()
        temp.setHeight()
        return temp

    def rebalance(self, node):
        if node == None:
            return node
        node.setHeight()
        balance = node.balanceValue()
        if balance == 2:
            if node.left.balanceValue() == -1:
                node.left = self.rightRotate(node.left)
            node = self.leftRotate(node)
        elif balance == -2:
            if node.right.balanceValue() == 1:
                node.right = self.leftRotate(node.right)
            node = self.rightRotate(node)
        node.setHeight()
        return node
    
    def find_node(self,root, data):
        if root == None:
            return None
        if data < root.data.number:
            return self.find_node(root.left, data)
        elif data > root.data.number:
            return self.find_node(root.right, data)
        else:
            return root.data

    def getMin(self, node):
        current = node
        while current.left is not None:
            current = current.left
        return current
        
    def delete(self, root, number):
        deleted = False
        if root is None:
            return root, False
        if number < root.data.number:
            root.left, deleted = self.delete(root.left, number)
        elif number > root.data.number:
            root.right, deleted = self.delete(root.right, number)
        else:
            deleted = True
            if root.left is None:
                return root.right, deleted
            elif root.right is None:
                return root.left, deleted
            
            temp = self.getMin(root.right)
            root.data = temp.data
            root.right, _ = self.delete(root.right, temp.data.number)

        if not deleted:
            return root, False
        root = self.rebalance(root)
        return root, deleted

class Room:
    def __init__(self, channel_id, seat_id):
        self.channel_id = channel_id
        self.seat_id = seat_id
        if channel_id != 0:
            self.number = self.create_number()
        else:
            self.number = None

    def create_number(self, number = None):
        if number:
            self.number = number
            return self
        else:
            a = self.channel_id
            b = self.seat_id
            room_number = int(0.5 * (a + b) * (a + b + 1) + b) * 2-1
            return room_number
    
    def __str__(self):
        return f'Room Number: {self.number:,} / Guest info = Channel ID : {self.channel_id} | ID : {self.seat_id}'

class Hotel:
    def __init__(self, size):
        self.size = int(size)
        self.table = self.create_table()
        self.count = 0

    def create_table(self):
        table_list = []
        for i in range(self.size):
            table_list.append(None)
        return table_list
    
    def rehashing(self):
        old_data = [room for room in self.table if room is not None]
        self.table = self.create_table()
        for avl in old_data:
            index = self.hashing(avl.root.data.number)
            if self.table[index] is None:
                self.table[index] = avl

    def hashing(self, data):
        return data % self.size
    
    def add_to_table(self, data):
        index = self.hashing(data.number)
        if self.table[index] is None:
            avl = AVLTree()
            avl.add(data)
            self.table[index] = avl
            self.count += 1
            return True
        else:
            if self.table[index].add(data):
                self.count += 1
                return True
            else:
                return False

    def add_room(self, room_number):
        room = Room(0, self.count).create_number(room_number)
        if self.add_to_table(room):
            return True
        else:
            return False

    def create_new_room_number(self):
        all_rooms = []
        for avl in self.table:
            if avl is not None:
                self._collect_rooms(avl.root, all_rooms)
        amount = 0
        for room in all_rooms:
            if room.channel_id != 0:
                room.channel_id = 0
            room.number = room.number*2
            room.seat_id = amount
            amount += 1
        self.rehashing()

    def find_prime(self, num):
        def is_prime(n):
            if n < 2: return False
            for i in range(2, int(n**0.5) + 1):
                if n % i == 0:
                    return False
            return True

        while not is_prime(num):
            num += 1
        return num
        
    def _collect_rooms(self, node, rooms_list):
        if node is None:
            return
        self._collect_rooms(node.left, rooms_list)
        rooms_list.append(node.data)
        self._collect_rooms(node.right, rooms_list)

    def sort(self):
        all_room = []
        for avl in self.table:
            if avl is not None:
                self._collect_rooms(avl.root, all_room)

        def merge_sort(data):
            if len(data) <= 1:
                return data
            
            mid = len(data) // 2
            left_half = merge_sort(data[:mid])
            right_half = merge_sort(data[mid:])
            
            return merge(left_half, right_half)

        def merge(left, right):
            result = []
            i, j = 0, 0
            while i < len(left) and j < len(right):
                if left[i].number < right[j].number:
                    result.append(left[i])
                    i += 1
                else:
                    result.append(right[j])
                    j += 1
            result.extend(left[i:])
            result.extend(right[j:])
            return result

        sorted_rooms = merge_sort(all_room)

        with open("sorted_rooms.csv", "w", encoding='utf-8') as f:
            f.write("Room_No,Channel_id,Seat_id\n")
            for room in sorted_rooms:
                csv_line = f"{room.number},{room.channel_id},{room.seat_id}\n"
                f.write(csv_line)

    def search_room(self, room_number):
        index = self.hashing(room_number)
        if self.table[index] is None:
            return f'No Room Number: {room_number}'
        result = self.table[index].find_node(self.table[index].root, room_number)
        if result:
            return result
        else:
            return f'No Room Number: {room_number}'
        
    def delete_room(self, room_number):
        index = self.hashing(room_number)
        
        if self.table[index] is None:
            return False

        new_root, was_deleted = self.table[index].delete(self.table[index].root, room_number)
        
        if was_deleted:
            self.table[index].root = new_root
            if self.table[index].root is None:
                self.table[index] = None   
            self.count -= 1
            return True
        else:
            return False
    
    def _visit_and_write_nodes(self, node, file_handle):
        if node is None:
            return
        
        self._visit_and_write_nodes(node.left, file_handle)
        
        room = node.data
        csv_line = f"{room.number},{room.channel_id},{room.seat_id}\n"
        file_handle.write(csv_line)
        
        self._visit_and_write_nodes(node.right, file_handle)

    def export_rooms_to_csv(self, filename="rooms.csv"):

        with open(filename, "w", encoding='utf-8') as f:
            f.write("Room_No,Channel_id,Seat_id\n")
            for avl in self.table:
                if avl is not None:
                    self._visit_and_write_nodes(avl.root, f)
                    
hotel = Hotel(500009)

while True:
    data = [i for i in input("Input H to show command.\nEnter Input: ").split()]

    start_time = time.perf_counter()

    if data[0] == 'H':
        print("'A (channel amount) (guest amount)' --> To Add Guest to the room. [Ex. A 5 1,2,3,4,5] or [Ex. A 5 5]")
        print("'AR (room number)' --> To Add room. [Ex. AR 123]")
        print("'SE (room number)' --> To Search room. [Ex. SE 123]")
        print("'D (room number)' --> To Delete room. [Ex. D 123]")
        print("'SO' --> To Sort room and write to sorted_rooms.csv. [Ex. SO]")
        print("'W' --> To Write current hotel data to rooms.csv. [Ex. W]") # <-- ADDED
        print("'END' --> To END program. [Ex. END]")

    if data[0] == 'A':
        total_ch = int(data[1])
        guest_amount = data[2].split(',')
        hotel.create_new_room_number()
        if len(guest_amount) == 1:
            for i in range(total_ch):
                for j in range(int(guest_amount[0])):
                    hotel.add_to_table(Room(i+1, j))
        else:
            for i in range(total_ch):
                for j in range(int(guest_amount[i])):
                    hotel.add_to_table(Room(i+1, j))
        print("Add Guest")
        
    elif data[0] == 'AR':
        if hotel.add_room(int(data[1])):
            print(f"Add Room {int(data[1])} success.")
        else:
            print(f"Can't add!!. Already have a Room number: {int(data[1])}")

    elif data[0] == 'SE':
        room = hotel.search_room(int(data[1]))
        print(f'Search Result : {room}')

    elif data[0] == 'D':
        if hotel.delete_room(int(data[1])):
            print(f'Delete Room Number: {int(data[1])} success.')
        else:
            print(f'No Room Number: {int(data[1])}')

    elif data[0] == 'SO':
        hotel.sort()
        print('Sort Complete')
        
    elif data[0] == 'W':
        hotel.export_rooms_to_csv()
        print(f"Data has been written to rooms.csv")

    elif data[0] == 'AM':
        print(f'Total: {hotel.count:,}')

    elif data[0] == 'END':
        print(f'End Program')
        break
    
    end_time = time.perf_counter()
    print(f"Total Runtime: {end_time - start_time:.6f} sec")
    show_memory()
    print('----------------------------------------')