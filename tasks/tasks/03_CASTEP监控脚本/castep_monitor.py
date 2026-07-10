# -*- coding: utf-8 -*-
"""
CASTEP计算监控脚本
功能：监控CASTEP进程，计算完成后发送邮件通知
"""

import subprocess
import time
import smtplib
import sys
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime

# ============ 配置区域 ============
PROCESS_NAME = "castepexe.exe"  # 要监控的进程名
CHECK_INTERVAL = 300  # 检查间隔（秒）

# 邮箱配置
SMTP_SERVER = "smtp.163.com"
SMTP_PORT = 465
SENDER_EMAIL = "15936083524@163.com"
SENDER_AUTH_CODE = "QSU8T5X8qHCw8J6G"
RECEIVER_EMAIL = "15936083524@163.com"
# =================================


def check_process(process_name):
    """检查指定进程是否在运行，返回进程数量"""
    try:
        result = subprocess.run(
            ["tasklist", "/FI", f"IMAGENAME eq {process_name}"],
            capture_output=True,
            text=True,
            shell=True
        )
        # 统计进程数量（排除表头和空行）
        lines = [line for line in result.stdout.split('\n')
                 if process_name.lower() in line.lower()]
        return len(lines)
    except Exception as e:
        print(f"检查进程时出错: {e}")
        return -1


def send_email(start_time, end_time, duration):
    """发送邮件通知"""
    subject = "CASTEP计算已完成"

    # 邮件正文
    body = f"""
CASTEP声子计算已完成！

开始时间: {start_time}
结束时间: {end_time}
计算时长: {duration}

请及时查看计算结果。

---
此邮件由自动监控脚本发送
    """

    msg = MIMEMultipart()
    msg['From'] = SENDER_EMAIL
    msg['To'] = RECEIVER_EMAIL
    msg['Subject'] = subject
    msg.attach(MIMEText(body, 'plain', 'utf-8'))

    try:
        # 使用SSL连接发送邮件
        with smtplib.SMTP_SSL(SMTP_SERVER, SMTP_PORT) as server:
            server.login(SENDER_EMAIL, SENDER_AUTH_CODE)
            server.send_message(msg)
            print("邮件发送成功！")
            return True
    except Exception as e:
        print(f"邮件发送失败: {e}")
        return False


def format_duration(seconds):
    """将秒数转换为易读的时间格式"""
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)

    if hours > 0:
        return f"{hours}小时{minutes}分钟{secs}秒"
    elif minutes > 0:
        return f"{minutes}分钟{secs}秒"
    else:
        return f"{secs}秒"


def log(message):
    """带时间戳的日志输出，强制刷新"""
    print(message)
    sys.stdout.flush()


def main():
    log("=" * 50)
    log("CASTEP计算监控脚本已启动")
    log("=" * 50)
    log(f"监控进程: {PROCESS_NAME}")
    log(f"检查间隔: {CHECK_INTERVAL}秒")
    log(f"通知邮箱: {RECEIVER_EMAIL}")
    log("=" * 50)

    # 记录开始时间
    start_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    start_timestamp = time.time()
    log(f"监控开始时间: {start_time}")

    # 检查进程是否正在运行
    initial_count = check_process(PROCESS_NAME)
    if initial_count <= 0:
        log("警告: 未检测到CASTEP进程！请确认计算是否正在运行。")
        log("脚本将继续监控...")
    else:
        log(f"检测到 {initial_count} 个CASTEP进程正在运行")

    log("\n等待计算完成中...\n")

    # 主监控循环
    while True:
        process_count = check_process(PROCESS_NAME)

        if process_count == 0:
            # 进程已结束
            end_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            duration = format_duration(time.time() - start_timestamp)

            log("=" * 50)
            log("CASTEP计算已完成！")
            log(f"开始时间: {start_time}")
            log(f"结束时间: {end_time}")
            log(f"计算时长: {duration}")
            log("=" * 50)

            # 发送邮件通知
            log("\n正在发送邮件通知...")
            if send_email(start_time, end_time, duration):
                log("任务完成！脚本即将退出。")
            else:
                log("邮件发送失败，请检查邮箱配置。")
            break

        elif process_count > 0:
            # 进程仍在运行，显示状态
            current_time = datetime.now().strftime("%H:%M:%S")
            elapsed = format_duration(time.time() - start_timestamp)
            log(f"[{current_time}] CASTEP运行中 | 进程数: {process_count} | 已用时: {elapsed}")

        # 等待下一次检查
        time.sleep(CHECK_INTERVAL)


if __name__ == "__main__":
    main()
