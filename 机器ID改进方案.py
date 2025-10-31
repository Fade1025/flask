"""
改进的机器唯一标识生成方案
使用更稳定的硬件信息，减少误报
"""

import hashlib
import platform
import uuid
import subprocess
import os


class ImprovedMachineID:
    """改进的机器ID生成器"""

    @staticmethod
    def get_stable_machine_id():
        """
        生成更稳定的机器唯一标识
        优先使用不易变化的硬件信息
        """
        components = []

        # 1. CPU信息（最稳定）
        cpu_info = ImprovedMachineID._get_cpu_info()
        if cpu_info:
            components.append(cpu_info)

        # 2. 主板UUID（非常稳定）
        board_uuid = ImprovedMachineID._get_board_uuid()
        if board_uuid:
            components.append(board_uuid)

        # 3. 硬盘序列号（稳定）
        disk_serial = ImprovedMachineID._get_disk_serial()
        if disk_serial:
            components.append(disk_serial)

        # 4. MAC地址（备用）
        mac = ImprovedMachineID._get_mac_address()
        components.append(mac)

        # 5. 系统信息（参考）
        system = platform.system()
        machine = platform.machine()
        components.extend([system, machine])

        # 组合并生成ID
        unique_string = "-".join(filter(None, components))
        machine_id = hashlib.sha256(unique_string.encode()).hexdigest()[:32]

        return machine_id

    @staticmethod
    def _get_cpu_info():
        """获取CPU信息"""
        system = platform.system()

        try:
            if system == "Darwin":  # macOS
                result = subprocess.run(
                    ["sysctl", "-n", "machdep.cpu.brand_string"],
                    capture_output=True,
                    text=True,
                    timeout=2,
                )
                return result.stdout.strip()

            elif system == "Linux":
                with open("/proc/cpuinfo", "r") as f:
                    for line in f:
                        if "model name" in line:
                            return line.split(":")[1].strip()

            elif system == "Windows":
                result = subprocess.run(
                    ["wmic", "cpu", "get", "ProcessorId"],
                    capture_output=True,
                    text=True,
                    timeout=2,
                )
                lines = result.stdout.strip().split("\n")
                if len(lines) > 1:
                    return lines[1].strip()
        except:
            pass

        return None

    @staticmethod
    def _get_board_uuid():
        """获取主板UUID（最稳定的标识）"""
        system = platform.system()

        try:
            if system == "Darwin":  # macOS
                result = subprocess.run(
                    ["ioreg", "-rd1", "-c", "IOPlatformExpertDevice"],
                    capture_output=True,
                    text=True,
                    timeout=2,
                )
                for line in result.stdout.split("\n"):
                    if "IOPlatformUUID" in line:
                        uuid = line.split('"')[3]
                        return uuid

            elif system == "Linux":
                # 需要 root 权限
                if os.path.exists("/sys/class/dmi/id/product_uuid"):
                    with open("/sys/class/dmi/id/product_uuid", "r") as f:
                        return f.read().strip()

            elif system == "Windows":
                result = subprocess.run(
                    ["wmic", "csproduct", "get", "UUID"],
                    capture_output=True,
                    text=True,
                    timeout=2,
                )
                lines = result.stdout.strip().split("\n")
                if len(lines) > 1:
                    return lines[1].strip()
        except:
            pass

        return None

    @staticmethod
    def _get_disk_serial():
        """获取主硬盘序列号"""
        system = platform.system()

        try:
            if system == "Darwin":  # macOS
                result = subprocess.run(
                    ["diskutil", "info", "/"], capture_output=True, text=True, timeout=2
                )
                for line in result.stdout.split("\n"):
                    if "Volume UUID" in line or "Disk / Partition UUID" in line:
                        return line.split(":")[1].strip()

            elif system == "Linux":
                result = subprocess.run(
                    ["lsblk", "-d", "-o", "SERIAL"],
                    capture_output=True,
                    text=True,
                    timeout=2,
                )
                lines = result.stdout.strip().split("\n")
                if len(lines) > 1:
                    return lines[1].strip()

            elif system == "Windows":
                result = subprocess.run(
                    ["wmic", "diskdrive", "get", "SerialNumber"],
                    capture_output=True,
                    text=True,
                    timeout=2,
                )
                lines = result.stdout.strip().split("\n")
                if len(lines) > 1:
                    return lines[1].strip()
        except:
            pass

        return None

    @staticmethod
    def _get_mac_address():
        """获取MAC地址"""
        mac = uuid.getnode()
        mac_str = ":".join(
            [
                "{:02x}".format((mac >> elements) & 0xFF)
                for elements in range(0, 8 * 6, 8)
            ][::-1]
        )
        return mac_str


class FlexibleMachineID:
    """
    灵活的机器ID生成器
    支持配置允许的变化容忍度
    """

    @staticmethod
    def get_machine_id(tolerance_level="medium"):
        """
        生成机器ID，支持不同的容忍度

        Args:
            tolerance_level: 容忍度级别
                - "strict": 严格模式，任何变化都导致ID改变
                - "medium": 中等模式，允许主机名变化（推荐）
                - "loose": 宽松模式，只使用硬件信息
        """
        components = []

        # 核心硬件信息（所有模式都使用）
        board_uuid = ImprovedMachineID._get_board_uuid()
        if board_uuid:
            components.append(board_uuid)

        disk_serial = ImprovedMachineID._get_disk_serial()
        if disk_serial:
            components.append(disk_serial)

        cpu_info = ImprovedMachineID._get_cpu_info()
        if cpu_info:
            components.append(cpu_info)

        # 根据容忍度添加其他信息
        if tolerance_level == "strict":
            # 严格模式：包含所有信息
            mac = ImprovedMachineID._get_mac_address()
            hostname = platform.node()
            components.extend([mac, hostname])

        elif tolerance_level == "medium":
            # 中等模式：包含MAC，不包含主机名
            mac = ImprovedMachineID._get_mac_address()
            components.append(mac)

        # loose模式：只使用上面的硬件信息

        # 系统信息作为参考
        system = platform.system()
        machine = platform.machine()
        components.extend([system, machine])

        # 生成ID
        unique_string = "-".join(filter(None, components))
        machine_id = hashlib.sha256(unique_string.encode()).hexdigest()[:32]

        return machine_id


class MachineIDWithFallback:
    """
    带降级策略的机器ID生成器
    优先使用稳定信息，逐步降级
    """

    CACHE_FILE = ".machine_id_cache"

    @staticmethod
    def get_or_create_machine_id():
        """
        获取或创建机器ID
        1. 尝试从缓存读取
        2. 验证缓存是否仍然有效
        3. 如果无效，生成新ID
        """
        cached_id = MachineIDWithFallback._load_cached_id()

        if cached_id:
            # 验证缓存的ID是否仍然匹配
            if MachineIDWithFallback._validate_cached_id(cached_id):
                print("✅ 使用缓存的机器ID")
                return cached_id
            else:
                print("⚠️  缓存的机器ID已失效，重新生成")

        # 生成新ID
        new_id = FlexibleMachineID.get_machine_id(tolerance_level="medium")

        # 保存到缓存
        MachineIDWithFallback._save_cached_id(new_id)

        return new_id

    @staticmethod
    def _load_cached_id():
        """从缓存文件加载ID"""
        if not os.path.exists(MachineIDWithFallback.CACHE_FILE):
            return None

        try:
            with open(MachineIDWithFallback.CACHE_FILE, "r") as f:
                import json

                data = json.load(f)
                return data.get("machine_id")
        except:
            return None

    @staticmethod
    def _save_cached_id(machine_id):
        """保存ID到缓存"""
        import json
        from datetime import datetime

        data = {
            "machine_id": machine_id,
            "created_at": datetime.now().isoformat(),
            "board_uuid": ImprovedMachineID._get_board_uuid(),
            "disk_serial": ImprovedMachineID._get_disk_serial(),
        }

        with open(MachineIDWithFallback.CACHE_FILE, "w") as f:
            json.dump(data, f, indent=2)

    @staticmethod
    def _validate_cached_id(cached_id):
        """
        验证缓存的ID是否仍然有效
        检查核心硬件信息是否变化
        """
        try:
            with open(MachineIDWithFallback.CACHE_FILE, "r") as f:
                import json

                data = json.load(f)

            # 检查主板UUID
            board_uuid = ImprovedMachineID._get_board_uuid()
            if board_uuid and data.get("board_uuid") != board_uuid:
                return False

            # 检查硬盘序列号
            disk_serial = ImprovedMachineID._get_disk_serial()
            if disk_serial and data.get("disk_serial") != disk_serial:
                return False

            return True
        except:
            return False


# ============================================
# 测试和演示
# ============================================


def demo():
    """演示不同的机器ID生成方式"""

    print("=" * 70)
    print("机器唯一标识生成方案对比")
    print("=" * 70)

    print("\n【方案1】原始方案（demo-06中使用的）")
    print("-" * 70)
    mac = ":".join(
        [
            "{:02x}".format((uuid.getnode() >> elements) & 0xFF)
            for elements in range(0, 8 * 6, 8)
        ][::-1]
    )
    hostname = platform.node()
    system = platform.system()
    machine = platform.machine()
    original_string = f"{mac}-{hostname}-{system}-{machine}"
    original_id = hashlib.sha256(original_string.encode()).hexdigest()[:32]

    print(f"组成: MAC + 主机名 + 系统 + 架构")
    print(f"MAC地址: {mac}")
    print(f"主机名: {hostname}")
    print(f"系统: {system}")
    print(f"架构: {machine}")
    print(f"生成的ID: {original_id}")
    print(f"\n⚠️  风险: 修改主机名会导致ID变化")

    print("\n" + "=" * 70)
    print("【方案2】改进方案（推荐）")
    print("-" * 70)
    improved_id = ImprovedMachineID.get_stable_machine_id()
    print(f"组成: 主板UUID + 硬盘序列号 + CPU + MAC + 系统")
    print(
        f"CPU: {ImprovedMachineID._get_cpu_info()[:50] if ImprovedMachineID._get_cpu_info() else 'N/A'}..."
    )
    print(f"主板UUID: {ImprovedMachineID._get_board_uuid()}")
    print(f"硬盘序列号: {ImprovedMachineID._get_disk_serial()}")
    print(f"生成的ID: {improved_id}")
    print(f"\n✅ 优势: 使用硬件信息，不受主机名影响")

    print("\n" + "=" * 70)
    print("【方案3】灵活方案 - 中等容忍度（最推荐）")
    print("-" * 70)
    flexible_id = FlexibleMachineID.get_machine_id(tolerance_level="medium")
    print(f"组成: 主板UUID + 硬盘序列号 + CPU + MAC + 系统")
    print(f"容忍度: 允许主机名变化")
    print(f"生成的ID: {flexible_id}")
    print(f"\n✅ 优势: 平衡稳定性和唯一性")

    print("\n" + "=" * 70)
    print("【方案4】带缓存的方案（企业级）")
    print("-" * 70)
    cached_id = MachineIDWithFallback.get_or_create_machine_id()
    print(f"生成的ID: {cached_id}")
    print(f"\n✅ 优势: 首次生成后缓存，只在硬件变化时更新")

    print("\n" + "=" * 70)
    print("稳定性对比")
    print("=" * 70)

    scenarios = [
        ("修改主机名", "❌", "✅", "✅", "✅"),
        ("更换网卡", "❌", "⚠️", "⚠️", "✅"),
        ("更换硬盘", "✅", "❌", "❌", "⚠️"),
        ("更换主板", "✅", "❌", "❌", "❌"),
        ("虚拟机克隆", "❌", "⚠️", "⚠️", "⚠️"),
    ]

    print(
        f"\n{'场景':<15} {'原始方案':<10} {'改进方案':<10} {'灵活方案':<10} {'缓存方案':<10}"
    )
    print("-" * 70)
    for scenario, s1, s2, s3, s4 in scenarios:
        print(f"{scenario:<15} {s1:<10} {s2:<10} {s3:<10} {s4:<10}")

    print("\n图例:")
    print("  ✅ ID保持不变")
    print("  ⚠️  可能变化")
    print("  ❌ ID肯定变化")

    print("\n" + "=" * 70)
    print("推荐方案")
    print("=" * 70)
    print(
        """
1. 普通应用: 使用「灵活方案 - 中等容忍度」
   - 允许用户修改主机名
   - 硬件更换时需要重新激活（合理）

2. 企业应用: 使用「带缓存的方案」
   - 首次生成后持久化
   - 只在核心硬件变化时要求重新激活
   - 提供最佳用户体验

3. 高安全应用: 使用「改进方案」或「严格模式」
   - 任何变化都需要验证
   - 防止滥用
    """
    )


if __name__ == "__main__":
    demo()
