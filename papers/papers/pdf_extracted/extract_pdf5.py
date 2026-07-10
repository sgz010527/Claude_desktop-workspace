import pdfplumber, os

# Force UTF-8
import sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

outdir = r'D:\.cloude code\pdf_extracted'

files = [
    r'E:\.DBD等离子体二氧化碳加氢转化\1 外文文献\Plasma-catalyzed CO2 hydrogenation to methanol- physical mixing of Co3O4,Al2O3 and hydrophobic polymer for enhanced methanol yield.pdf',
]

for f in files:
    basename = os.path.basename(f).replace('.pdf', '.txt')
    outpath = os.path.join(outdir, basename)
    print(f'Processing: {os.path.basename(f)}')
    try:
        with pdfplumber.open(f) as pdf:
            text = ''
            for page in pdf.pages[:25]:
                t = page.extract_text()
                if t:
                    text += t + '\n---PAGE BREAK---\n'
        with open(outpath, 'w', encoding='utf-8') as fout:
            fout.write(text)
        print(f'  Total pages: {len(pdf.pages)}, saved to {outpath}')
        print(f'  Length: {len(text)} chars')
    except Exception as e:
        print(f'  Error: {e}')
print('Done.')