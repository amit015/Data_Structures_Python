import struct


class HomogeneousDynamicArray:
    """
    A contiguous, homogeneous, zero-pointer Dynamic Array built from scratch.
    Implements 2x growth factor and half-capacity shrinking
    using raw bytearray memory and struct packing.
    """

    def __init__(self, capacity: int, format_code: str):
      self.capacity = capacity
      self.format_code = format_code
      self.count_filled_elements = 0
      self.element_size = struct.calcsize(format_code)
      self.buffer_array = bytearray(self.capacity * self.element_size)

    def getElement(self, index: int):
        if index < 0 or index >= self.capacity:
            raise IndexError("Index out of bounds")
        start = index * self.element_size
        end = start + self.element_size
        return struct.unpack(self.format_code, self.buffer_array[start:end])[0]

    def setElement(self, index: int, value):
        if index < 0 or index >= self.capacity:
            raise IndexError("Index out of bounds")
        start = index * self.element_size
        end = start + self.element_size
        packed_value = struct.pack(self.format_code, value)
        self.buffer_array[start:end] = packed_value

    def append(self, value):
        if self.count_filled_elements == self.capacity:
                        # Double the capacity
                        new_capacity = 2 * self.capacity
                        new_buffer = bytearray(new_capacity * self.element_size)
                        new_buffer[:self.count_filled_elements * self.element_size] = self.buffer_array[:self.count_filled_elements * self.element_size]
                        self.buffer_array = new_buffer
                        self.capacity = new_capacity
        start = self.count_filled_elements * self.element_size
        end = start + self.element_size
        packed_value = struct.pack(self.format_code, value)
        self.buffer_array[start:end] = packed_value
        self.count_filled_elements += 1

    def pop(self):
        if self.count_filled_elements == 0:
            raise IndexError("Array is empty")

        if (self.count_filled_elements < self.capacity // 2 ) and self.capacity > 1:
            # Halve the capacity
            new_capacity = max(1, self.capacity // 2)
            new_buffer = bytearray(new_capacity * self.element_size)
            new_buffer[:self.count_filled_elements * self.element_size] = self.buffer_array[:self.count_filled_elements * self.element_size]
            self.buffer_array = new_buffer
            self.capacity = new_capacity
                          
        last_index = self.count_filled_elements - 1
        value = self.getElement(last_index)
        self.count_filled_elements -= 1
        return value

    def insert(self, index: int, value):
        if self.count_filled_elements >= self.capacity:
            raise OverflowError("Array is full")
        if index < 0 or index > self.count_filled_elements:
            raise IndexError("Index out of bounds")

        if self.count_filled_elements == self.capacity:
            # Double the capacity
            new_capacity = 2 * self.capacity
            new_buffer = bytearray(new_capacity * self.element_size)
            new_buffer[:self.count_filled_elements * self.element_size] = self.buffer_array[:self.count_filled_elements * self.element_size]
            self.buffer_array = new_buffer
            self.capacity = new_capacity

        # Shift elements to the right
        for i in range(self.count_filled_elements, index, -1):
            start = (i - 1) * self.element_size
            end = start + self.element_size
            next_start = i  * self.element_size
            next_end = next_start + self.element_size
            self.buffer_array[next_start:next_end] = self.buffer_array[start:end]

        # Insert the new value
        start = index * self.element_size
        end = start + self.element_size
        packed_value = struct.pack(self.format_code, value)
        self.buffer_array[start:end] = packed_value
        self.count_filled_elements += 1 

    def delete(self, index: int):
        if index < 0 or index >= self.count_filled_elements:
            raise IndexError("Index out of bounds")
        
        if (self.count_filled_elements < self.capacity // 2 ) and self.capacity > 1:
                    # Halve the capacity
                    new_capacity = max(1, self.capacity // 2)
                    new_buffer = bytearray(new_capacity * self.element_size)
                    new_buffer[:self.count_filled_elements * self.element_size] = self.buffer_array[:self.count_filled_elements * self.element_size]
                    self.buffer_array = new_buffer
                    self.capacity = new_capacity

        # Shift elements to the left
        for i in range(index, self.count_filled_elements - 1):
            start = (i + 1) * self.element_size
            end = start + self.element_size
            prev_start = i * self.element_size
            prev_end = prev_start + self.element_size
            self.buffer_array[prev_start:prev_end] = self.buffer_array[start:end]
        self.count_filled_elements -= 1

# --- 7. Traverse / Display - O(N) ---
    def display(self) -> None:
        output = "["
        i = 0
        while i < self.count_filled_elements:
            output += str(self.getElement(i))
            if i < self.count_filled_elements - 1:
                output += ", "
            i += 1
        output += "]"
        print(
            f"{output} | size={self.count_filled_elements}/{self.capacity} "
            f"| buffer_bytes={len(self.buffer_array)}B (raw '{self.format_code}')"
        )



arr = HomogeneousDynamicArray(capacity=4, format_code="q")

# Fill initial capacity (4 elements -> 0 reallocations)
for val in (10, 20, 30, 40):
    arr.append(val)
arr.display()  # [10, 20, 30, 40] | size=4/4 | buffer=32B

# 5th append triggers automatic resize: (5 + 0 + 6) & ~3 = 8 slots (64B)
arr.append(50)
arr.display()  # [10, 20, 30, 40, 50] | size=5/8 | buffer=64B

# Insert at index 1 shifts [20, 30, 40, 50] right
arr.insert(1, 15)
arr.display()  # [10, 15, 20, 30, 40, 50] | size=6/8 | buffer=64B


# Deleting items until size < capacity // 2 triggers automatic shrink
arr.pop()
arr.pop()
arr.pop()  # size drops to 3 (< 8 // 2) -> shrinks capacity back down
arr.display()  # [30, 40, 50] | size=3/4 | buffer=32B