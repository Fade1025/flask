# Flask 学习指南 🚀

欢迎来到 Flask 学习之旅！这个仓库包含了从零开始学习 Flask 的完整教程。

## 📚 学习路径

### 第一步：基础入门

**文件：`demo-01.py`**

- ✅ 安装 Flask
- ✅ 创建第一个 Flask 应用
- ✅ 理解路由的概念
- ✅ 运行开发服务器

**运行方式：**

```bash
python3 demo-01.py
```

然后访问：http://127.0.0.1:5000/

---

### 第二步：路由和 URL 参数

**文件：`demo-02-路由参数.py`**

**学习内容：**

- 动态路由
- URL 参数类型（string, int, float, path）
- 多参数路由

**运行方式：**

```bash
python3 demo-02-路由参数.py
```

**示例 URL：**

- http://127.0.0.1:5000/user/张三
- http://127.0.0.1:5000/post/123
- http://127.0.0.1:5000/price/99.99

---

### 第三步：HTTP 方法

**文件：`demo-03-HTTP方法.py`**

**学习内容：**

- GET 请求（获取数据）
- POST 请求（提交表单）
- 处理表单数据
- 请求对象的使用

**运行方式：**

```bash
python3 demo-03-HTTP方法.py
```

**要点：**

- `request.args` - 获取 GET 参数
- `request.form` - 获取 POST 表单数据
- `request.method` - 获取请求方法

---

### 第四步：模板引擎

**文件：`demo-04-模板.py`**

**学习内容：**

- Jinja2 模板语法
- 变量渲染 `{{ variable }}`
- 控制结构 `{% if %}`, `{% for %}`
- 模板过滤器（filters）

**运行方式：**

```bash
python3 demo-04-模板.py
```

**Jinja2 语法速查：**

```jinja2
{{ name }}              # 输出变量
{{ name|upper }}        # 使用过滤器
{% if condition %}      # 条件判断
{% for item in list %}  # 循环
{{ loop.index }}        # 循环索引
```

---

### 第五步：JSON API 开发

**文件：`demo-05-JSON-API.py`**

**学习内容：**

- RESTful API 设计
- JSON 数据处理
- HTTP 状态码
- CRUD 操作（增删改查）

**运行方式：**

```bash
python3 demo-05-JSON-API.py
```

**API 测试命令：**

```bash
# 获取所有任务
curl http://127.0.0.1:5000/api/tasks

# 创建新任务
curl -X POST http://127.0.0.1:5000/api/tasks \
  -H "Content-Type: application/json" \
  -d '{"title":"学习Python"}'

# 更新任务
curl -X PUT http://127.0.0.1:5000/api/tasks/1 \
  -H "Content-Type: application/json" \
  -d '{"done":true}'

# 删除任务
curl -X DELETE http://127.0.0.1:5000/api/tasks/1
```

---

## 🛠️ 环境要求

- Python 3.7+
- Flask 2.0+

## 📦 安装依赖

```bash
pip3 install flask
```

## 💡 学习建议

1. **按顺序学习**：从 demo-01 开始，逐步推进
2. **动手实践**：每个示例都要亲自运行并修改
3. **理解概念**：不要死记硬背，理解每个功能的用途
4. **做笔记**：记录重要的概念和遇到的问题
5. **尝试扩展**：在示例基础上添加自己的功能

## 🎯 下一步学习方向

完成这 5 个示例后，你可以继续学习：

- 📁 **文件上传** - 处理用户上传的文件
- 🗄️ **数据库集成** - 使用 SQLAlchemy 或 Flask-SQLAlchemy
- 🔐 **用户认证** - 登录、注册、会话管理
- 📧 **表单验证** - 使用 Flask-WTF
- 🌐 **蓝图（Blueprints）** - 大型应用的模块化
- 🔒 **安全性** - CSRF 保护、密码加密
- 📊 **数据库迁移** - Flask-Migrate
- 🚀 **部署** - 将应用部署到生产环境

## 📖 推荐资源

- [Flask 官方文档](https://flask.palletsprojects.com/)（英文）
- [Flask 中文文档](https://dormousehole.readthedocs.io/)
- [Miguel Grinberg 的 Flask 教程](https://blog.miguelgrinberg.com/post/the-flask-mega-tutorial-part-i-hello-world)

## ❓ 常见问题

### 1. 如何停止 Flask 服务器？

按 `Ctrl + C`

### 2. 为什么修改代码后没有生效？

确保 `debug=True`，这样会自动重载代码

### 3. 端口 5000 被占用怎么办？

修改 `app.run(port=5001)` 使用其他端口

### 4. 如何查看所有路由？

在应用启动后，Flask 会在控制台显示所有可用的路由

---

## 📝 练习建议

完成每个示例后，尝试以下练习：

### Demo-01 练习

- [ ] 添加 `/hello/<name>` 路由，显示个性化问候
- [ ] 创建一个 `/time` 路由，显示当前时间

### Demo-02 练习

- [ ] 创建一个计算器路由 `/calc/<int:a>/<string:op>/<int:b>`
- [ ] 添加参数验证，确保操作符有效

### Demo-03 练习

- [ ] 创建一个留言板，支持提交和查看留言
- [ ] 添加参数验证和错误提示

### Demo-04 练习

- [ ] 创建一个个人简历页面，使用模板显示
- [ ] 添加 CSS 样式美化页面

### Demo-05 练习

- [ ] 扩展 API，添加任务分类功能
- [ ] 添加搜索和过滤功能
- [ ] 实现任务的分页功能

---

祝你学习愉快！如果有问题，随时查阅文档或搜索解决方案。💪

**记住：最好的学习方式就是动手实践！** 🎉
