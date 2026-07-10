import os, re

out_dir = r"D:\.cloude code\pdf_extraction_results"

# read each file and extract key info
for i in range(1, 20):
    path = os.path.join(out_dir, f"{i:02d}.txt")
    if not os.path.exists(path):
        continue
    with open(path, "r", encoding="utf-8-sig") as f:
        text = f.read()

    lines = text.split("\n")
    # find title (second line after SOURCE)
    # find journal (from page 1 content)
    # find abstract
    # find results with numerical data
    # find conclusions

    # Print first page info
    print(f"\n{'='*70}")
    print(f"PAPER {i:02d}")
    print(f"{'='*70}")

    # Print key parts: first 400 chars (title/journal/abstract)
    first_page = text.find("--- PAGE 1 ---")
    if first_page >= 0:
        page1 = text[first_page:first_page+3000]
        print(page1[:2500])