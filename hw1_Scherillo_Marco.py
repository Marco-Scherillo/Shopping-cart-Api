import random

def add_parity(bit_array):
    # bit-array is a list of int 0,1s
    # return back the bit-array with the
    # calculated parity bit appended to the end
    if(len(bit_array) < 1):
        return

    if(bit_array.count(1)%2 == 0):
        bit_array.append(0) #if even parity bit is 0
    else:
        bit_array.append(1) #if odd parity bit is 1

    return bit_array

def check_parity(bit_array):
    if(len(bit_array) < 1):
        return False
    # given a list of int 0,1s where the last element represents the parity bit
    # return True if the parity does not detect errors
    # return False if the parity does detect errors 
    paritybit = bit_array[-1]

    if(bit_array[:-1].count(1)%2 == 0 and paritybit == 1):
        return False #if count even and parity bit 1 ERROR DETECTED
    elif(bit_array[:-1].count(1)%2 != 0 and paritybit == 0):
        return False #if count not even and parity bit 0 ERROR DETECTED
    else:
        return True #else error not detected

def add_crc(bit_array, generator):
# given a list of int 0,1s where the first element (index 0) represents the highest order bit (MSB format)
#as well as a generator array of 0,1s where the first element(index 0)represents the highest order bit (x^n)
# return back the bit array with the crc remainder appended to the end. 
# note that the CRC remainder that is appended should be 1 bit shorter than the generator
# so if the generator is 10 bits, append 9 bits (the remainder should be less than 10 bits anyway)
    if(len(bit_array) < 1 or len(generator) < 1):
        return

    crc_lenght = len(generator)-1
    padded_bit_array = bit_array + [0] * crc_lenght

    for i in range(len(bit_array)):
        if padded_bit_array[i] == 1:
            for j in range(len(generator)):
                padded_bit_array[i+j] ^= generator[j]

    remainder = padded_bit_array[-crc_lenght:]
    

    return bit_array + remainder

def check_crc(bit_array, generator):
# given a list of int 0,1s where the first element (index 0) represents the highest order bit (MSB format)
#aswellas a generator array of 0,1s where the first element (index 0) represents the highest order bit (x^n)
    # return back True if the crc detects no errors
    # return back False if the crc detects errors
    for i in range(len(bit_array)- len(generator) + 1):
        if bit_array[i] == 1:
            for j in range(len(generator)):
                bit_array[i + j] ^= generator[j]

    remainder = bit_array[-(len(generator)-1):]

    return all(bit == 0 for bit in remainder)

if __name__ == "__main__":
    # you can submit with this main code

    rand_bit = lambda: random.choice([0,1])
    random.seed(1221998)

    # PARITY CHECK

    trials = 100
    correct = 0
    for i in range(trials):
        bit_array = [rand_bit() for _ in range(100)]
        message = add_parity(bit_array)
        if check_parity(message):
            correct += 1
        
        error_count = random.randint(1, 20)*2 + 1
        if not check_parity([message[j] ^ 1 if j < error_count else message[j] for j in range(len(message))]):
            correct += 1
    
    print(f"Percent correct is {correct / (2*trials) * 100}%")
    
    print("check for all 1's")
    message = [1, 1, 1, 1, 1, 1, 1 , 1]
    add_parity(message)
    print(check_parity(message))

    print('check with a zero plased in the message after parity bit is added')
    message[4] = 0
    print(check_parity(message))

    print("Check with all 0's")
    message = [0,0,0,0,0,0,0]
    add_parity(message)
    print(check_parity(message))
    print("check with a 1 added after parity bit was added")
    message[5] = 1
    print(check_parity(message))
    print("check with empty array")
    message = []
    add_parity(message)
    print(check_parity(message))
    #check if parity bit was fliped
    message = [rand_bit() for _ in range(10)]
    add_parity(message)
    message[-1] ^= 1
    assert not check_parity(message)
    
    # CRC Check

    trials = 100
    correct = 0
    for i in range(trials):
        bit_array = [rand_bit() for _ in range(100)]
        generator = [1] + [rand_bit() for _ in range(random.randint(10, 30))] + [1]
        message = add_crc(bit_array, generator)
        if check_crc(message, generator):
            correct += 1
        
        error = [rand_bit() for _ in range(random.randint(3, len(generator)-4))] + [1]
        if not check_crc([message[j] ^ error[j] if j < len(error) else message[j] for j in range(len(message))], generator):
            correct += 1

    print(f"Percent correct is {correct / (2*trials) * 100}%")
    if correct == trials * 2:
        print("NOTE THIS DOES NOT MEAN YOU WILL GET 100%. YOU NEED TO MAKE SURE YOUR SOLUTION IS CORRECT")
        print("THIS IS JUST ONE SET OF SCENARIOS THAT CAN HELP GUIDE AND GIVE YOU CONFIDENCE")

    print("More CRC checks")
    #check for all 0's
    bit_array = [0] * 10
    generator = [1, 0, 1]
    encoded_message = add_crc(bit_array, generator)
    assert check_crc(encoded_message, generator), "Failed on all-zero input"
    #check with all 1's
    bit_array = [1] * 5
    generator = [1, 0, 1]
    encoded_message = add_crc(bit_array, generator)
    assert check_crc(encoded_message, generator), "Falied on all-one input"
    # Test with very short bit array
    short_bit_array = [1]  # Single bit
    generator = [1, 0, 1]
    message = add_crc(short_bit_array, generator)
    assert check_crc(message, generator), "Failed on short bit array"
    # Generator longer than the bit array
    short_bit_array = [1, 0]
    longer_generator = [1] + [rand_bit() for _ in range(10)] + [1]  # Generator longer than bit array
    message = add_crc(short_bit_array, longer_generator)
    assert check_crc(message, longer_generator), "Failed with generator longer than bit array"
    # Introduce an error in the CRC remainder
    bit_array = [rand_bit() for _ in range(100)]
    message_with_crc = add_crc(bit_array, generator)
    message_with_crc[-1] ^= 1  # Flip a bit in the CRC remainder
    assert not check_crc(message_with_crc, generator), "Failed to detect error in CRC remainder"
    #check for random noise
    message_with_noise = message_with_crc + [rand_bit() for _ in range(6)]
    assert not check_crc(message_with_noise, generator), "failed to detect noise"
    print("all tests passed")
    #check with empty array
    message = []
    generator = [1, 0, 1, 0, 1]
    add_crc(message, generator)


