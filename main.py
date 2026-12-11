ENTRY = "You never rise or set in my sky. You hang there — spinning, wobbling, lit — for four billion years. Blink first."

def main():
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
