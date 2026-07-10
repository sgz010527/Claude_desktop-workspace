import re
import openpyxl
from openpyxl.styles import Font, Alignment, Border, Side, PatternFill

outmol_file = "D:/Materials Studio Projects/CASTEP_In2O3Ag_Files/Documents/CASTEP_In2O3Ag/05_TS_CO_O/CO2_initial-TS-f3 CASTEP TSSearch/CO2_initial-TS-f3 DMol3 Energy/CO2_initial-TS-f3.outmol"
car_file = "D:/Materials Studio Projects/CASTEP_In2O3Ag_Files/Documents/CASTEP_In2O3Ag/05_TS_CO_O/CO2_initial-TS-f3 CASTEP TSSearch/CO2_initial-TS-f3 DMol3 Energy/CO2_initial-TS-f3.car"
output_file = "D:/.cloude code/tasks/05_DMol3虚频提取/DMol3虚频原子坐标与本征位移矢量.xlsx"

# Read car file for atomic coordinates
atoms = []
with open(car_file, 'r') as f:
    lines = f.readlines()
    for line in lines:
        parts = line.split()
        if len(parts) >= 4 and not line.startswith('!') and not line.startswith('PBC') and not line.startswith('end'):
            match = re.match(r'^([A-Z][a-z]*\d+)\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)', line)
            if match:
                label = match.group(1)
                x = float(match.group(2))
                y = float(match.group(3))
                z = float(match.group(4))
                elem = re.match(r'^([A-Z][a-z]*)', label).group(1)
                atoms.append({
                    'label': label,
                    'element': elem,
                    'x': x,
                    'y': y,
                    'z': z
                })

print(f"Total atoms from car file: {len(atoms)}")

# Read outmol file for frequencies and eigenvectors
with open(outmol_file, 'r') as f:
    lines = f.readlines()

# Find frequencies section
freq_line = None
for i, line in enumerate(lines):
    if 'Frequencies (cm-1) and normal modes' in line:
        freq_line = i
        break

print(f"Frequency section starts at line: {freq_line + 1}")

# Parse frequencies
freq_values = []
if freq_line:
    freq_data_line = lines[freq_line + 1].strip()
    freq_matches = re.findall(r'(\d+):\s*([-\d.]+)', freq_data_line)
    for match in freq_matches:
        mode_num = int(match[0])
        freq = float(match[1])
        freq_values.append({'mode': mode_num, 'freq': freq})

print(f"Found {len(freq_values)} frequencies")
imaginary_freqs = [f for f in freq_values if f['freq'] < 0]
print(f"Imaginary frequencies: {[(f['mode'], f['freq']) for f in imaginary_freqs]}")

# Find all frequency groups
freq_groups = []
for i, line in enumerate(lines):
    if re.match(r'\s+\d+:\s*[-\d.]+', line):
        modes = re.findall(r'(\d+):\s*([-\d.]+)', line)
        if modes:
            freq_groups.append({
                'line': i,
                'modes': [(int(m[0]), float(m[1])) for m in modes]
            })

print(f"Found {len(freq_groups)} frequency groups")

# Parse eigenvectors for each group
eigenvectors = {}

for group_idx, group in enumerate(freq_groups):
    group_line = group['line']
    modes_in_group = group['modes']
    num_modes = len(modes_in_group)

    current_line = group_line + 1
    atom_idx = 0

    while current_line < len(lines):
        line = lines[current_line].strip()

        if re.match(r'\d+:\s*[-\d.]+', line):
            break
        if not line:
            current_line += 1
            continue

        match = re.match(r'^([A-Z][a-z]*)\s+([xyz])\s+(.*)', line)
        if match:
            elem = match.group(1)
            coord = match.group(2)
            values_str = match.group(3)
            values = [float(v) for v in values_str.split()]

            for j, (mode_num, freq) in enumerate(modes_in_group):
                if j < len(values):
                    if mode_num not in eigenvectors:
                        eigenvectors[mode_num] = [{} for _ in range(len(atoms))]

                    if atom_idx < len(atoms):
                        if coord == 'x':
                            eigenvectors[mode_num][atom_idx]['x'] = values[j]
                        elif coord == 'y':
                            eigenvectors[mode_num][atom_idx]['y'] = values[j]
                        elif coord == 'z':
                            eigenvectors[mode_num][atom_idx]['z'] = values[j]

            if coord == 'z':
                atom_idx += 1

        current_line += 1

# Initialize missing values to 0
for mode_num in eigenvectors:
    for i in range(len(eigenvectors[mode_num])):
        for coord in ['x', 'y', 'z']:
            if coord not in eigenvectors[mode_num][i]:
                eigenvectors[mode_num][i][coord] = 0.0

print(f"Parsed eigenvectors for {len(eigenvectors)} modes")

# Verify C125 (atom index 124, 0-based) for mode 2 (-139.4)
c125_idx = 124  # C1 is atom 125 (1-based), so index 124 (0-based)
if 2 in eigenvectors and c125_idx < len(eigenvectors[2]):
    c125_eig = eigenvectors[2][c125_idx]
    print(f"\nVerification - Mode 2 (-139.4 cm-1), C125:")
    print(f"  Atom coordinates: ({atoms[c125_idx]['x']:.3f}, {atoms[c125_idx]['y']:.3f}, {atoms[c125_idx]['z']:.3f})")
    print(f"  Eigenvector: ({c125_eig.get('x', 0):.6f}, {c125_eig.get('y', 0):.6f}, {c125_eig.get('z', 0):.6f})")
    print(f"  Expected: coords (6.053, 5.203, 14.824), vector (-0.124958, 0.0345950, -0.0373499)")

# Create Excel workbook
wb = openpyxl.Workbook()
wb.remove(wb.active)

header_font = Font(bold=True, size=12)
header_fill = PatternFill(start_color="CCCCCC", end_color="CCCCCC", fill_type="solid")
thin_border = Border(
    left=Side(style='thin'),
    right=Side(style='thin'),
    top=Side(style='thin'),
    bottom=Side(style='thin')
)

for freq_info in imaginary_freqs:
    mode_num = freq_info['mode']
    freq = freq_info['freq']
    sheet_name = f"Mode_{mode_num}_{freq:.1f}"

    ws = wb.create_sheet(title=sheet_name)

    ws.merge_cells('A1:H1')
    ws['A1'] = f"虚频模式 {mode_num}: {freq:.1f} cm-1"
    ws['A1'].font = Font(bold=True, size=14)
    ws['A1'].alignment = Alignment(horizontal='center')

    headers = ['原子编号', '元素', '坐标 X (A)', '坐标 Y (A)', '坐标 Z (A)',
               '矢量 X', '矢量 Y', '矢量 Z']

    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=3, column=col, value=header)
        cell.font = header_font
        cell.fill = header_fill
        cell.border = thin_border
        cell.alignment = Alignment(horizontal='center')

    if mode_num in eigenvectors:
        for i, atom in enumerate(atoms):
            row = i + 4
            ws.cell(row=row, column=1, value=i + 1).border = thin_border
            ws.cell(row=row, column=2, value=atom['element']).border = thin_border
            ws.cell(row=row, column=3, value=round(atom['x'], 6)).border = thin_border
            ws.cell(row=row, column=4, value=round(atom['y'], 6)).border = thin_border
            ws.cell(row=row, column=5, value=round(atom['z'], 6)).border = thin_border

            if i < len(eigenvectors[mode_num]):
                eig = eigenvectors[mode_num][i]
                ws.cell(row=row, column=6, value=round(eig.get('x', 0), 6)).border = thin_border
                ws.cell(row=row, column=7, value=round(eig.get('y', 0), 6)).border = thin_border
                ws.cell(row=row, column=8, value=round(eig.get('z', 0), 6)).border = thin_border
            else:
                for col in range(6, 9):
                    ws.cell(row=row, column=col, value=0.0).border = thin_border

    for col in range(1, 9):
        ws.column_dimensions[chr(64 + col)].width = 15

wb.save(output_file)
print(f"\nExcel file saved to: {output_file}")
print(f"Sheets created for imaginary frequencies:")
for f in imaginary_freqs:
    print(f"  Mode {f['mode']}: {f['freq']} cm-1")
