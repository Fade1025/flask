# 🔐 Flask 密钥激活系统使用指南

## 📋 系统概述

这是一个完整的软件密钥激活系统示例，包含：

1. **服务器端** (`demo-06-激活服务器.py`): Flask REST API 服务器，提供密钥验证和激活功能
2. **客户端** (`demo-06-客户端程序.py`): 本地程序，通过 HTTP 请求连接服务器进行激活

## 🚀 快速开始

### 第一步：启动服务器

```bash
# 在终端1中运行
python demo-06-激活服务器.py
```

服务器将在 `http://127.0.0.1:5000` 启动

### 第二步：运行客户端程序

```bash
# 在终端2中运行（保持服务器运行）
python demo-06-客户端程序.py
```

### 第三步：测试激活

1. 选择 `1` - 激活软件
2. 输入测试密钥：`DEMO-1234-5678-ABCD` 或 `TEST-AAAA-BBBB-CCCC`
3. 查看激活结果

## 🔑 测试密钥

系统预置了两个测试密钥：

| 密钥                  | 有效期 | 状态   |
| --------------------- | ------ | ------ |
| `DEMO-1234-5678-ABCD` | 365 天 | 未使用 |
| `TEST-AAAA-BBBB-CCCC` | 30 天  | 未使用 |

## 📡 API 接口说明

### 1. 激活许可证

**端点**: `POST /api/activate`

**请求体**:

```json
{
  "license_key": "DEMO-1234-5678-ABCD",
  "machine_id": "机器唯一标识"
}
```

**响应示例**:

```json
{
  "success": true,
  "message": "激活成功",
  "data": {
    "activation_id": "abc123...",
    "license_key": "DEMO-1234-5678-ABCD",
    "activated_at": "2025-10-29T10:30:00",
    "expire_at": "2026-10-29T10:30:00",
    "days_remaining": 365
  }
}
```

### 2. 验证许可证

**端点**: `POST /api/validate`

**请求体**:

```json
{
  "license_key": "DEMO-1234-5678-ABCD",
  "machine_id": "机器唯一标识"
}
```

**响应示例**:

```json
{
  "success": true,
  "message": "许可证有效",
  "valid": true,
  "data": {
    "license_key": "DEMO-1234-5678-ABCD",
    "activated_at": "2025-10-29T10:30:00",
    "expire_at": "2026-10-29T10:30:00",
    "days_remaining": 365
  }
}
```

### 3. 生成新密钥（管理员）

**端点**: `POST /api/generate`

**请求体**:

```json
{
  "admin_key": "admin123",
  "expire_days": 365
}
```

**响应示例**:

```json
{
  "success": true,
  "message": "生成成功",
  "data": {
    "license_key": "XXXX-YYYY-ZZZZ-WWWW",
    "expire_days": 365,
    "created_at": "2025-10-29T10:30:00"
  }
}
```

### 4. 查看所有许可证（管理员）

**端点**: `GET /api/licenses?admin_key=admin123`

## 💻 客户端功能

### 机器标识生成

客户端会自动生成唯一的机器标识，基于：

- MAC 地址
- 主机名
- 系统类型
- 机器架构

### 本地许可证存储

激活成功后，许可证信息会保存在 `license.dat` 文件中，包含：

- 机器 ID
- 许可证密钥
- 激活时间
- 到期时间

### 离线验证

客户端会先读取本地许可证文件，然后在线验证其有效性。

## 🔧 使用 curl 测试 API

### 激活密钥

```bash
curl -X POST http://127.0.0.1:5000/api/activate \
  -H "Content-Type: application/json" \
  -d '{
    "license_key": "DEMO-1234-5678-ABCD",
    "machine_id": "test-machine-001"
  }'
```

### 验证密钥

```bash
curl -X POST http://127.0.0.1:5000/api/validate \
  -H "Content-Type: application/json" \
  -d '{
    "license_key": "DEMO-1234-5678-ABCD",
    "machine_id": "test-machine-001"
  }'
```

### 生成新密钥

```bash
curl -X POST http://127.0.0.1:5000/api/generate \
  -H "Content-Type: application/json" \
  -d '{
    "admin_key": "admin123",
    "expire_days": 365
  }'
```

### 查看所有密钥

```bash
curl http://127.0.0.1:5000/api/licenses?admin_key=admin123
```

## 📊 数据存储

服务器使用 JSON 文件存储数据：

**licenses.json**:

```json
{
  "licenses": {
    "DEMO-1234-5678-ABCD": {
      "status": "unused",
      "created_at": "2025-10-29T10:00:00",
      "activated_at": null,
      "machine_id": null,
      "expire_days": 365,
      "max_activations": 1
    }
  },
  "activations": {}
}
```

## 🔒 安全特性

1. **机器绑定**: 密钥与特定机器绑定，无法在其他机器使用
2. **在线验证**: 每次验证都需要连接服务器
3. **时间限制**: 支持设置有效期
4. **单次激活**: 每个密钥只能激活一次（可配置）
5. **状态管理**: 跟踪密钥状态（未使用/已使用/已过期）

## ⚠️ 注意事项

### 当前限制（Demo 版本）

- 使用简单的 JSON 文件存储（生产环境应使用数据库）
- 管理员密钥硬编码（应使用环境变量或配置文件）
- 没有 HTTPS（生产环境必须使用）
- 没有请求限制和防暴力破解
- 机器 ID 相对简单（可以添加更多硬件信息）

### 生产环境改进建议

1. **使用数据库**: MySQL、PostgreSQL 或 SQLite
2. **添加 HTTPS**: 使用 SSL/TLS 证书
3. **身份认证**: JWT Token 或 OAuth
4. **请求限制**: Flask-Limiter 防止暴力破解
5. **日志记录**: 记录所有激活和验证请求
6. **加密通信**: 对敏感数据加密传输
7. **离线激活**: 支持无网络环境的激活码方式
8. **硬件指纹**: 收集更多硬件信息生成唯一 ID

## 📝 扩展功能建议

- [ ] 支持多次激活（不同设备数量限制）
- [ ] 试用期功能
- [ ] 许可证续期
- [ ] 许可证撤销
- [ ] 功能模块授权
- [ ] 离线激活码生成
- [ ] 邮件通知
- [ ] Web 管理界面
- [ ] 数据分析和报表

## 🎓 学习要点

通过这个 demo，你可以学习到：

1. ✅ Flask REST API 开发
2. ✅ HTTP 客户端-服务器通信
3. ✅ JSON 数据处理
4. ✅ 文件存储和读取
5. ✅ 机器唯一标识生成
6. ✅ 时间和日期处理
7. ✅ 错误处理和异常捕获
8. ✅ 命令行交互程序设计

## 🆘 常见问题

### Q: 连接被拒绝？

A: 确保服务器已启动并在 5000 端口运行

### Q: 密钥已被使用？

A: 每个密钥只能激活一次，删除 `licenses.json` 重置

### Q: 机器标识变化？

A: 修改硬件或网络配置可能导致机器标识改变

### Q: 如何重置所有数据？

A: 删除 `licenses.json` 和 `license.dat` 文件

## 📚 相关资源

- [Flask 官方文档](https://flask.palletsprojects.com/)
- [Requests 库文档](https://docs.python-requests.org/)
- [REST API 设计最佳实践](https://restfulapi.net/)

---

**提示**: 这是一个教学示例，生产环境使用需要大量改进和安全加固！
