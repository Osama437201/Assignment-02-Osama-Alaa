def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    # الطول من 2 إلى 6
    if not 2 <= len(s) <= 6:
        return False

    # حروف وأرقام فقط (من غير مسافات أو علامات ترقيم)
    if not s.isalnum():
        return False

    # لازم يبدأ بحرفين
    if not s[:2].isalpha():
        return False

    # الأرقام في الآخر بس
    for i, c in enumerate(s):
        if c.isdigit():
            # أول رقم مينفعش يكون 0
            if c == "0":
                return False
            # كل اللي بعده لازم يكون أرقام
            if not s[i:].isdigit():
                return False
            break

    return True


if __name__ == "__main__":
    main()
