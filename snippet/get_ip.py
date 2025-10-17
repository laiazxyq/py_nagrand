import urllib.request
import ssl
import re

def get_public_ip():
    url = "https://ip111.cn/"
    try:
        # 创建一个不验证证书的 SSL 上下文
        context = ssl._create_unverified_context()
        with urllib.request.urlopen(url, context=context, timeout=5) as response:
            html = response.read().decode("utf-8")
            match = re.search(r"(\d{1,3}\.){3}\d{1,3}", html)
            if match:
                return match.group()
            else:
                return "未找到 IP"
    except Exception as e:
        return f"获取失败: {e}"

if __name__ == "__main__":
    print(f"当前公网 IP: {get_public_ip()}")
