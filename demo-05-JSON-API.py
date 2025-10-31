# Flask 教程 - JSON API 和 RESTful 设计
# 学习如何创建返回 JSON 数据的 API

from flask import Flask, jsonify, request

app = Flask(__name__)

# 模拟数据库 - 使用列表存储数据
tasks = [
    {"id": 1, "title": "学习 Flask", "done": False},
    {"id": 2, "title": "写代码", "done": False},
    {"id": 3, "title": "喝咖啡", "done": True},
]


# 1. 返回 JSON 数据
@app.route("/")
def index():
    """API 首页 - 返回 JSON 格式的欢迎信息"""
    return jsonify(
        {
            "message": "Welcome to Flask API",
            "version": "1.0",
            "endpoints": {
                "GET /api/tasks": "获取所有任务",
                "GET /api/tasks/<id>": "获取单个任务",
                "POST /api/tasks": "创建新任务",
                "PUT /api/tasks/<id>": "更新任务",
                "DELETE /api/tasks/<id>": "删除任务",
            },
        }
    )


# 2. GET - 获取所有任务
@app.route("/api/tasks", methods=["GET"])
def get_tasks():
    """返回所有任务"""
    return jsonify({"success": True, "count": len(tasks), "tasks": tasks})


# 3. GET - 获取单个任务
@app.route("/api/tasks/<int:task_id>", methods=["GET"])
def get_task(task_id):
    """根据 ID 获取特定任务"""
    task = next((t for t in tasks if t["id"] == task_id), None)

    if task is None:
        return (
            jsonify({"success": False, "error": "Task not found"}),
            404,
        )  # 返回 404 状态码

    return jsonify({"success": True, "task": task})


# 4. POST - 创建新任务
@app.route("/api/tasks", methods=["POST"])
def create_task():
    """
    创建新任务
    期望的 JSON 格式：
    {
        "title": "任务标题"
    }
    """
    # 检查请求是否包含 JSON 数据
    if not request.json or "title" not in request.json:
        return (
            jsonify({"success": False, "error": "Missing title field"}),
            400,
        )  # 400 Bad Request

    # 创建新任务
    new_task = {
        "id": tasks[-1]["id"] + 1 if tasks else 1,
        "title": request.json["title"],
        "done": False,
    }
    tasks.append(new_task)

    return (
        jsonify({"success": True, "message": "Task created", "task": new_task}),
        201,
    )  # 201 Created


# 5. PUT - 更新任务
@app.route("/api/tasks/<int:task_id>", methods=["PUT"])
def update_task(task_id):
    """
    更新现有任务
    可以更新 title 和/或 done 字段
    """
    task = next((t for t in tasks if t["id"] == task_id), None)

    if task is None:
        return jsonify({"success": False, "error": "Task not found"}), 404

    if not request.json:
        return jsonify({"success": False, "error": "No data provided"}), 400

    # 更新字段
    if "title" in request.json:
        task["title"] = request.json["title"]
    if "done" in request.json:
        task["done"] = request.json["done"]

    return jsonify({"success": True, "message": "Task updated", "task": task})


# 6. DELETE - 删除任务
@app.route("/api/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    """删除指定的任务"""
    global tasks
    task = next((t for t in tasks if t["id"] == task_id), None)

    if task is None:
        return jsonify({"success": False, "error": "Task not found"}), 404

    tasks = [t for t in tasks if t["id"] != task_id]

    return jsonify({"success": True, "message": "Task deleted"})


# 7. 错误处理
@app.errorhandler(404)
def not_found(error):
    """自定义 404 错误响应"""
    return jsonify({"success": False, "error": "Resource not found"}), 404


@app.errorhandler(500)
def internal_error(error):
    """自定义 500 错误响应"""
    return jsonify({"success": False, "error": "Internal server error"}), 500


if __name__ == "__main__":
    print("\n=== Flask API 示例 ===")
    print("访问 http://127.0.0.1:5000/ 查看 API 文档")
    print("\n可以使用 curl 或 Postman 测试：")
    print("\n# 获取所有任务")
    print("curl http://127.0.0.1:5000/api/tasks")
    print("\n# 创建新任务")
    print("curl -X POST http://127.0.0.1:5000/api/tasks \\")
    print('  -H "Content-Type: application/json" \\')
    print('  -d \'{"title":"新任务"}\'')
    print("\n# 更新任务")
    print("curl -X PUT http://127.0.0.1:5000/api/tasks/1 \\")
    print('  -H "Content-Type: application/json" \\')
    print("  -d '{\"done\":true}'")
    print("\n# 删除任务")
    print("curl -X DELETE http://127.0.0.1:5000/api/tasks/1")
    print()

    app.run(debug=True, port=5000)
