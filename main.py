import os

LINE = "He spots dreamy CGI in a blink and demands receipts for every prompt; I'd award five stars, but he'd ask for their source: 4/5 stars"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
