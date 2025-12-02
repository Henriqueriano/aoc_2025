# for get the part two of the day one, remove the '#'
if __name__ == '__main__':
    display: int = 50
    password: int = 0
    with open('secret', 'r') as secret:
        for line in secret:
            current: str = line.strip()
            if 'L' in current:
                for i in range(int(current.replace('L', ''))):
                    display -= 1
                    if display == -1:
                        display = 99
#                    if display == 0:
#                        password += 1

            elif 'R' in current:
                for i in range(int(current.replace('R', ''))):
                    display += 1
                    if display == 100:
                        display = 0
#                        password += 1

            if display == 0:
                password += 1
    print(password)
