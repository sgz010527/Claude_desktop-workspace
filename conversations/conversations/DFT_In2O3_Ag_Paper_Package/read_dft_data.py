# -*- coding: utf-8 -*-
"""
读取DFT计算数据Excel文件
"""

import pandas as pd
import os
import sys

# 设置标准输出编码
sys.stdout.reconfigure(encoding='utf-8')

excel_path = r'D:\.cloude code\conversations\DFT_In2O3_Ag_Paper_Package\DFT_Calculation_Data.xlsx'

# 读取所有工作表
xls = pd.ExcelFile(excel_path)
print("工作表列表:")
print("=" * 60)
for sheet in xls.sheet_names:
    print(f"  - {sheet}")

print("\n" + "=" * 60)
print("各工作表内容预览:")
print("=" * 60)

for sheet in xls.sheet_names:
    print(f"\n【{sheet}】")
    df = pd.read_excel(excel_path, sheet_name=sheet)
    print(f"  行数: {len(df)}, 列数: {len(df.columns)}")
    print(f"  列名: {list(df.columns)}")
    if len(df) > 0:
        print(f"  前3行数据:")
        for i in range(min(3, len(df))):
            row_data = []
            for col in df.columns:
                val = df.iloc[i][col]
                row_data.append(f"{col}: {val}")
            print(f"    行{i+1}: {', '.join(row_data)}")
