option = "1"

def get_ascii(char):       
    uppercase = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    lowercase = "abcdefghijklmnopqrstuvwxyz"
    numbers = "0123456789"

    for i in range(len(uppercase)):
        if char == uppercase[i]:
            return i + 65

    for i in range(len(lowercase)):
        if char == lowercase[i]:
            return i + 97

    for i in range(len(numbers)):
        if char == numbers[i]:
            return i + 48

    if char == " ":
        return 32

    return -1


def text_to_ascii(text):
    result = []
    for char in text:
        result.append(get_ascii(char))
    return result



def decimal_to_binary(num):
    if num == 0:
        return "0"

    binary = ""

    while num > 0:
        remainder = num % 2          
        binary = str(remainder) + binary  
        num = num // 2              

    return binary


def asc_bin(ascii_values):
    binary_list = []

    for num in ascii_values:
        if num != -1:
            binary_list.append(decimal_to_binary(num))
        else:
            binary_list.append("yoUre code is invalid")

    return binary_list


while option == "1":

    option = input("continue with program 1 exit 2:   ")

    if option == "2":
        break

    text = input("Enter text: ")

    ascii_values = text_to_ascii(text)
    print("ASCII:", ascii_values)

    binary_values = asc_bin(ascii_values)
    print("Binary:", ' '.join(binary_values))