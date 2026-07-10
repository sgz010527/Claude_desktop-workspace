import re
import math
import numpy as np
from scipy.linalg import eigh
import openpyxl
from openpyxl.styles import Font, Alignment, Border, Side, PatternFill

base = "D:/Materials Studio Projects/CASTEP_In2O3Ag_Files/Documents/CASTEP_In2O3Ag/05_TS_CO_O/CO2_initial-TS-f3 CASTEP TSSearch/CO2_initial-TS-f3 DMol3 Energy"
outmol_file = f"{base}/CO2_initial-TS-f3.outmol"
car_file = f"{base}/CO2_initial-TS-f3.car"
hessian_file = f"{base}/CO2_initial-TS-f3.hessian"
output_file = "D:/.cloude code/tasks/05_DMol3虚频提取/DMol3虚频原子坐标与本征位移矢量.xlsx"

# Atomic masses
MASS = {'In': 114.82, 'O': 15.999, 'Ag': 107.868, 'C': 12.011}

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

# ---- 2. Read Hessian matrix ----
with open(hessian_file, 'r') as f:
    hess_lines = f.readlines()

# Find matrix section
matrix_start = None
for i, line in enumerate(hess_lines):
    if line.strip() == '#matrix':
        matrix_start = i + 1
        break

# First line after #matrix is the matrix dimension or first element
# Looking at the format: line after #matrix has "21" which seems to be a column count indicator
# The actual values follow

# Read all numeric values
values = []
for i in range(matrix_start, len(hess_lines)):
    line = hess_lines[i].strip()
    if line.startswith('#') or line.startswith('@'):
        break
    try:
        values.append(float(line))
    except ValueError:
        pass

print(f"Read {len(values)} Hessian values")
print(f"Expected for {3*N}x{3*N} lower triangle: {3*N*(3*N+1)//2}")

# Reconstruct the lower triangular matrix
# DMol3 hessian is stored as lower triangular, column by column
ndim = 3 * N
H = np.zeros((ndim, ndim))

# The values are stored as lower triangle column by column
idx = 0
for j in range(ndim):
    for i in range(j, ndim):
        if idx < len(values):
            H[i, j] = values[idx]
            H[j, i] = values[idx]  # Symmetric
            idx += 1

print(f"Used {idx} values to fill {ndim}x{ndim} matrix")

# ---- 3. Mass-weight the Hessian ----
mass_vec = np.zeros(ndim)
for i, atom in enumerate(atoms):
    m = MASS[atom['element']]
    for j in range(3):
        mass_vec[3*i + j] = m

M_inv_sqrt = 1.0 / np.sqrt(mass_vec)

# H_mw = M^{-1/2} * H * M^{-1/2}
H_mw = np.outer(M_inv_sqrt, M_inv_sqrt) * H

# ---- 4. Diagonalize ----
eigenvalues, eigenvectors_mw = eigh(H_mw)

# Convert eigenvalues to frequencies (cm-1)
# eigenvalue in Kcal/(mol * A^2 * amu) -> need conversion
# 1 Kcal/mol = 4184 J/mol = 4184/(6.022e23) J = 6.947e-21 J
# 1 amu = 1.66054e-27 kg
# 1 A = 1e-10 m
# eigenvalue unit: Kcal/(mol * A^2 * amu)
# = 4184 / (6.022e23 * (1e-10)^2 * 1.66054e-27)
# = 4184 / (6.022e23 * 1e-20 * 1.66054e-27)
# = 4184 / (6.022e23 * 1.66054e-47)
# = 4184 / (9.999e-24)
# = 4.184e26 s^-2

# Actually: eigenvalue in (Kcal/mol) / (A^2 * amu)
# omega^2 = eigenvalue * (4184 / (Na * 1e-20 * 1.66054e-27))
# Na * 1.66054e-27 = 1.000 g/mol = 1e-3 kg/mol
# So: omega^2 = eigenvalue * 4184 / (1e-3 * 1e-20) = eigenvalue * 4184 / 1e-23 = eigenvalue * 4.184e26

# Wait, let me recalculate properly.
# Hessian H[i,j] = d^2E / dR_i dR_j
# Units of E: Kcal/mol
# Units of R: Angstrom
# So H units: Kcal/(mol * A^2)
# Mass-weighted H_mw = H / sqrt(m_i * m_j) in units of Kcal/(mol * A^2 * amu)

# omega^2 = eigenvalue of mass-weighted Hessian
# omega^2 [Kcal/(mol * A^2 * amu)]

# Convert to SI: 1 Kcal/mol = 4184 J/mol / Na = 6.947e-21 J
# 1 A^2 = 1e-20 m^2
# 1 amu = 1.66054e-27 kg
# So: 1 Kcal/(mol * A^2 * amu) = 6.947e-21 / (1e-20 * 1.66054e-27) = 6.947e-21 / 1.66054e-47 = 4.184e26 s^-2

# omega = sqrt(eigenvalue * 4.184e26) rad/s
# freq_cm-1 = omega / (2 * pi * c * 100)
# where c = 2.998e8 m/s, so 2*pi*c*100 = 2*pi*2.998e10 = 1.884e11 cm^-1/s

# freq_cm-1 = sqrt(eigenvalue * 4.184e26) / 1.884e11
# = sqrt(eigenvalue) * sqrt(4.184e26) / 1.884e11
# = sqrt(eigenvalue) * 2.0455e13 / 1.884e11
# = sqrt(eigenvalue) * 108.57

# Actually, let me use a cleaner conversion.
# omega^2 = eigenvalue [in internal units]
# Conversion factor from internal to cm^-1:
# freq (cm^-1) = sqrt(|eigenvalue|) * conversion_factor

# 1 Hartree = 627.509 Kcal/mol = 4.35974e-18 J
# 1 Bohr = 0.529177 A
# So if eigenvalue was in Hartree/Bohr^2/amu:
# omega^2 = eigenvalue * 4.35974e-18 / ((0.529177e-10)^2 * 1.66054e-27)
# = eigenvalue * 4.35974e-18 / (2.8003e-21 * 1.66054e-27)
# = eigenvalue * 4.35974e-18 / 4.6497e-48
# = eigenvalue * 9.376e29

# But we have Kcal/mol/A^2/amu:
# omega^2 = eigenvalue * 4184 / (Na * 1e-20 * 1.66054e-27)
# = eigenvalue * 4184 / (6.022e23 * 1.66054e-47)
# = eigenvalue * 4184 / 1e-24
# = eigenvalue * 4.184e27

# Wait, Na * 1.66054e-27 = 0.99995... = ~1e-3
# So: omega^2 = eigenvalue * 4184 / (1e-3 * 1e-20) = eigenvalue * 4184e23 = eigenvalue * 4.184e26

# freq (cm^-1) = 1/(2*pi) * sqrt(omega^2) / (c * 100)
# = 1/(2*pi*2.998e10) * sqrt(eigenvalue * 4.184e26)
# = 1/1.88365e11 * sqrt(eigenvalue) * 2.0455e13
# = sqrt(eigenvalue) * 108.58

conversion = 108.58  # sqrt(Kcal/mol/A^2/amu) -> cm^-1

frequencies = np.sign(eigenvalues) * np.sqrt(np.abs(eigenvalues)) * conversion

# Sort by frequency (most negative first)
sort_idx = np.argsort(frequencies)
frequencies = frequencies[sort_idx]
eigenvectors_mw = eigenvectors_mw[:, sort_idx]

print(f"\nFirst 10 frequencies (cm-1):")
for i in range(10):
    print(f"  Mode {i+1}: {frequencies[i]:.1f}")

# ---- 5. Convert mass-weighted eigenvectors to Cartesian displacements ----
# u_i = e_mw_i / sqrt(m_i)
eigenvectors_cart = eigenvectors_mw / M_inv_sqrt[:, np.newaxis]

# ---- 6. Find imaginary frequencies ----
imag_modes = [(i+1, frequencies[i]) for i in range(len(frequencies)) if frequencies[i] < -1.0]
print(f"\nImaginary frequencies (|freq| > 1 cm-1):")
for mode, freq in imag_modes:
    print(f"  Mode {mode}: {freq:.1f} cm-1")

# ---- 7. Verify C125 for mode 2 (-139.4) ----
# C125 is atom index 124 (0-based) in the atoms list
c125_idx = 124
# Find which mode corresponds to -139.4
mode2_idx = None
for i, freq in enumerate(frequencies):
    if abs(freq - (-139.4)) < 1.0:
        mode2_idx = i
        break

if mode2_idx is not None:
    print(f"\nVerification - Mode {mode2_idx+1} ({frequencies[mode2_idx]:.1f} cm-1), C125:")
    print(f"  Atom coordinates: ({atoms[c125_idx]['x']:.6f}, {atoms[c125_idx]['y']:.6f}, {atoms[c125_idx]['z']:.6f})")
    cx = eigenvectors_cart[3*c125_idx, mode2_idx]
    cy = eigenvectors_cart[3*c125_idx+1, mode2_idx]
    cz = eigenvectors_cart[3*c125_idx+2, mode2_idx]
    print(f"  Eigenvector (Cartesian): ({cx:.6f}, {cy:.6f}, {cz:.6f})")
    print(f"  Expected: coords (6.053, 5.203, 14.824), vector (-0.124958, 0.0345950, -0.0373499)")

    # Check mass-weighted version
    print(f"  Eigenvector (mass-weighted): ({eigenvectors_mw[3*c125_idx, mode2_idx]:.6f}, {eigenvectors_mw[3*c125_idx+1, mode2_idx]:.6f}, {eigenvectors_mw[3*c125_idx+2, mode2_idx]:.6f})")

# ---- 8. Create Excel workbook ----
wb = openpyxl.Workbook()
wb.remove(wb.active)

header_font = Font(bold=True, size=12)
header_fill = PatternFill(start_color="CCCCCC", end_color="CCCCCC", fill_type="solid")
thin_border = Border(
    left=Side(style='thin'), right=Side(style='thin'),
    top=Side(style='thin'), bottom=Side(style='thin')
)

for mode_idx, freq_val in imag_modes:
    sheet_name = f"Mode_{mode_idx}_{freq_val:.1f}"
    ws = wb.create_sheet(title=sheet_name)

    ws.merge_cells('A1:H1')
    ws['A1'] = f"Imaginary Mode {mode_idx}: {freq_val:.1f} cm-1"
    ws['A1'].font = Font(bold=True, size=14)
    ws['A1'].alignment = Alignment(horizontal='center')

    headers = ['Atom #', 'Element', 'X (A)', 'Y (A)', 'Z (A)', 'Vec X', 'Vec Y', 'Vec Z']
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=3, column=col, value=header)
        cell.font = header_font
        cell.fill = header_fill
        cell.border = thin_border
        cell.alignment = Alignment(horizontal='center')

    col_idx = mode_idx - 1  # 0-based column in eigenvectors
    for i, atom in enumerate(atoms):
        row = i + 4
        ws.cell(row=row, column=1, value=i + 1).border = thin_border
        ws.cell(row=row, column=2, value=atom['element']).border = thin_border
        ws.cell(row=row, column=3, value=round(atom['x'], 6)).border = thin_border
        ws.cell(row=row, column=4, value=round(atom['y'], 6)).border = thin_border
        ws.cell(row=row, column=5, value=round(atom['z'], 6)).border = thin_border
        ws.cell(row=row, column=6, value=round(float(eigenvectors_cart[3*i, col_idx]), 6)).border = thin_border
        ws.cell(row=row, column=7, value=round(float(eigenvectors_cart[3*i+1, col_idx]), 6)).border = thin_border
        ws.cell(row=row, column=8, value=round(float(eigenvectors_cart[3*i+2, col_idx]), 6)).border = thin_border

    for col in range(1, 9):
        ws.column_dimensions[chr(64 + col)].width = 15

wb.save(output_file)
print(f"\nExcel file saved to: {output_file}")
print(f"Sheets created: {[f'Mode_{m}_{f:.1f}' for m, f in imag_modes]}")
