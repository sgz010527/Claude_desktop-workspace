import re
import numpy as np
import openpyxl
from openpyxl.styles import Font, Alignment, Border, Side, PatternFill

base = "D:/Materials Studio Projects/CASTEP_In2O3Ag_Files/Documents/CASTEP_In2O3Ag/05_TS_CO_O/CO2_initial-TS-f3 CASTEP TSSearch/CO2_initial-TS-f3 DMol3 Energy"
car_file = f"{base}/CO2_initial-TS-f3.car"
output_file = "D:/.cloude code/tasks/05_DMol3虚频提取/DMol3虚频原子坐标与本征位移矢量.xlsx"

# Lattice vectors (from CASTEP phonon file, Cartesian)
# Hexagonal cell: a=11.2277, b=11.2277, c=26.0798, alpha=90, beta=90, gamma=120
# CASTEP convention:
lat = np.array([
    [9.723473, -5.613850, 0.000000],
    [0.000000, 11.227700, 0.000000],
    [0.000000, 0.000000, 26.079800]
])

# ---- 1. Read car file for atomic coordinates ----
atoms = []
with open(car_file, 'r') as f:
    for line in f:
        match = re.match(r'^([A-Z][a-z]*\d+)\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)', line)
        if match:
            label = match.group(1)
            elem = re.match(r'^([A-Z][a-z]*)', label).group(1)
            atoms.append({
                'label': label, 'element': elem,
                'x': float(match.group(2)), 'y': float(match.group(3)), 'z': float(match.group(4))
            })

N = len(atoms)
print(f"Total atoms: {N}")

# ---- 2. Read each .xtd file for imaginary frequency modes ----
mode_files = {
    -334: f"{base}/CO2_initial-TS-f3 - Mode -334.xtd",
    -139: f"{base}/CO2_initial-TS-f3 - Mode -139.xtd",
    -55:  f"{base}/CO2_initial-TS-f3 - Mode -55.xtd",
    -46:  f"{base}/CO2_initial-TS-f3 - Mode -46.xtd",
    -30:  f"{base}/CO2_initial-TS-f3 - Mode -30.xtd",
}

results = {}

for mode_label, xtd_file in mode_files.items():
    with open(xtd_file, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()

    # Find frequency
    freq_match = re.search(r'NormalModeFrequency="([^"]+)"', content)
    freq = float(freq_match.group(1)) if freq_match else 0
    print(f"\nMode {mode_label}: freq = {freq:.4f} cm-1")

    # Extract all atoms with their NormalMode data
    # Parse Atom3d entries with NormalMode
    atom_pattern = r'<Atom3d\s+[^>]*UserID="(\d+)"[^>]*Components="([^"]+)"[^>]*>.*?NormalMode="([^"]+)".*?</Atom3d>'
    atom_matches = re.findall(atom_pattern, content, re.DOTALL)

    # Initialize eigenvectors for all atoms (fractional coordinates)
    eig_frac = np.zeros((N, 3))

    for user_id_str, component, vec_str in atom_matches:
        user_id = int(user_id_str)
        idx = user_id - 1  # 0-based
        if idx < N:
            parts = vec_str.split(',')
            eig_frac[idx, 0] = float(parts[0])
            eig_frac[idx, 1] = float(parts[1])
            eig_frac[idx, 2] = float(parts[2])

    # Convert fractional to Cartesian: cart = frac @ lat
    eig_cart = eig_frac @ lat

    results[mode_label] = {
        'freq': freq,
        'eig_frac': eig_frac,
        'eig_cart': eig_cart
    }

    # Verify C125 (UserID=125, index 124)
    c125_idx = 124
    print(f"  C125 frac: ({eig_frac[c125_idx, 0]:.10f}, {eig_frac[c125_idx, 1]:.10f}, {eig_frac[c125_idx, 2]:.10f})")
    print(f"  C125 cart: ({eig_cart[c125_idx, 0]:.6f}, {eig_cart[c125_idx, 1]:.6f}, {eig_cart[c125_idx, 2]:.6f})")
    print(f"  Expected:  (-0.124958, 0.0345950, -0.0373499)")

# ---- 3. Create Excel workbook ----
wb = openpyxl.Workbook()
wb.remove(wb.active)

header_font = Font(bold=True, size=12)
header_fill = PatternFill(start_color="CCCCCC", end_color="CCCCCC", fill_type="solid")
thin_border = Border(
    left=Side(style='thin'), right=Side(style='thin'),
    top=Side(style='thin'), bottom=Side(style='thin')
)

for mode_label in sorted(results.keys(), key=lambda x: results[x]['freq']):
    data = results[mode_label]
    freq = data['freq']
    eig_cart = data['eig_cart']

    sheet_name = f"Mode_{abs(mode_label)}_{freq:.1f}"
    ws = wb.create_sheet(title=sheet_name)

    # Title
    ws.merge_cells('A1:H1')
    ws['A1'] = f"Imaginary Mode: {freq:.1f} cm-1"
    ws['A1'].font = Font(bold=True, size=14)
    ws['A1'].alignment = Alignment(horizontal='center')

    # Headers
    headers = ['Atom #', 'Element', 'X (A)', 'Y (A)', 'Z (A)', 'Vec X', 'Vec Y', 'Vec Z']
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=3, column=col, value=header)
        cell.font = header_font
        cell.fill = header_fill
        cell.border = thin_border
        cell.alignment = Alignment(horizontal='center')

    # Data rows
    for i, atom in enumerate(atoms):
        row = i + 4
        ws.cell(row=row, column=1, value=i + 1).border = thin_border
        ws.cell(row=row, column=2, value=atom['element']).border = thin_border
        ws.cell(row=row, column=3, value=round(atom['x'], 6)).border = thin_border
        ws.cell(row=row, column=4, value=round(atom['y'], 6)).border = thin_border
        ws.cell(row=row, column=5, value=round(atom['z'], 6)).border = thin_border
        ws.cell(row=row, column=6, value=round(float(eig_cart[i, 0]), 6)).border = thin_border
        ws.cell(row=row, column=7, value=round(float(eig_cart[i, 1]), 6)).border = thin_border
        ws.cell(row=row, column=8, value=round(float(eig_cart[i, 2]), 6)).border = thin_border

    # Column widths
    for col in range(1, 9):
        ws.column_dimensions[chr(64 + col)].width = 15

wb.save(output_file)
print(f"\nExcel saved: {output_file}")
print(f"Sheets: {list(wb.sheetnames)}")
