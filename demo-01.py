# Flask 入门教程 - 第一个应用
# 这是最简单的 Flask 应用示例

from flask import Flask

# 创建 Flask 应用实例
# __name__ 参数帮助 Flask 知道在哪里查找资源
app = Flask(__name__)


# 使用 @app.route() 装饰器定义路由
# 当用户访问根路径 '/' 时，会执行下面的函数
@app.route("/")
def hello():
    """主页路由 - 返回欢迎信息"""
    return "<h1>欢迎来到 Flask 世界！</h1><p>这是你的第一个 Flask 应用 🎉</p>"


# 添加另一个路由示例
@app.route("/about")
def about():
    """关于页面"""
    return "<h1>关于页面</h1><p>这是一个 Flask 学习项目</p>"


# 运行应用
if __name__ == "__main__":
    # debug=True 开启调试模式，代码修改后会自动重载
    app.run(debug=True, port=5000)
