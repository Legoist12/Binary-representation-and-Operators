def convert_num_to_binary(num: int, bits: int) -> str:
    num_in_binary = in_binary(num)
    if len(num_in_binary) > bits:
        print(f"\'num\' in binary is too big (expected {bits} bits but got {len(num_in_binary)})")
        return ""
    return num_in_binary.zfill(bits)


def in_binary(num: int) -> str:
    return bin(num)


def twos_complement(num: str) -> str:
    if num == "":
        return ""
    return add_one_binary(''.join(['0' if i == '1' else '1' for i in num]))


def add_one_binary(num: str) -> str:
    num_in_decimal = int(num, 2)
    num_in_decimal += 1
    return in_binary(num_in_decimal)


def main() -> None:
    n: int = int(input("Enter the positive decimal number to convert to binary representation: "))
    bits: int = int(input("Enter the number of expected bits of the binary representation: "))

    if n >= 0:
        negative_num_in_binary: str = twos_complement(convert_num_to_binary(n, bits))
        if negative_num_in_binary != "":
            print(f"The negative number in binary: {negative_num_in_binary[2:]}")
        else:
            print("Incorrect input :/, not enough bits, try again wth more bits.")
    else:
        print("Incorrect input :/, the decimal number must be non-negative.")


if __name__ == '__main__':
    main()
