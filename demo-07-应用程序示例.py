"""
应用程序启动示例 - 集成密钥激活验证
演示如何在实际应用中使用激活系统
"""

import os
import sys
import json
from datetime import datetime, timedelta

# 导入客户端类
# 注意: 由于文件名包含中文，需要使用 importlib 导入
import importlib.util


def import_license_client():
    """动态导入 LicenseClient 类"""
    spec = importlib.util.spec_from_file_location(
        "license_client",
        os.path.join(os.path.dirname(__file__), "demo-06-客户端程序.py"),
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.LicenseClient


try:
    LicenseClient = import_license_client()
except Exception as e:
    print(f"❌ 无法导入客户端模块: {e}")
    print("请确保 demo-06-客户端程序.py 在同一目录下")
    sys.exit(1)


class Application:
    """应用程序主类"""

    def __init__(self):
        self.license_client = LicenseClient()
        self.app_name = "我的应用程序"
        self.version = "1.0.0"

    def start(self):
        """应用程序启动入口"""
        self.show_banner()

        # 检查激活状态
        if not self.check_activation():
            print("\n" + "=" * 60)
            print("软件未激活或激活已过期")
            print("=" * 60)

            choice = input(
                "\n请选择操作:\n1. 激活软件\n2. 查看试用信息\n3. 退出\n\n请选择 (1-3): "
            ).strip()

            if choice == "1":
                self.activate()
            elif choice == "2":
                self.show_trial_info()
            else:
                print("再见！")
                return
        else:
            # 激活有效，启动应用
            self.run()

    def show_banner(self):
        """显示应用横幅"""
        print("\n" + "=" * 60)
        print(f"  {self.app_name} v{self.version}")
        print("=" * 60)

    def check_activation(self):
        """
        检查激活状态
        返回: True=已激活, False=未激活
        """
        print("\n🔄 正在验证许可证...")

        # 1. 读取本地许可证
        license_data = self.license_client.load_license()

        if not license_data:
            print("❌ 未找到许可证文件")
            return False

        # 2. 验证机器ID（防止文件被复制到其他电脑）
        if license_data.get("machine_id") != self.license_client.machine_id:
            print("❌ 许可证文件无效（机器标识不匹配）")
            print("   该许可证无法在当前设备上使用")
            return False

        # 3. 获取许可证密钥
        license_key = license_data.get("license_key")
        if not license_key:
            print("❌ 许可证数据损坏")
            return False

        # 4. 在线验证（推荐）
        print("🌐 正在连接服务器验证...")
        result = self.license_client.validate(license_key)

        if result.get("success") and result.get("valid"):
            data = result.get("data", {})
            days_remaining = data.get("days_remaining", 0)

            print(f"✅ 许可证验证通过")
            print(f"   密钥: {license_key}")
            print(f"   剩余天数: {days_remaining} 天")

            # 到期提醒
            if days_remaining <= 30:
                print(f"\n⚠️  注意: 您的许可证将在 {days_remaining} 天后到期")
                print("   请及时续期以避免影响使用")

            return True
        else:
            print(f"❌ 许可证验证失败: {result.get('message', '未知错误')}")
            return False

    def activate(self):
        """激活软件"""
        print("\n" + "=" * 60)
        print("软件激活")
        print("=" * 60)
        print("\n提示: 您可以使用以下测试密钥进行激活:")
        print("  • DEMO-1234-5678-ABCD (365天)")
        print("  • TEST-AAAA-BBBB-CCCC (30天)")
        print("\n注意: 请确保激活服务器正在运行")
        print("      启动命令: python demo-06-激活服务器.py\n")

        license_key = input("请输入许可证密钥 (输入 'q' 退出): ").strip()

        if license_key.lower() == "q":
            print("取消激活")
            return

        if not license_key:
            print("❌ 密钥不能为空")
            return

        # 发送激活请求
        print("\n正在激活...")
        result = self.license_client.activate(license_key)

        if result.get("success"):
            print("\n" + "=" * 60)
            print("🎉 激活成功！")
            print("=" * 60)

            data = result.get("data", {})
            print(f"\n📋 激活信息:")
            print(f"   密钥: {data.get('license_key', 'N/A')}")
            print(f"   激活时间: {data.get('activated_at', 'N/A')}")
            print(f"   到期时间: {data.get('expire_at', 'N/A')}")
            print(f"   有效期: {data.get('days_remaining', 'N/A')} 天")

            # 激活成功后启动应用
            input("\n按回车键继续...")
            self.run()
        else:
            print(f"\n❌ 激活失败: {result.get('message', '未知错误')}")
            print("\n可能的原因:")
            print("  1. 激活服务器未启动")
            print("  2. 密钥无效或已被使用")
            print("  3. 网络连接问题")

    def show_trial_info(self):
        """显示试用信息（可选功能）"""
        print("\n" + "=" * 60)
        print("试用信息")
        print("=" * 60)
        print("\n本 Demo 版本不提供试用功能")
        print("请激活软件后使用完整功能")
        print("\n如需购买许可证，请联系:")
        print("  官网: https://example.com")
        print("  邮箱: support@example.com")

    def run(self):
        """运行应用程序主功能"""
        print("\n" + "=" * 60)
        print("应用程序运行中...")
        print("=" * 60)

        while True:
            print("\n主菜单:")
            print("1. 功能一")
            print("2. 功能二")
            print("3. 查看许可证状态")
            print("4. 关于")
            print("5. 退出")

            choice = input("\n请选择 (1-5): ").strip()

            if choice == "1":
                self.feature_one()
            elif choice == "2":
                self.feature_two()
            elif choice == "3":
                self.check_activation()
            elif choice == "4":
                self.show_about()
            elif choice == "5":
                print("\n感谢使用！再见 👋")
                break
            else:
                print("❌ 无效的选择")

    def feature_one(self):
        """功能一示例"""
        print("\n" + "-" * 60)
        print("功能一：数据处理")
        print("-" * 60)
        print("这是一个示例功能")
        print("在实际应用中，这里会是你的核心功能代码")
        print("\n✅ 功能执行完成")

    def feature_two(self):
        """功能二示例"""
        print("\n" + "-" * 60)
        print("功能二：报表生成")
        print("-" * 60)
        print("这是另一个示例功能")
        print("可以根据需要添加更多功能")
        print("\n✅ 功能执行完成")

    def show_about(self):
        """关于信息"""
        print("\n" + "=" * 60)
        print("关于")
        print("=" * 60)
        print(f"\n软件名称: {self.app_name}")
        print(f"版本号: {self.version}")
        print(f"机器ID: {self.license_client.machine_id}")
        print("\n许可证信息:")

        license_data = self.license_client.load_license()
        if license_data:
            print(f"  密钥: {license_data.get('license_key', 'N/A')}")
            print(f"  激活时间: {license_data.get('activated_at', 'N/A')}")
        else:
            print("  状态: 未激活")


class ApplicationWithTrial(Application):
    """带试用期的应用程序"""

    TRIAL_FILE = "trial.dat"
    TRIAL_DAYS = 7  # 7天试用期

    def check_activation(self):
        """检查激活状态（优先）或试用状态"""

        # 先检查是否已激活
        if super().check_activation():
            return True

        # 未激活，检查试用期
        print("\n未检测到有效许可证，检查试用期...")
        return self.check_trial()

    def check_trial(self):
        """检查试用期"""
        if not os.path.exists(self.TRIAL_FILE):
            # 首次运行，创建试用记录
            self.create_trial()
            return True

        try:
            with open(self.TRIAL_FILE, "r", encoding="utf-8") as f:
                trial_data = json.load(f)

            # 验证机器ID
            if trial_data.get("machine_id") != self.license_client.machine_id:
                print("⚠️  试用信息无效（机器标识不匹配）")
                return False

            # 计算试用期
            first_run = datetime.fromisoformat(trial_data["first_run"])
            days_used = (datetime.now() - first_run).days
            days_left = self.TRIAL_DAYS - days_used

            if days_left > 0:
                print(f"✅ 试用期剩余: {days_left} 天")
                return True
            else:
                print(f"❌ 试用期已结束")
                return False

        except Exception as e:
            print(f"❌ 读取试用信息失败: {str(e)}")
            return False

    def create_trial(self):
        """创建试用记录"""
        trial_data = {
            "first_run": datetime.now().isoformat(),
            "machine_id": self.license_client.machine_id,
            "trial_days": self.TRIAL_DAYS,
        }

        with open(self.TRIAL_FILE, "w", encoding="utf-8") as f:
            json.dump(trial_data, f, ensure_ascii=False, indent=2)

        print(f"✅ 已开始 {self.TRIAL_DAYS} 天试用期")
        print(
            f"   到期时间: {(datetime.now() + timedelta(days=self.TRIAL_DAYS)).strftime('%Y-%m-%d')}"
        )

    def show_trial_info(self):
        """显示试用信息"""
        print("\n" + "=" * 60)
        print("试用信息")
        print("=" * 60)

        if not os.path.exists(self.TRIAL_FILE):
            print(f"\n您有 {self.TRIAL_DAYS} 天的试用期")
            print("首次运行时将自动开始试用")
        else:
            try:
                with open(self.TRIAL_FILE, "r", encoding="utf-8") as f:
                    trial_data = json.load(f)

                first_run = datetime.fromisoformat(trial_data["first_run"])
                days_used = (datetime.now() - first_run).days
                days_left = self.TRIAL_DAYS - days_used

                print(f"\n试用期总天数: {self.TRIAL_DAYS} 天")
                print(f"已使用: {days_used} 天")
                print(f"剩余: {max(0, days_left)} 天")
                print(f"开始时间: {first_run.strftime('%Y-%m-%d %H:%M:%S')}")

                if days_left <= 0:
                    print("\n⚠️  试用期已结束，请激活软件以继续使用")

            except Exception as e:
                print(f"❌ 读取试用信息失败: {str(e)}")


def main():
    """主函数"""
    print("\n请选择运行模式:")
    print("1. 标准模式（需要激活）")
    print("2. 试用模式（7天试用期）")

    choice = input("\n请选择 (1-2): ").strip()

    if choice == "2":
        app = ApplicationWithTrial()
    else:
        app = Application()

    app.start()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n程序已中断")
    except Exception as e:
        print(f"\n❌ 发生错误: {str(e)}")
        import traceback

        traceback.print_exc()
