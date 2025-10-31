# Flask 教程 - HTTP 方法（GET, POST 等）
# 学习如何处理不同的HTTP请求方法

from flask import Flask, request, render_template_string

app = Flask(__name__)


# 1. 默认只支持 GET 方法
@app.route("/")
def index():
    return """
    <h1>HTTP 方法学习</h1>
    <h2>1. 发送 GET 请求</h2>
    <form action="/search" method="get">
        <input type="text" name="q" placeholder="搜索关键词">
        <button type="submit">GET 搜索</button>
    </form>
    
    <h2>2. 发送 POST 请求</h2>
    <form action="/login" method="post">
        <input type="text" name="username" placeholder="用户名"><br>
        <input type="password" name="password" placeholder="密码"><br>
        <button type="submit">POST 登录</button>
    </form>
    
    <h2>3. 混合方法</h2>
    <form action="/submit" method="post">
        <input type="text" name="data" placeholder="数据">
        <button type="submit">提交</button>
    </form>
    <a href="/submit">查看数据（GET）</a>
    """


# 2. GET 请求 - 通常用于获取数据
@app.route("/search")
def search():
    """
    GET 请求的参数在 URL 中
    使用 request.args 获取
    """
    query = request.args.get("q", "")  # 第二个参数是默认值
    return f'<h1>搜索结果</h1><p>你搜索了：{query}</p><a href="/">返回</a>'


# 3. POST 请求 - 通常用于提交数据
@app.route("/login", methods=["POST"])
def login():
    """
    只接受 POST 请求
    使用 request.form 获取表单数据
    """
    username = request.form.get("username", "")
    password = request.form.get("password", "")

    # 这里只是演示，实际应用中不要这样处理密码！
    if username == "admin" and password == "123456":
        return f'<h1>登录成功！</h1><p>欢迎，{username}！</p><a href="/">返回</a>'
    else:
        return '<h1>登录失败</h1><p>用户名或密码错误</p><a href="/">返回</a>'


# 4. 同时支持多种方法
@app.route("/submit", methods=["GET", "POST"])
def submit():
    """
    根据请求方法执行不同的逻辑
    request.method 获取当前请求的方法
    """
    if request.method == "POST":
        data = request.form.get("data", "")
        return f'<h1>已提交</h1><p>你提交的数据：{data}</p><a href="/">返回</a>'
    else:  # GET
        return '<h1>查看页面</h1><p>使用 GET 收集数据</p><a href="/">返回</a>'


# 5. 获取请求的其他信息
@app.route("/info")
def request_info():
    """显示请求的详细信息"""
    info = f"""
    <h1>请求信息</h1>
    <ul>
        <li><b>方法：</b>{request.method}</li>
        <li><b>URL：</b>{request.url}</li>
        <li><b>路径：</b>{request.path}</li>
        <li><b>User-Agent：</b>{request.user_agent}</li>
        <li><b>IP 地址：</b>{request.remote_addr}</li>
    </ul>
    <a href="/">返回</a>
    """
    return info


if __name__ == "__main__":
    print("\n访问 http://127.0.0.1:5000/ 开始学习\n")
    app.run(debug=True, port=5000)
