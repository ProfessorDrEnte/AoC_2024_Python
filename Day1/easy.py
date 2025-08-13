def main():
    with open('Day1/input.txt', 'r') as file:
        lines = file.readlines()
        x = []
        y = []
        for line in lines:
            parts = line.strip().split("   ")
            if len(parts) >= 2:
                x.append(parts[0])
                y.append(parts[1])
        answer = 0
        for i in x:
            num = 0
            for j in y:
                if i == j:
                    num += 1
            answer += (int(i) * num)

        print(answer)
            
 
if __name__ == "__main__":
    main()
