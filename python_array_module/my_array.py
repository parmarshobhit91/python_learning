from array import array

# # TOFILE() AND FROMFILE() METHODS
# original_floats = array('d', [1.1, 2.2, 3.3])

# with open('floats.bin', 'wb') as f:
#     original_floats.tofile(f)

# imported_floats = array('d')
# with open('floats.bin', 'rb') as f:
#     imported_floats.fromfile(f, 3)

# print(imported_floats)


# # FROMLIST() AND TOLIST() METHODS
# int_array = array('i', [10, 20, 30])

# # adding list to array
# int_array.fromlist([11, 22, 33])
# print(int_array)

# # converting the whole array to an entire list
# new_list = int_array.tolist()
# print(new_list)


# # FROMUNICODE() AND TOUNICODE() METHODS
# char_array = array('u', "hello")

# # appending more text to it
# char_array.fromunicode(" user")
# print(char_array)

# # index()
# numbers = array('i', [10, 20, 30, 20, 20, 40, 60, 50])

# print(numbers.index(20))

# # for all indices (use custom logic)
# indices = [index for index, value in enumerate(numbers) if value == 20]
# print(indices)

# # insert(i,x) where i is the position and x is the new element we want to insert
# int_array = array('b', [10, 20, 30])

# int_array.insert(2, 44)
# print(int_array)

# int_array.insert(-1, 99)
# print(int_array)

# # pop(i) removes the item with the index i from the array and remove it. Also, if we did not pass any index
# # then it will remove the last element as the default index is -1
# int_array = array('b', [10, 20, 30, 40, 50, 60])

# element = int_array.pop(0)
# print("Popped element is : ", element)
# print(int_array)

# element = int_array.pop()
# print("Popped element is : ", element)
# print(int_array)

# # remove(x) removes the first occurrence of x from array
# int_array = array('b', [10, 20, 30, 10, 30, 60])
# int_array.remove(10)
# print(int_array)

# # reverse() flips the array backward in place
# numbers = array('i', [1, 2, 3, 4])

# numbers.reverse()
# print(numbers)  # Output: array('i', [4, 3, 2, 1])


# import array

# arr = array('i', [10, 20, 30, 10, 10])
# arr.append(45)
# new = [2323]
# arr.extend(new)
# print(arr)

# print(arr.count(10))
# arr.byteswap()
# print(arr)
# print(arr.buffer_info())
# print(arr.itemsize)
# print(arr.typecode)



# 1. Create a starting array of integers ('i')
# original_array = array('i', [1, 2, 3])

# # 2. Turn it into raw bytes (this looks like b'\x01\x00\x00\x00...')
# raw_bytes = original_array.tobytes()
# print(raw_bytes)

# # 3. Create a brand new, empty integer array
# new_array = array('i')

# # 4. Use frombytes() to read that raw data back into numbers
# new_array.frombytes(raw_bytes)

# print(new_array)  # Output: array('i', [1, 2, 3])

# chararry = array('u', 'hello \u2641')
# print(chararry)
