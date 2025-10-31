# Flask 教程 - 路由参数和动态URL
# 学习如何使用动态路由和URL参数

from flask import Flask

app = Flask(__name__)


# 1. 基础路由（静态）
@app.route("/")
def home():
    return "<h1>路由参数学习</h1><p>访问 /user/你的名字 试试</p>"


# 2. 动态路由 - 字符串参数
@app.route("/user/<username>")
def show_user(username):
    """
    <username> 表示这是一个动态部分
    URL中的值会作为参数传递给函数
    """
    return f"<h1>用户：{username}</h1><p>你好，{username}！</p>"


# 3. 指定参数类型 - 整数
@app.route("/post/<int:post_id>")
def show_post(post_id):
    """
    <int:post_id> 表示只接受整数
    如果传入非整数，会返回404错误
    """
    return f"<h1>文章 ID: {post_id}</h1><p>这是第 {post_id} 篇文章</p>"


# 4. 浮点数类型
@app.route("/price/<float:amount>")
def show_price(amount):
    """支持浮点数参数"""
    return f"<h1>价格：¥ {amount:.2f}</h1>"


# 5. 路径类型（可以包含斜杠）
@app.route("/path/<path:subpath>")
def show_path(subpath):
    """
    path 类型可以匹配包含斜杠的路径
    例如：/path/foo/bar/baz
    """
    return f"<h1>子路径：{subpath}</h1>"


# 6. 多个参数
@app.route("/user/<username>/post/<int:post_id>")
def user_post(username, post_id):
    """一个路由可以有多个动态参数"""
    return f"<h1>{username} 的第 {post_id} 篇文章</h1>"


if __name__ == "__main__":
    print("\n可用的路由示例：")
    print("- http://127.0.0.1:5000/")
    print("- http://127.0.0.1:5000/user/张三")
    print("- http://127.0.0.1:5000/post/123")
    print("- http://127.0.0.1:5000/price/99.99")
    print("- http://127.0.0.1:5000/path/folder/subfolder/file.txt")
    print("- http://127.0.0.1:5000/user/李四/post/5\n")

    app.run(debug=True, port=5000)
