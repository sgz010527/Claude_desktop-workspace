# -*- coding: utf-8 -*-
"""测试邮件发送功能"""

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime

# 邮箱配置
SMTP_SERVER = "smtp.163.com"
SMTP_PORT = 465
SENDER_EMAIL = "15936083524@163.com"
SENDER_AUTH_CODE = "QSU8T5X8qHCw8J6G"
RECEIVER_EMAIL = "15936083524@163.com"

def send_test_email():
    """发送测试邮件"""
    subject = "CASTEP监控脚本测试邮件"

    body = f"""
这是一封测试邮件，用于验证CASTEP监控脚本的邮件发送功能。

测试时间: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

如果收到此邮件，说明邮件配置正确，脚本可以正常工作。

---
CASTEP计算监控脚本
    """

    msg = MIMEMultipart()
    msg['From'] = SENDER_EMAIL
    msg['To'] = RECEIVER_EMAIL
    msg['Subject'] = subject
    msg.attach(MIMEText(body, 'plain', 'utf-8'))

    try:
        print("正在连接SMTP服务器...")
        with smtplib.SMTP_SSL(SMTP_SERVER, SMTP_PORT) as server:
            print("正在登录...")
            server.login(SENDER_EMAIL, SENDER_AUTH_CODE)
            print("正在发送邮件...")
            server.send_message(msg)
            print("[OK] 测试邮件发送成功！")
            print(f"请检查邮箱: {RECEIVER_EMAIL}")
            return True
    except Exception as e:
        print(f"[FAIL] 邮件发送失败: {e}")
        return False

if __name__ == "__main__":
    print("=" * 40)
    print("CASTEP监控脚本 - 邮件测试")
    print("=" * 40)
    send_test_email()
