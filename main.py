import os
import sys

def main() -> None:
    """Write the honest excuse to entry.txt."""
    LINE = "I spent two hours centering a div that was already centered because the parent had a padding I forgot to check"
    content = LINE + "\n"
    
    if not (1 <= len(content) <= 280 and content.strip() and content.count(chr(10)) == 1):
        raise ValueError("Validation failed")
    
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(content)
    
    print("honest excuse shipped:", len(LINE), "chars")

if __name__ == "__main__":
    main()
