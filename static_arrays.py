import struct


class HomogeneousStaticArray:
    """
    A strictly fixed-capacity, homogeneous, contiguous static array.
    Stores raw unboxed bytes in a single contiguous buffer (zero object pointers).
    
    Supported format codes (from Python's struct module):
      'i' -> 32-bit signed integer (4 bytes)
      'q' -> 64-bit signed integer (8 bytes)
      'f' -> 32-bit float (4 bytes)
      'd' -> 64-bit float / double (8 bytes)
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
        if self.count_filled_elements >= self.capacity:
            raise OverflowError("Array is full")
        start = self.count_filled_elements * self.element_size
        end = start + self.element_size
        packed_value = struct.pack(self.format_code, value)
        self.buffer_array[start:end] = packed_value
        self.count_filled_elements += 1

    def pop(self):
        if self.count_filled_elements == 0:
            raise IndexError("Array is empty")
        last_index = self.count_filled_elements - 1
        value = self.getElement(last_index)
        self.count_filled_elements -= 1
        return value

    def insert(self, index: int, value):
        if self.count_filled_elements >= self.capacity:
            raise OverflowError("Array is full")
        if index < 0 or index > self.count_filled_elements:
            raise IndexError("Index out of bounds")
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



if __name__ == "__main__":
    # Fixed capacity of 5 signed 64-bit integers -> exact 40-byte contiguous block
    arr = HomogeneousStaticArray(capacity=5, format_code="q")

    arr.append(100)
    arr.append(200)
    arr.append(400)
    arr.display()  # [100, 200, 400] | size=3/5 | buffer_bytes=40B (raw 'q')

    arr.insert(2, 300)
    arr.display()  # [100, 200, 300, 400] | size=4/5 | buffer_bytes=40B (raw 'q')

    arr.delete(1)
    arr.display()  # [100, 300, 400] | size=3/5 | buffer_bytes=40B (raw 'q')

    arr.pop();
    arr.display()  # [100, 300] | size=2/5 | buffer_bytes=16B (raw 'q')

    # Enforces strict homogeneity:
    # arr.append("hello")  -> Raises TypeError immediately
    # arr.append(3.14)     -> Raises TypeError immediately