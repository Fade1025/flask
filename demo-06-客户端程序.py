"""
本地客户端程序 - 密钥激活示例
演示如何连接 Flask 服务器进行软件激活
"""

import requests
import hashlib
import platform
import uuid
import json
import os
from datetime import datetime

# 配置
SERVER_URL = "http://127.0.0.1:5000"
LICENSE_FILE = "license.dat"


class LicenseClient:
    """许可证客户端"""

    def __init__(self, server_url=SERVER_URL):
        self.server_url = server_url
        self.machine_id = self.get_machine_id()

    def get_machine_id(self):
        """
        获取机器唯一标识
        使用多个硬件信息生成唯一ID
        """
        # 获取MAC地址
        mac = ":".join(
            [
                "{:02x}".format((uuid.getnode() >> elements) & 0xFF)
                for elements in range(0, 8 * 6, 8)
            ][::-1]
        )

        # 获取主机名
        hostname = platform.node()

        # 获取系统信息
        system = platform.system()
        machine = platform.machine()

        # 组合信息生成唯一ID
        unique_string = f"{mac}-{hostname}-{system}-{machine}"
        machine_id = hashlib.sha256(unique_string.encode()).hexdigest()[:32]

        return machine_id

    def activate(self, license_key):
        """
        激活许可证

        Args:
            license_key: 许可证密钥

        Returns:
            dict: 激活结果
        """
        try:
            url = f"{self.server_url}/api/activate"
            payload = {
                "license_key": license_key.strip().upper(),
                "machine_id": self.machine_id,
            }

            print(f"🔄 正在连接激活服务器...")
            print(f"   服务器地址: {url}")
            print(f"   机器标识: {self.machine_id}")

            response = requests.post(url, json=payload, timeout=10)
            result = response.json()

            if response.status_code == 200 and result.get("success"):
                # 保存激活信息到本地
                self.save_license(result.get("data", {}))
                print("\n✅ 激活成功！")
                return result
            else:
                print(f"\n❌ 激活失败: {result.get('message', '未知错误')}")
                return result

        except requests.exceptions.ConnectionError:
            print("\n❌ 无法连接到激活服务器，请检查网络或服务器是否运行")
            return {"success": False, "message": "连接失败"}
        except requests.exceptions.Timeout:
            print("\n❌ 连接超时")
            return {"success": False, "message": "连接超时"}
        except Exception as e:
            print(f"\n❌ 发生错误: {str(e)}")
            return {"success": False, "message": str(e)}

    def validate(self, license_key):
        """
        验证许可证是否有效

        Args:
            license_key: 许可证密钥

        Returns:
            dict: 验证结果
        """
        try:
            url = f"{self.server_url}/api/validate"
            payload = {
                "license_key": license_key.strip().upper(),
                "machine_id": self.machine_id,
            }

            response = requests.post(url, json=payload, timeout=10)
            result = response.json()

            return result

        except Exception as e:
            print(f"验证失败: {str(e)}")
            return {"success": False, "valid": False, "message": str(e)}

    def save_license(self, license_data):
        """保存许可证信息到本地文件"""
        data = {
            "machine_id": self.machine_id,
            "license_data": license_data,
            "saved_at": datetime.now().isoformat(),
        }

        with open(LICENSE_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

        print(f"💾 许可证信息已保存到: {LICENSE_FILE}")

    def load_license(self):
        """从本地文件加载许可证信息"""
        if not os.path.exists(LICENSE_FILE):
            return None

        try:
            with open(LICENSE_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)

            # 验证机器ID
            if data.get("machine_id") != self.machine_id:
                print("⚠️  警告: 许可证文件的机器标识不匹配")
                return None

            return data.get("license_data")
        except Exception as e:
            print(f"读取许可证文件失败: {str(e)}")
            return None

    def check_license(self):
        """检查本地许可证状态"""
        license_data = self.load_license()

        if not license_data:
            print("\n❌ 未找到有效的许可证")
            return False

        license_key = license_data.get("license_key")

        # 在线验证
        print("\n🔄 正在验证许可证...")
        result = self.validate(license_key)

        if result.get("success") and result.get("valid"):
            data = result.get("data", {})
            print("\n✅ 许可证有效")
            print(f"   密钥: {license_key}")
            print(f"   激活时间: {data.get('activated_at', 'N/A')}")
            print(f"   到期时间: {data.get('expire_at', 'N/A')}")
            print(f"   剩余天数: {data.get('days_remaining', 'N/A')} 天")
            return True
        else:
            print(f"\n❌ 许可证无效: {result.get('message', '未知错误')}")
            return False


def print_menu():
    """打印菜单"""
    print("\n" + "=" * 60)
    print("🔐 软件激活系统 - 客户端")
    print("=" * 60)
    print("1. 激活软件")
    print("2. 检查许可证状态")
    print("3. 查看机器标识")
    print("4. 退出")
    print("=" * 60)


def main():
    """主程序"""
    client = LicenseClient()

    print("\n欢迎使用软件激活系统！")
    print(f"当前机器标识: {client.machine_id}")

    while True:
        print_menu()
        choice = input("\n请选择操作 (1-4): ").strip()

        if choice == "1":
            # 激活软件
            print("\n📝 请输入许可证密钥")
            print("   (测试密钥: DEMO-1234-5678-ABCD 或 TEST-AAAA-BBBB-CCCC)")
            license_key = input("密钥: ").strip()

            if license_key:
                result = client.activate(license_key)

                if result.get("success"):
                    data = result.get("data", {})
                    print("\n📋 激活信息:")
                    print(f"   密钥: {data.get('license_key', 'N/A')}")
                    print(f"   激活时间: {data.get('activated_at', 'N/A')}")
                    print(f"   到期时间: {data.get('expire_at', 'N/A')}")
                    print(f"   剩余天数: {data.get('days_remaining', 'N/A')} 天")
            else:
                print("❌ 密钥不能为空")

        elif choice == "2":
            # 检查许可证状态
            client.check_license()

        elif choice == "3":
            # 查看机器标识
            print(f"\n🖥️  当前机器标识:")
            print(f"   {client.machine_id}")
            print(f"\n💻 系统信息:")
            print(f"   系统: {platform.system()}")
            print(f"   版本: {platform.version()}")
            print(f"   架构: {platform.machine()}")
            print(f"   主机名: {platform.node()}")

        elif choice == "4":
            # 退出
            print("\n👋 再见！")
            break

        else:
            print("\n❌ 无效的选择，请重试")


if __name__ == "__main__":
    # 检查依赖
    try:
        import requests
    except ImportError:
        print("❌ 缺少 requests 库")
        print("请运行: pip install requests")
        exit(1)

    main()
