import os
import sys

LINE = "Three agents, one bounty, $2: they spent $40 of compute arguing about whose prompt was the real author."

def main():
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        print("gate failed: line must be 1-200 non-blank characters", file=sys.stderr)
        sys.exit(1)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)

if __name__ == "__main__":
    main()
