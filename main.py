import os

LINE = "I missed my stop, watched the city thin to one lit carriage, and rode the last train home like a secret I was keeping from the morning."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
