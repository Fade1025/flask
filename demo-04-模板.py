# Flask 教程 - 模板引擎（Jinja2）
# 学习如何使用模板来分离HTML和Python代码

from flask import Flask, render_template_string
from datetime import datetime

app = Flask(__name__)


# 1. 简单的模板渲染
@app.route("/")
def index():
    # 使用三引号定义 HTML 模板
    template = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Flask 模板学习</title>
        <style>
            body { font-family: Arial; margin: 40px; }
            a { display: block; margin: 10px 0; padding: 10px; 
                background: #007bff; color: white; text-decoration: none; 
                border-radius: 5px; width: 200px; text-align: center; }
            a:hover { background: #0056b3; }
        </style>
    </head>
    <body>
        <h1>Flask 模板学习</h1>
        <p>点击下面的链接查看不同的示例：</p>
        <a href="/hello/张三">问候示例</a>
        <a href="/list">列表示例</a>
        <a href="/condition">条件示例</a>
        <a href="/loop">循环示例</a>
    </body>
    </html>
    """
    return render_template_string(template)


# 2. 传递变量到模板
@app.route("/hello/<name>")
def hello(name):
    template = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>问候 {{ name }}</title>
    </head>
    <body>
        <h1>你好，{{ name }}！</h1>
        <p>当前时间：{{ current_time }}</p>
        <p>{{ name }} 的长度是 {{ name|length }} 个字符</p>
        <p>大写：{{ name|upper }}</p>
        <a href="/">返回首页</a>
    </body>
    </html>
    """
    return render_template_string(
        template, name=name, current_time=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    )


# 3. 在模板中使用列表
@app.route("/list")
def show_list():
    template = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>列表示例</title>
    </head>
    <body>
        <h1>编程语言列表</h1>
        <ul>
        {% for lang in languages %}
            <li>{{ lang }}</li>
        {% endfor %}
        </ul>
        
        <h2>带索引的列表</h2>
        <ol>
        {% for lang in languages %}
            <li>第 {{ loop.index }} 个：{{ lang }}</li>
        {% endfor %}
        </ol>
        <a href="/">返回首页</a>
    </body>
    </html>
    """
    languages = ["Python", "JavaScript", "Java", "C++", "Go", "Rust"]
    return render_template_string(template, languages=languages)


# 4. 条件语句
@app.route("/condition")
def condition():
    template = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>条件示例</title>
    </head>
    <body>
        <h1>用户信息</h1>
        
        {% if user.is_admin %}
            <p style="color: red;">🔴 管理员用户</p>
            <p>你有完全的访问权限</p>
        {% elif user.is_logged_in %}
            <p style="color: green;">✅ 已登录</p>
            <p>欢迎回来，{{ user.name }}！</p>
        {% else %}
            <p style="color: gray;">👤 游客</p>
            <p>请先登录</p>
        {% endif %}
        
        <h2>年龄检查</h2>
        {% if user.age >= 18 %}
            <p>✅ 你已成年</p>
        {% else %}
            <p>❌ 未成年用户</p>
        {% endif %}
        
        <a href="/">返回首页</a>
    </body>
    </html>
    """
    user = {"name": "张三", "age": 25, "is_logged_in": True, "is_admin": True}
    return render_template_string(template, user=user)


# 5. 复杂的循环示例
@app.route("/loop")
def loop_example():
    template = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>循环示例</title>
        <style>
            table { border-collapse: collapse; width: 100%; }
            th, td { border: 1px solid #ddd; padding: 8px; text-align: left; }
            th { background-color: #4CAF50; color: white; }
            tr:nth-child(even) { background-color: #f2f2f2; }
        </style>
    </head>
    <body>
        <h1>学生成绩表</h1>
        <table>
            <tr>
                <th>序号</th>
                <th>姓名</th>
                <th>分数</th>
                <th>等级</th>
            </tr>
            {% for student in students %}
            <tr>
                <td>{{ loop.index }}</td>
                <td>{{ student.name }}</td>
                <td>{{ student.score }}</td>
                <td>
                    {% if student.score >= 90 %}
                        优秀 🌟
                    {% elif student.score >= 80 %}
                        良好 👍
                    {% elif student.score >= 60 %}
                        及格 ✓
                    {% else %}
                        不及格 ✗
                    {% endif %}
                </td>
            </tr>
            {% endfor %}
        </table>
        <a href="/">返回首页</a>
    </body>
    </html>
    """
    students = [
        {"name": "张三", "score": 95},
        {"name": "李四", "score": 87},
        {"name": "王五", "score": 72},
        {"name": "赵六", "score": 55},
    ]
    return render_template_string(template, students=students)


if __name__ == "__main__":
    print("\n访问 http://127.0.0.1:5000/ 开始学习模板\n")
    app.run(debug=True, port=5000)
