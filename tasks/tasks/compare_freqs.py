import re as regex

def extract_gamma_freqs(filename, label):
    with open(filename, 'r') as f:
        content = f.read()
    header_end = content.find('END header')
    qpt_section = content[header_end + len('END header'):].strip()
    lines = qpt_section.split('\n')

    qpt_start = None
    for i, line in enumerate(lines):
        if 'q-pt=' in line:
            qpt_start = i
            break

    freqs = []
    for i in range(qpt_start + 1, min(qpt_start + 400, len(lines))):
        line = lines[i].strip()
        if not line:
            continue
        parts = regex.split(r'\s+', line)
        if len(parts) >= 2:
            try:
                mode_num = int(parts[0])
                freq = float(parts[1])
                freqs.append((mode_num, freq))
            except ValueError:
                break

    print(f'\n{"="*60}')
    print(f'{label}')
    print(f'{"="*60}')

    imag = [(m, f) for m, f in freqs if f < -0.1]
    near_zero = [(m, f) for m, f in freqs if -0.1 <= f <= 0.1]
    pos = [(m, f) for m, f in freqs if f > 0.1]

    print(f'Imaginary (f < -0.1): {len(imag)}')
    for m, f in imag:
        print(f'  Mode {m:3d}: {f:8.3f} cm-1')
    print(f'Near-zero: {len(near_zero)}')
    print(f'Positive (f > 0.1): {len(pos)}')

    if pos:
        print('\nOptical mode ranges:')
        ranges = []
        r_start, r_last = pos[0][1], pos[0][1]
        for _, f in pos[1:]:
            if f - r_last > 30:
                ranges.append((r_start, r_last))
                r_start = f
            r_last = f
        ranges.append((r_start, r_last))
        for rs, r_end in ranges:
            count = sum(1 for _, f in pos if rs <= f <= r_end)
            print(f'  {rs:8.1f} - {r_end:8.1f} cm-1: {count} modes')

n1 = extract_gamma_freqs(
    'D:/Materials Studio Projects/CASTEP_In2O3Ag_Files/Documents/CASTEP_In2O3Ag/05_TS_CO_O/CO2_initial-TS_f3 CASTEP TSSearch/Fre 3-f2 pdos/3 CASTEP GeomOpt (2)/3 CASTEP Energy/3_PhonDOS.phonon',
    'FRE 3: Before Pushing (2 Imag)'
)
n2 = extract_gamma_freqs(
    'D:/Materials Studio Projects/CASTEP_In2O3Ag_Files/Documents/CASTEP_In2O3Ag/05_TS_CO_O/CO2_initial-TS_f3 CASTEP TSSearch/Fre 4-f3 pdos/111 CASTEP GeomOpt/111 CASTEP Energy/111_PhonDOS.phonon',
    'FRE 4: After Pushing + GeomOpt'
)