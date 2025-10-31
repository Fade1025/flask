"""
Flask 密钥激活服务器
提供密钥验证和激活功能的API服务
"""

from flask import Flask, request, jsonify
from datetime import datetime, timedelta
import hashlib
import secrets
import json
import os

app = Flask(__name__)

# 数据存储文件
DATA_FILE = "licenses.json"


# 初始化许可证数据库
def init_database():
    """初始化许可证数据库"""
    if not os.path.exists(DATA_FILE):
        data = {
            "licenses": {
                # 示例密钥：DEMO-1234-5678-ABCD
                "DEMO-1234-5678-ABCD": {
                    "status": "unused",
                    "created_at": datetime.now().isoformat(),
                    "activated_at": None,
                    "machine_id": None,
                    "expire_days": 365,
                    "max_activations": 1,
                },
                # 测试密钥
                "TEST-AAAA-BBBB-CCCC": {
                    "status": "unused",
                    "created_at": datetime.now().isoformat(),
                    "activated_at": None,
                    "machine_id": None,
                    "expire_days": 30,
                    "max_activations": 1,
                },
            },
            "activations": {},
        }
        save_data(data)
        return data
    else:
        return load_data()


def load_data():
    """加载数据"""
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_data(data):
    """保存数据"""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def generate_license_key():
    """生成新的许可证密钥"""
    parts = []
    for _ in range(4):
        part = "".join(
            secrets.choice("ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789") for _ in range(4)
        )
        parts.append(part)
    return "-".join(parts)


@app.route("/")
def index():
    """首页"""
    return jsonify(
        {
            "service": "License Activation Server",
            "version": "1.0",
            "endpoints": {
                "activate": "/api/activate (POST)",
                "validate": "/api/validate (POST)",
                "generate": "/api/generate (POST)",
                "list": "/api/licenses (GET)",
            },
        }
    )


@app.route("/api/activate", methods=["POST"])
def activate():
    """
    激活许可证
    请求参数：
    - license_key: 许可证密钥
    - machine_id: 机器标识
    """
    data = request.get_json()

    if not data:
        return jsonify({"success": False, "message": "无效的请求数据"}), 400

    license_key = data.get("license_key", "").strip().upper()
    machine_id = data.get("machine_id", "").strip()

    if not license_key or not machine_id:
        return jsonify({"success": False, "message": "缺少必要参数"}), 400

    # 加载数据
    db = load_data()

    # 检查密钥是否存在
    if license_key not in db["licenses"]:
        return jsonify({"success": False, "message": "无效的许可证密钥"}), 404

    license_info = db["licenses"][license_key]

    # 检查密钥状态
    if license_info["status"] == "used":
        # 检查是否是同一台机器
        if license_info.get("machine_id") != machine_id:
            return jsonify({"success": False, "message": "此密钥已被其他机器激活"}), 403

        # 同一台机器，返回激活信息
        activation_id = db["activations"].get(license_key)
        activation = db["activations"].get(activation_id, {})

        return jsonify(
            {
                "success": True,
                "message": "已激活",
                "data": {
                    "license_key": license_key,
                    "activated_at": license_info["activated_at"],
                    "expire_at": activation.get("expire_at"),
                    "days_remaining": calculate_days_remaining(
                        activation.get("expire_at")
                    ),
                },
            }
        )

    if license_info["status"] == "expired":
        return jsonify({"success": False, "message": "此密钥已过期"}), 403

    # 激活密钥
    now = datetime.now()
    expire_at = (now + timedelta(days=license_info["expire_days"])).isoformat()
    activation_id = hashlib.md5(f"{license_key}{machine_id}{now}".encode()).hexdigest()

    # 更新许可证状态
    license_info["status"] = "used"
    license_info["activated_at"] = now.isoformat()
    license_info["machine_id"] = machine_id

    # 创建激活记录
    db["activations"][license_key] = {
        "activation_id": activation_id,
        "license_key": license_key,
        "machine_id": machine_id,
        "activated_at": now.isoformat(),
        "expire_at": expire_at,
    }

    # 保存数据
    save_data(db)

    return (
        jsonify(
            {
                "success": True,
                "message": "激活成功",
                "data": {
                    "activation_id": activation_id,
                    "license_key": license_key,
                    "activated_at": now.isoformat(),
                    "expire_at": expire_at,
                    "days_remaining": license_info["expire_days"],
                },
            }
        ),
        200,
    )


@app.route("/api/validate", methods=["POST"])
def validate():
    """
    验证许可证是否有效
    请求参数：
    - license_key: 许可证密钥
    - machine_id: 机器标识
    """
    data = request.get_json()

    if not data:
        return jsonify({"success": False, "message": "无效的请求数据"}), 400

    license_key = data.get("license_key", "").strip().upper()
    machine_id = data.get("machine_id", "").strip()

    if not license_key or not machine_id:
        return jsonify({"success": False, "message": "缺少必要参数"}), 400

    # 加载数据
    db = load_data()

    # 检查密钥是否存在
    if license_key not in db["licenses"]:
        return (
            jsonify({"success": False, "message": "无效的许可证密钥", "valid": False}),
            404,
        )

    license_info = db["licenses"][license_key]

    # 检查机器ID
    if license_info.get("machine_id") != machine_id:
        return (
            jsonify({"success": False, "message": "机器标识不匹配", "valid": False}),
            403,
        )

    # 检查激活状态
    if license_info["status"] != "used":
        return (
            jsonify({"success": False, "message": "许可证未激活", "valid": False}),
            403,
        )

    # 检查是否过期
    activation = db["activations"].get(license_key, {})
    expire_at = activation.get("expire_at")

    if expire_at:
        expire_date = datetime.fromisoformat(expire_at)
        if datetime.now() > expire_date:
            # 更新状态为过期
            license_info["status"] = "expired"
            save_data(db)
            return (
                jsonify({"success": False, "message": "许可证已过期", "valid": False}),
                403,
            )

        days_remaining = calculate_days_remaining(expire_at)
    else:
        days_remaining = 0

    return (
        jsonify(
            {
                "success": True,
                "message": "许可证有效",
                "valid": True,
                "data": {
                    "license_key": license_key,
                    "activated_at": license_info["activated_at"],
                    "expire_at": expire_at,
                    "days_remaining": days_remaining,
                },
            }
        ),
        200,
    )


@app.route("/api/generate", methods=["POST"])
def generate():
    """
    生成新的许可证密钥（管理员功能）
    请求参数：
    - expire_days: 有效期天数（默认365天）
    - admin_key: 管理员密钥（简单验证）
    """
    data = request.get_json() or {}

    # 简单的管理员验证（实际应用中应该使用更安全的方式）
    admin_key = data.get("admin_key", "")
    if admin_key != "admin123":
        return jsonify({"success": False, "message": "无权限"}), 403

    expire_days = data.get("expire_days", 365)

    # 生成新密钥
    new_key = generate_license_key()

    # 加载数据
    db = load_data()

    # 添加新许可证
    db["licenses"][new_key] = {
        "status": "unused",
        "created_at": datetime.now().isoformat(),
        "activated_at": None,
        "machine_id": None,
        "expire_days": expire_days,
        "max_activations": 1,
    }

    # 保存数据
    save_data(db)

    return (
        jsonify(
            {
                "success": True,
                "message": "生成成功",
                "data": {
                    "license_key": new_key,
                    "expire_days": expire_days,
                    "created_at": datetime.now().isoformat(),
                },
            }
        ),
        201,
    )


@app.route("/api/licenses", methods=["GET"])
def list_licenses():
    """
    列出所有许可证（管理员功能）
    """
    admin_key = request.args.get("admin_key", "")
    if admin_key != "admin123":
        return jsonify({"success": False, "message": "无权限"}), 403

    db = load_data()

    return jsonify(
        {
            "success": True,
            "data": {"total": len(db["licenses"]), "licenses": db["licenses"]},
        }
    )


def calculate_days_remaining(expire_at):
    """计算剩余天数"""
    if not expire_at:
        return 0
    expire_date = datetime.fromisoformat(expire_at)
    remaining = (expire_date - datetime.now()).days
    return max(0, remaining)


if __name__ == "__main__":
    # 初始化数据库
    init_database()

    print("=" * 60)
    print("🔐 Flask 密钥激活服务器")
    print("=" * 60)
    print("\n📌 可用的测试密钥：")
    print("   - DEMO-1234-5678-ABCD (365天有效期)")
    print("   - TEST-AAAA-BBBB-CCCC (30天有效期)")
    print("\n📌 管理员密钥：admin123")
    print("\n🚀 服务器启动中...")
    print("=" * 60)

    app.run(debug=True, host="127.0.0.1", port=5000)
