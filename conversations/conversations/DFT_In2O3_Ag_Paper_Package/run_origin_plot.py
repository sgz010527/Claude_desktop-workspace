# -*- coding: utf-8 -*-
"""
在Origin 2021中绘制DFT计算图表
运行此脚本将在Origin中创建图表并显示窗口
"""
import win32com.client
import pandas as pd
import os
import time

# 连接到Origin（尝试获取已运行的实例，否则启动新实例）
try:
    app = win32com.client.GetActiveObject('Origin.ApplicationSI')
    print('已连接到运行中的Origin')
except:
    app = win32com.client.Dispatch('Origin.ApplicationSI')
    print('已启动新的Origin实例')

app.Visible = True

# Excel文件路径
excel_path = r'D:\.cloude code\DFT_Calculation_Data.xlsx'
output_dir = r'D:\.cloude code\origin_figures'
os.makedirs(output_dir, exist_ok=True)

print('=' * 50)
print('开始在Origin 2021中绘制图表')
print('=' * 50)

# 清空当前项目
app.Execute('new')
time.sleep(1)

def import_data(book_name, sheet_name):
    """导入Excel数据到Origin"""
    app.Execute(f'newbook name={book_name} sheet=1')
    time.sleep(0.5)

    df = pd.read_excel(excel_path, sheet_name=sheet_name)
    app.Execute(f'wks.nCols={len(df.columns)}')
    app.Execute(f'wks.nRows={len(df)}')

    for col_idx, col_name in enumerate(df.columns):
        col_label = str(col_name).replace(' ', '_')
        app.Execute(f'wks.col{col_idx+1}.label$={col_label}')
        for row_idx, val in enumerate(df[col_name].values):
            if pd.notna(val):
                try:
                    app.Execute(f'wks.col{col_idx+1}[{row_idx}]={float(val)}')
                except:
                    pass
    time.sleep(0.3)
    return df

# ============================================================
# 图3: 吸附能柱状图
# ============================================================
print('\n[1] 绘制图3: 吸附能柱状图...')

import_data('AdsEnergy', '吸附能柱状图数据')

app.Execute('set ngp')
app.Execute('win -t graph column')
time.sleep(0.5)
app.Execute('layer -g; plotxy iy:=(AdsEnergy!1,2,3,4) plot:=200')
time.sleep(0.5)
app.Execute('rescale')
app.Execute('xlabel 吸附物种')
app.Execute('ylabel E_{ads} / eV')
app.Execute('title 吸附能对比')

print('图3创建完成')

# ============================================================
# 图4: 能量剖面图
# ============================================================
print('\n[2] 绘制图4: 能量剖面图...')

import_data('EnergyProf', '能量剖面图数据')

app.Execute('set ngp')
app.Execute('win -t graph line')
time.sleep(0.5)
app.Execute('layer -g; plotxy iy:=(EnergyProf!1,4) plot:=201')
time.sleep(0.3)
app.Execute('layer -g; plotxy iy:=(EnergyProf!1,4) plot:=202')
time.sleep(0.3)
app.Execute('rescale')
app.Execute('xlabel 反应坐标')
app.Execute('ylabel \\g(D)G / eV')
app.Execute('title 能量剖面图')

print('图4创建完成')

# ============================================================
# 图6: 态密度图
# ============================================================
print('\n[3] 绘制图6: 态密度图...')

import_data('DOS', '态密度数据')

app.Execute('set ngp')
app.Execute('win -t graph line')
time.sleep(0.5)
app.Execute('layer -g; plotxy iy:=(DOS!1,2) plot:=201')
time.sleep(0.3)
app.Execute('layer -g; plotxy iy:=(DOS!1,3) plot:=201')
time.sleep(0.3)
app.Execute('rescale')
app.Execute('xlabel Energy / eV')
app.Execute('ylabel DOS')

print('图6创建完成')

# ============================================================
# 图9: COHP分析图
# ============================================================
print('\n[4] 绘制图9: COHP分析图...')

import_data('COHP', 'COHP分析数据')

app.Execute('set ngp')
app.Execute('win -t graph line')
time.sleep(0.5)
app.Execute('layer -g; plotxy iy:=(COHP!1,2,3,4,5) plot:=201')
time.sleep(0.3)
app.Execute('rescale')
app.Execute('xlabel Energy / eV')
app.Execute('ylabel COHP')

print('图9创建完成')

# ============================================================
# 图10: 收敛性测试图
# ============================================================
print('\n[5] 绘制图10: 收敛性测试图...')

import_data('Converge', '收敛性测试数据')

app.Execute('set ngp')
app.Execute('win -t graph line')
time.sleep(0.5)
app.Execute('layer -g; plotxy iy:=(Converge!1,2) plot:=201')
time.sleep(0.3)
app.Execute('rescale')
app.Execute('xlabel 截断能 / eV')
app.Execute('ylabel 总能量 / eV')

print('图10创建完成')

# ============================================================
# 图11: 温度影响图
# ============================================================
print('\n[6] 绘制图11: 温度影响图...')

import_data('Temp', '温度影响数据')

app.Execute('set ngp')
app.Execute('win -t graph line')
time.sleep(0.5)
app.Execute('layer -g; plotxy iy:=(Temp!1,2,3,4) plot:=201')
time.sleep(0.3)
app.Execute('rescale')
app.Execute('xlabel 温度 / K')
app.Execute('ylabel \\g(D)G / eV')

print('图11创建完成')

# ============================================================
# 图12: d带中心图
# ============================================================
print('\n[7] 绘制图12: d带中心图...')

import_data('dBand', 'd带中心数据')

app.Execute('set ngp')
app.Execute('win -t graph scatter')
time.sleep(0.5)
app.Execute('layer -g; plotxy iy:=(dBand!1,2,3) plot:=202')
time.sleep(0.3)
app.Execute('rescale')
app.Execute('xlabel d带中心 / eV')
app.Execute('ylabel E_{ads} / eV')

print('图12创建完成')

# ============================================================
# 保存Origin项目
# ============================================================
print('\n' + '=' * 50)
print('所有图表绘制完成！')

project_path = os.path.join(output_dir, 'DFT_Plots.opju')
app.Execute(f'save fname="{project_path}"')
time.sleep(1)

print(f'Origin项目已保存: {project_path}')
print('Origin窗口已保持打开状态，请在Origin中查看图表')
print('=' * 50)
