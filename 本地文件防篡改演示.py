"""
本地文件防篡改实现详解
使用数字签名验证文件完整性
"""

import json
import hashlib
import hmac
from datetime import datetime


class SecureLicenseStorage:
    """安全的许可证存储类 - 带签名验证"""

    # 密钥（实际应用中应该：1.更复杂 2.存储在代码中混淆 3.每个应用不同）
    SECRET_KEY = "my_super_secret_key_for_license_verification_2024"

    @staticmethod
    def sign_data(data):
        """
        对数据进行签名

        详细过程：
        1. 将数据转换为JSON字符串（规范化）
        2. 使用HMAC-SHA256算法 + 密钥生成签名
        3. 返回十六进制签名字符串

        Args:
            data: 要签名的数据（字典）

        Returns:
            str: 64位十六进制签名
        """
        # 第1步：将数据序列化为JSON字符串
        # ensure_ascii=False: 保持中文字符
        # sort_keys=True: 按键排序，确保相同数据生成相同字符串
        # separators: 去除多余空格，规范化格式
        json_string = json.dumps(
            data,
            ensure_ascii=False,
            sort_keys=True,
            separators=(",", ":"),  # 紧凑格式，无空格
        )

        print(f"[签名] 步骤1 - JSON字符串: {json_string[:100]}...")

        # 第2步：将字符串和密钥转换为字节
        message_bytes = json_string.encode("utf-8")
        key_bytes = SecureLicenseStorage.SECRET_KEY.encode("utf-8")

        print(f"[签名] 步骤2 - 数据字节长度: {len(message_bytes)}")
        print(f"[签名] 步骤2 - 密钥字节长度: {len(key_bytes)}")

        # 第3步：使用HMAC-SHA256生成签名
        # HMAC: Hash-based Message Authentication Code
        # 结合了哈希函数和密钥的消息认证码
        signature = hmac.new(
            key_bytes, message_bytes, hashlib.sha256  # 密钥  # 消息  # 哈希算法
        ).hexdigest()  # 转换为十六进制字符串

        print(f"[签名] 步骤3 - 生成签名: {signature}")

        return signature

    @staticmethod
    def save_license(license_data, filename="license_secure.dat"):
        """
        保存许可证文件并添加签名

        流程：
        1. 准备要保存的数据
        2. 计算数据的签名
        3. 将数据和签名一起保存
        """
        print("\n" + "=" * 70)
        print("保存许可证文件（带签名）")
        print("=" * 70)

        # 第1步：准备数据
        data_to_save = {
            "license_data": license_data,
            "saved_at": datetime.now().isoformat(),
        }

        print(f"\n原始数据:")
        print(json.dumps(data_to_save, ensure_ascii=False, indent=2))

        # 第2步：计算签名（只对 license_data 签名）
        print(f"\n计算签名...")
        signature = SecureLicenseStorage.sign_data(license_data)

        # 第3步：添加签名到数据中
        data_to_save["signature"] = signature

        # 第4步：保存到文件
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data_to_save, f, ensure_ascii=False, indent=2)

        print(f"\n✅ 文件已保存: {filename}")
        print(f"   签名: {signature}")

        return signature

    @staticmethod
    def load_and_verify_license(filename="license_secure.dat"):
        """
        读取许可证文件并验证签名

        流程：
        1. 读取文件
        2. 提取许可证数据和签名
        3. 重新计算签名
        4. 对比签名是否一致
        5. 返回验证结果
        """
        print("\n" + "=" * 70)
        print("读取并验证许可证文件")
        print("=" * 70)

        try:
            # 第1步：读取文件
            with open(filename, "r", encoding="utf-8") as f:
                file_data = json.load(f)

            print(f"\n文件内容:")
            print(json.dumps(file_data, ensure_ascii=False, indent=2)[:300] + "...")

            # 第2步：提取数据和签名
            license_data = file_data.get("license_data")
            stored_signature = file_data.get("signature")

            if not license_data or not stored_signature:
                print("❌ 文件格式错误：缺少必要字段")
                return None, False

            print(f"\n提取的签名: {stored_signature}")

            # 第3步：重新计算签名
            print(f"\n重新计算签名...")
            calculated_signature = SecureLicenseStorage.sign_data(license_data)

            # 第4步：对比签名
            print(f"\n签名对比:")
            print(f"  文件中的签名: {stored_signature}")
            print(f"  计算的签名:   {calculated_signature}")

            # 第5步：验证
            if stored_signature == calculated_signature:
                print(f"\n✅ 签名验证通过 - 文件未被篡改")
                return license_data, True
            else:
                print(f"\n❌ 签名验证失败 - 文件已被篡改！")
                return None, False

        except FileNotFoundError:
            print(f"❌ 文件不存在: {filename}")
            return None, False
        except Exception as e:
            print(f"❌ 读取失败: {str(e)}")
            return None, False


class TamperDetectionDemo:
    """篡改检测演示"""

    @staticmethod
    def demo_normal_flow():
        """演示正常流程（未篡改）"""
        print("\n" + "🟢 " * 35)
        print("场景1：正常流程 - 文件未被修改")
        print("🟢 " * 35)

        # 模拟许可证数据
        license_data = {
            "license_key": "DEMO-1234-5678-ABCD",
            "machine_id": "a1b2c3d4e5f6g7h8",
            "activated_at": "2025-10-29T10:30:00",
            "expire_at": "2026-10-29T10:30:00",
            "days_remaining": 365,
        }

        # 保存文件
        SecureLicenseStorage.save_license(license_data)

        # 读取并验证
        loaded_data, is_valid = SecureLicenseStorage.load_and_verify_license()

        if is_valid:
            print("\n" + "=" * 70)
            print("✅ 结果：验证通过，许可证有效")
            print(f"   剩余天数: {loaded_data['days_remaining']}")
            print("=" * 70)

        return is_valid

    @staticmethod
    def demo_tampered_file():
        """演示篡改场景"""
        print("\n" + "🔴 " * 35)
        print("场景2：文件被篡改 - 修改到期时间")
        print("🔴 " * 35)

        # 第1步：正常保存
        license_data = {
            "license_key": "DEMO-1234-5678-ABCD",
            "machine_id": "a1b2c3d4e5f6g7h8",
            "activated_at": "2025-10-29T10:30:00",
            "expire_at": "2026-10-29T10:30:00",
            "days_remaining": 365,
        }

        SecureLicenseStorage.save_license(license_data)

        # 第2步：模拟用户篡改文件
        print("\n" + "-" * 70)
        print("🔧 模拟攻击：用户手动修改文件内容")
        print("-" * 70)

        with open("license_secure.dat", "r", encoding="utf-8") as f:
            file_data = json.load(f)

        print(f"\n原始到期时间: {file_data['license_data']['expire_at']}")
        print(f"原始剩余天数: {file_data['license_data']['days_remaining']}")

        # 篡改数据
        file_data["license_data"]["expire_at"] = "2099-12-31T23:59:59"
        file_data["license_data"]["days_remaining"] = 99999

        print(f"\n篡改后到期时间: {file_data['license_data']['expire_at']}")
        print(f"篡改后剩余天数: {file_data['license_data']['days_remaining']}")
        print(f"⚠️  注意：签名未更新！")

        # 保存篡改后的文件（签名保持不变）
        with open("license_secure.dat", "w", encoding="utf-8") as f:
            json.dump(file_data, f, ensure_ascii=False, indent=2)

        print(f"\n篡改后的文件已保存")

        # 第3步：应用启动时验证
        print("\n" + "-" * 70)
        print("🔍 应用启动：验证许可证")
        print("-" * 70)

        loaded_data, is_valid = SecureLicenseStorage.load_and_verify_license()

        if not is_valid:
            print("\n" + "=" * 70)
            print("❌ 结果：检测到篡改，拒绝启动应用")
            print("=" * 70)

        return is_valid

    @staticmethod
    def demo_signature_analysis():
        """演示签名计算细节"""
        print("\n" + "🔵 " * 35)
        print("场景3：签名计算过程详解")
        print("🔵 " * 35)

        # 准备两组数据
        data1 = {"expire_at": "2026-10-29", "days": 365}
        data2 = {"expire_at": "2099-12-31", "days": 99999}  # 篡改后

        print(f"\n数据1（原始）:")
        print(f"  {data1}")

        print(f"\n步骤详解：")
        print(
            f"  1. JSON序列化: {json.dumps(data1, sort_keys=True, separators=(',', ':'))}"
        )

        sig1 = SecureLicenseStorage.sign_data(data1)
        print(f"  2. 签名结果: {sig1}")

        print(f"\n" + "-" * 70)

        print(f"\n数据2（篡改后）:")
        print(f"  {data2}")

        print(f"\n步骤详解：")
        print(
            f"  1. JSON序列化: {json.dumps(data2, sort_keys=True, separators=(',', ':'))}"
        )

        sig2 = SecureLicenseStorage.sign_data(data2)
        print(f"  2. 签名结果: {sig2}")

        print(f"\n" + "=" * 70)
        print(f"签名对比:")
        print(f"  原始数据签名: {sig1}")
        print(f"  篡改数据签名: {sig2}")
        print(f"  是否相同: {sig1 == sig2}")
        print(f"\n💡 结论：数据哪怕改一个字符，签名完全不同！")
        print("=" * 70)


# ============================================
# 运行演示
# ============================================

if __name__ == "__main__":
    demo = TamperDetectionDemo()

    # 场景1：正常流程
    demo.demo_normal_flow()

    input("\n按回车继续下一个场景...")

    # 场景2：篡改检测
    demo.demo_tampered_file()

    input("\n按回车继续下一个场景...")

    # 场景3：签名分析
    demo.demo_signature_analysis()

    print("\n" + "=" * 70)
    print("演示完成！")
    print("=" * 70)
    print(
        """
关键要点：
1. ✅ 保存时生成签名
2. ✅ 读取时验证签名
3. ✅ 数据被改 → 签名不匹配 → 检测到篡改
4. ✅ 使用密钥，攻击者无法伪造签名（除非知道密钥）

进阶防护：
- 🔒 将密钥混淆在代码中
- 🔒 使用RSA非对称加密（更安全）
- 🔒 结合在线验证
- 🔒 加密整个文件内容
    """
    )
