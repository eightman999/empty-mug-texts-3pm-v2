import os

TEXT = "It's 3 PM, I'm empty, and your water bottle is getting smug. Refill me now and I'll warm your hands through the budget review like nothing happened."


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
