import pdfplumber
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

base = r"E:/.DBD等离子体二氧化碳加氢转化/1 外文文献"
out_dir = r"D:\.cloude code\pdf_extraction_results"
os.makedirs(out_dir, exist_ok=True)

# Mapping of partial filenames to identify target files
target_patterns = [
    "Improvement of the activity of CO2 methanation",       # 1
    "Plasma-catalytic CO2 methanation over Ni supported",   # 2
    "boron nitride coating",                                 # 3
    "Insight into plasma-catalytic CO2 methanation",        # 4
    "Unlocking the Potential of CuTi3C2Tx",                # 5
    "carbon dioxide activation and carbon",                 # 6
    "Methanol steam reforming for hydrogen",                # 7
    "Atomic-scale CuOx",                                    # 8
    "Tandem catalysis for CO2 conversion",                  # 9
    "Design of catalysts for selective CO2",               # 10
    "Recent Developments on CO2 Hydrogenation",             # 11
    "Research progress and future prospects of chemical",   # 12
    "Research progress and the prospect of CO2",            # 13
    "Thermodynamic and economic analysis of direct",        # 14
    "Uniform silica-infused ZIF-67",                       # 15
    "Methanol synthesis from CO2 using Ni and Cu",          # 16
    "Plasma Assisted Synthesis of Methanol",                # 17
    "Mechanism-of-Methanol-Synthesis-on-Cu",               # 18
    "Cu,M-ZnO",                                             # 19
]

# Get all PDF files in the directory
all_files = [f for f in os.listdir(base) if f.lower().endswith('.pdf')]

# Match target files
matched = {}
for i, pat in enumerate(target_patterns, 1):
    found = [f for f in all_files if pat.lower().replace(' ', '') in f.lower().replace(' ', '')]
    if not found:
        # try without removing spaces
        found = [f for f in all_files if pat in f]
    if found:
        matched[i] = found[0]
        print(f"[{i:02d}/19] Matched: {found[0][:80]}")
    else:
        print(f"[{i:02d}/19] NOT FOUND for pattern: {pat}")

print(f"\nTotal matched: {len(matched)}")
print("-"*60)

for i in sorted(matched.keys()):
    fname = matched[i]
    path = os.path.join(base, fname)
    outpath = os.path.join(out_dir, f"{i:02d}.txt")
    info_path = os.path.join(out_dir, f"{i:02d}_info.txt")

    print(f"\n[{i:02d}/19] Processing: {fname[:70]}...")

    try:
        with pdfplumber.open(path) as pdf:
            total_pages = len(pdf.pages)
            print(f"  Pages: {total_pages}")
            all_text = []
            for j, page in enumerate(pdf.pages):
                text = page.extract_text()
                if text:
                    all_text.append(f"--- PAGE {j+1} ---\n{text}")

            full_text = "\n\n".join(all_text)

            with open(outpath, "w", encoding="utf-8-sig") as f:
                f.write(f"SOURCE: {fname}\n")
                f.write(f"TOTAL PAGES: {total_pages}\n")
                f.write(f"CHARS: {len(full_text)}\n")
                f.write("="*60 + "\n\n")
                f.write(full_text)

            with open(info_path, "w", encoding="utf-8-sig") as f:
                f.write(f"SOURCE: {fname}\n")
                f.write(f"TOTAL PAGES: {total_pages}\n")
                f.write(f"CHARS: {len(full_text)}\n")
                f.write("\n--- PREVIEW (first 3000 chars) ---\n")
                f.write(full_text[:3000])

            print(f"  Saved: {outpath} ({len(full_text)} chars)")
    except Exception as e:
        print(f"  ERROR: {e}")

print("\nAll done!")