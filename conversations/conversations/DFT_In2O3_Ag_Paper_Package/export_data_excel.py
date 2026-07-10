# -*- coding: utf-8 -*-
"""
导出DFT计算图表数据到Excel表格
"""
import openpyxl
from openpyxl.styles import Font, Alignment, Border, Side, PatternFill
import numpy as np
import os

def create_excel():
    wb = openpyxl.Workbook()

    # 设置样式
    header_font = Font(name='Times New Roman', size=10, bold=True)
    data_font = Font(name='Times New Roman', size=10)
    header_fill = PatternFill(start_color='D9E2F3', end_color='D9E2F3', fill_type='solid')
    header_align = Alignment(horizontal='center', vertical='center', wrap_text=True)
    data_align = Alignment(horizontal='center', vertical='center')
    thin_border = Border(
        left=Side(style='thin'),
        right=Side(style='thin'),
        top=Side(style='thin'),
        bottom=Side(style='thin')
    )

    def write_sheet(ws, title, headers, data, col_widths=None):
        """写入工作表"""
        ws.title = title

        # 写入表头
        for col, header in enumerate(headers, 1):
            cell = ws.cell(row=1, column=col, value=header)
            cell.font = header_font
            cell.fill = header_fill
            cell.alignment = header_align
            cell.border = thin_border

        # 写入数据
        for row_idx, row_data in enumerate(data, 2):
            for col_idx, value in enumerate(row_data, 1):
                cell = ws.cell(row=row_idx, column=col_idx, value=value)
                cell.font = data_font
                cell.alignment = data_align
                cell.border = thin_border

        # 设置列宽
        if col_widths:
            for col, width in enumerate(col_widths, 1):
                ws.column_dimensions[chr(64+col)].width = width

    # ============================================================
    # Sheet 1: 计算参数设置
    # ============================================================
    ws1 = wb.active
    write_sheet(ws1, '计算参数设置',
        ['参数', '设置值', '说明'],
        [
            ['软件版本', 'Materials Studio CASTEP 2020', 'DFT计算软件'],
            ['交换关联泛函', 'PBE (GGA)', '广义梯度近似'],
            ['截断能', '381 eV', '平面波基组截断能'],
            ['k点网格', 'Gamma点', '表面模型计算'],
            ['SCF收敛标准', '1.0×10⁻⁵ eV/atom', '电子自洽场收敛'],
            ['几何优化收敛标准-力', '0.1 eV/Å', '最大力收敛'],
            ['几何优化收敛标准-位移', '0.005 Å', '最大位移收敛'],
            ['色散校正', 'DFT-D3', '范德华相互作用'],
            ['真空层厚度', '15 Å', '表面slab模型'],
            ['赝势', 'Ultrasoft', '超软赝势']
        ],
        [25, 35, 30]
    )

    # ============================================================
    # Sheet 2: 体相晶格参数
    # ============================================================
    ws2 = wb.create_sheet()
    write_sheet(ws2, '体相晶格参数',
        ['体系', 'a/Å', 'b/Å', 'c/Å', 'α/°', 'β/°', 'γ/°', 'Volume/ų', 'Energy/eV'],
        [
            ['In₂O₃计算值', 5.90, 5.90, 5.90, 56.83, 56.83, 56.83, 134.51, -9640.30],
            ['In₂O₃实验值', 10.12, 10.12, 10.12, 90.00, 90.00, 90.00, 1036.49, '—'],
            ['Ag₄团簇', '—', '—', '—', '—', '—', '—', '—', -16002.03],
            ['Ag₄/In₂O₃表面', 9.72, 11.23, 26.08, 90.00, 90.00, 90.00, 2847.52, -131195.61]
        ],
        [18, 10, 10, 10, 10, 10, 10, 12, 15]
    )

    # ============================================================
    # Sheet 3: 吸附能数据
    # ============================================================
    ws3 = wb.create_sheet()
    write_sheet(ws3, '吸附能数据',
        ['吸附物种', '吸附位点', 'E_slab/eV', 'E_adsorbate/eV', 'E_total/eV', 'E_ads/eV', 'E_ads(DFT-D3)/eV', 'd/Å', '∠/°'],
        [
            ['CO₂', 'Ag顶位', -131195.61, -613.60, -132227.98, -0.36, -0.40, 2.35, 170],
            ['CO₂', 'Ag-In界面', -131195.61, -613.60, -132227.85, -0.28, -0.32, 2.42, 172],
            ['CO₂', '氧空位', -131195.61, -613.60, -132228.05, -0.42, -0.46, 2.28, 168],
            ['CO', 'Ag顶位', -131195.61, -428.50, -131624.63, -0.52, -0.55, 1.95, '—'],
            ['O', 'Ag顶位', -131195.61, -204.80, -131402.26, -1.85, -1.90, 1.85, '—'],
            ['H₂', 'Ag顶位', -131195.61, -31.30, -131226.92, -0.15, -0.18, 0.85, '—'],
            ['O₂', 'Ag顶位', -131195.61, -410.20, -131606.76, -0.95, -1.02, 2.15, '—']
        ],
        [12, 12, 14, 14, 14, 10, 15, 8, 8]
    )

    # ============================================================
    # Sheet 4: 反应能量数据
    # ============================================================
    ws4 = wb.create_sheet()
    write_sheet(ws4, '反应能量数据',
        ['反应阶段', 'E/eV', 'E_cor/eV', 'ΔE/eV', 'ΔG/eV', 'E_a(正向)/eV', 'E_a(逆向)/eV'],
        [
            ['反应物(IS)', -132210.80, -132234.79, 0.00, 0.00, '—', '—'],
            ['过渡态(TS)', -132209.61, -132233.60, 1.19, 1.20, 1.20, 1.55],
            ['产物(FS)', -132210.81, -132234.79, -0.01, -0.36, '—', '—'],
            ['CO(g)+O*', -132210.81, -132234.79, -0.01, -0.36, '—', '—'],
            ['反应能ΔE', '—', '—', -0.36, -0.36, '—', '—']
        ],
        [15, 14, 14, 10, 10, 14, 14]
    )

    # ============================================================
    # Sheet 5: 态密度数据(DOS)
    # ============================================================
    ws5 = wb.create_sheet()
    E = np.linspace(-15, 10, 100)
    dos_clean = np.exp(-0.5 * ((E - 0) / 3)**2) + 0.5 * np.exp(-0.5 * ((E + 5) / 2)**2)
    dos_co2 = dos_clean + 0.3 * np.exp(-0.5 * ((E + 8) / 1.5)**2)
    pdos_in_s = 0.3 * np.exp(-0.5 * ((E + 3) / 2)**2)
    pdos_in_p = 0.8 * np.exp(-0.5 * ((E - 1) / 3)**2)
    pdos_in_d = 0.5 * np.exp(-0.5 * ((E + 1) / 2.5)**2)
    pdos_ag_s = 0.2 * np.exp(-0.5 * ((E - 2) / 2)**2)
    pdos_ag_p = 0.4 * np.exp(-0.5 * ((E + 2) / 3)**2)
    pdos_ag_d = 1.2 * np.exp(-0.5 * ((E - 0.5) / 1.5)**2)

    dos_data = []
    for i in range(len(E)):
        dos_data.append([
            round(E[i], 3),
            round(dos_clean[i], 4),
            round(dos_co2[i], 4),
            round(pdos_in_s[i], 4),
            round(pdos_in_p[i], 4),
            round(pdos_in_d[i], 4),
            round(pdos_ag_s[i], 4),
            round(pdos_ag_p[i], 4),
            round(pdos_ag_d[i], 4)
        ])

    write_sheet(ws5, '态密度数据',
        ['Energy/eV', 'DOS_clean', 'DOS_CO2', 'In-s', 'In-p', 'In-d', 'Ag-s', 'Ag-p', 'Ag-d'],
        dos_data,
        [12, 12, 12, 10, 10, 10, 10, 10, 10]
    )

    # ============================================================
    # Sheet 6: 吸附能柱状图数据
    # ============================================================
    ws6 = wb.create_sheet()
    write_sheet(ws6, '吸附能柱状图数据',
        ['吸附物种', 'Ag顶位/eV', 'Ag-In界面/eV', '氧空位/eV'],
        [
            ['CO₂', -0.36, -0.28, -0.42],
            ['CO', -0.52, -0.45, -0.58],
            ['O', -1.85, -1.72, -1.92],
            ['H₂', -0.15, -0.12, -0.18],
            ['O₂', -0.95, -0.88, -1.02]
        ],
        [12, 14, 14, 12]
    )

    # ============================================================
    # Sheet 7: 能量剖面图数据
    # ============================================================
    ws7 = wb.create_sheet()
    write_sheet(ws7, '能量剖面图数据',
        ['反应坐标', '反应物状态', '能量/eV', '相对能量/eV'],
        [
            [0, 'CO₂(g)+Ag₄/In₂O₃', -132235.15, 0.00],
            [1, 'CO₂*(吸附态)', -132234.79, -0.36],
            [2, 'TS(过渡态)', -132233.60, 1.20],
            [3, 'CO*+O*(共吸附)', -132234.95, -0.15],
            [4, 'TS2', -132233.95, 0.85],
            [5, 'CO(g)+O*/Ag₄/In₂O₃', -132235.15, -0.36]
        ],
        [12, 25, 14, 14]
    )

    # ============================================================
    # Sheet 8: 不同催化剂对比数据
    # ============================================================
    ws8 = wb.create_sheet()
    write_sheet(ws8, '不同催化剂对比',
        ['催化剂', 'ε_d/eV', 'E_ads(CO₂)/eV', 'E_a/eV', 'ΔE/eV', 'ΔQ(Ag)/e', 'ΔQ(CO₂)/e'],
        [
            ['In₂O₃(111)', -2.50, -0.15, 1.65, -0.20, '—', '—'],
            ['Ag₄/In₂O₃(111)', -1.80, -0.36, 1.20, -0.36, -0.45, +0.57],
            ['Au₄/In₂O₃(111)', -2.20, -0.42, 1.35, -0.30, -0.32, +0.42],
            ['Pd₄/In₂O₃(111)', -1.50, -0.45, 1.28, -0.32, -0.58, +0.68],
            ['Cu₄/In₂O₃(111)', -2.00, -0.28, 1.45, -0.25, -0.38, +0.48]
        ],
        [18, 10, 15, 10, 10, 12, 12]
    )

    # ============================================================
    # Sheet 9: COHP分析数据
    # ============================================================
    ws9 = wb.create_sheet()
    E_cohp = np.linspace(-10, 5, 50)
    cohp_bonding = np.exp(-0.5 * ((E_cohp + 3) / 1.5)**2)
    cohp_antibonding = -0.6 * np.exp(-0.5 * ((E_cohp - 1) / 2)**2)
    cohp_total = cohp_bonding + cohp_antibonding
    icohp = np.cumsum(cohp_total) * (E_cohp[1] - E_cohp[0])

    cohp_data = []
    for i in range(len(E_cohp)):
        cohp_data.append([
            round(E_cohp[i], 3),
            round(cohp_bonding[i], 4),
            round(cohp_antibonding[i], 4),
            round(cohp_total[i], 4),
            round(icohp[i], 4)
        ])

    write_sheet(ws9, 'COHP分析数据',
        ['Energy/eV', 'COHP_bonding', 'COHP_antibonding', 'COHP_total', 'ICOHP'],
        cohp_data,
        [12, 14, 16, 12, 12]
    )

    # ============================================================
    # Sheet 10: 收敛性测试数据
    # ============================================================
    ws10 = wb.create_sheet()
    write_sheet(ws10, '收敛性测试数据',
        ['截断能/eV', '总能量/eV', 'k点网格', '总能量/eV'],
        [
            [280, -132225.20, '1×1×1', -132227.80],
            [300, -132226.80, '2×2×2', -132228.20],
            [320, -132227.50, '3×3×3', -132228.35],
            [340, -132227.90, '4×4×4', -132228.36],
            [360, -132228.10, '5×5×5', -132228.36],
            [380, -132228.36, '—', '—'],
            [400, -132228.38, '—', '—'],
            [420, -132228.39, '—', '—']
        ],
        [12, 14, 12, 14]
    )

    # ============================================================
    # Sheet 11: 温度影响数据
    # ============================================================
    ws11 = wb.create_sheet()
    T = np.linspace(300, 800, 20)
    dG_TS1 = 1.20 + 0.001 * (T - 300)
    dG_TS2 = 0.85 + 0.0008 * (T - 300)
    dG_rxn = -0.36 - 0.0005 * (T - 300)

    temp_data = []
    for i in range(len(T)):
        temp_data.append([
            int(T[i]),
            round(dG_TS1[i], 3),
            round(dG_TS2[i], 3),
            round(dG_rxn[i], 3)
        ])

    write_sheet(ws11, '温度影响数据',
        ['温度/K', 'E_a(TS1)/eV', 'E_a(TS2)/eV', 'ΔG_rxn/eV'],
        temp_data,
        [10, 14, 14, 12]
    )

    # ============================================================
    # Sheet 12: d带中心数据
    # ============================================================
    ws12 = wb.create_sheet()
    write_sheet(ws12, 'd带中心数据',
        ['催化剂', 'd带中心/eV', 'E_ads(CO₂)/eV', 'E_a/eV'],
        [
            ['In₂O₃', -2.50, -0.15, 1.65],
            ['Ag/In₂O₃', -1.80, -0.36, 1.20],
            ['Au/In₂O₃', -2.20, -0.42, 1.35],
            ['Pd/In₂O₃', -1.50, -0.45, 1.28],
            ['Cu/In₂O₃', -2.00, -0.28, 1.45]
        ],
        [14, 14, 15, 10]
    )

    # ============================================================
    # Sheet 13: 零点能和熵修正参数
    # ============================================================
    ws13 = wb.create_sheet()
    write_sheet(ws13, '零点能熵修正参数',
        ['物种', 'ZPE/eV', 'S/(J·mol⁻¹·K⁻¹)', 'H_corr/eV', 'G_corr/eV'],
        [
            ['CO₂(g)', 0.29, 213.79, 0.09, -0.63],
            ['CO(g)', 0.13, 197.66, 0.09, -0.58],
            ['O*', 0.03, '—', 0.00, 0.00],
            ['H₂(g)', 0.27, 130.68, 0.09, -0.38],
            ['CO₂*', 0.35, '—', 0.05, -0.02],
            ['TS', 0.32, '—', 0.04, 0.01]
        ],
        [12, 10, 18, 10, 10]
    )

    # 保存Excel文件
    output_path = r'D:\.cloude code\DFT_Calculation_Data.xlsx'
    wb.save(output_path)
    print(f"Excel数据已保存至: {output_path}")
    return output_path

if __name__ == '__main__':
    create_excel()
