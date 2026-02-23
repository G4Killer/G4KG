# 安全指南

## 重要提示

本项目包含配置模板文件，用于保护敏感信息不被提交到 GitHub。请务必遵循以下安全实践。

## 配置文件管理

### 不要提交的文件

以下文件包含敏感信息，**绝对不要**提交到 GitHub：

- `G4RAG/config.yaml` - 包含数据库密码、API 密钥
- `G4KG_BACKEND/g4kg-demo/src/main/resources/application.properties` - 包含 Neo4j 密码
- `G4KG_FRONT/.env.local` - 前端环境变量
- 任何 `.env` 文件

### 可以提交的文件

以下文件是配置模板，可以安全地提交到 GitHub：

- `G4RAG/config.yaml.example`
- `G4KG_BACKEND/g4kg-demo/src/main/resources/application.properties.example`
- `G4KG_FRONT/.env.example`

## 首次配置步骤

1. **复制配置模板**
   ```bash
   # RAG 服务
   cp G4RAG/config.yaml.example G4RAG/config.yaml

   # 后端服务
   cp G4KG_BACKEND/g4kg-demo/src/main/resources/application.properties.example \
      G4KG_BACKEND/g4kg-demo/src/main/resources/application.properties

   # 前端（可选）
   cp G4KG_FRONT/.env.example G4KG_FRONT/.env.local
   ```

2. **填写真实配置信息**

   编辑复制后的文件，将占位符替换为真实的配置信息：
   - 数据库连接地址和密码
   - API 密钥
   - 服务器地址等

3. **验证 .gitignore**

   确保 `.gitignore` 文件包含以下规则：
   ```gitignore
   # Configuration files with sensitive data
   G4RAG/config.yaml
   G4KG_BACKEND/g4kg-demo/src/main/resources/application.properties
   G4KG_BACKEND/g4kg-demo/build/resources/main/application.properties

   # Environment variables
   .env
   .env.local
   .env.*.local
   ```

## 环境变量

某些敏感信息（如 API 密钥）建议使用环境变量：

### Windows (PowerShell)
```powershell
$env:DASHSCOPE_API_KEY="your-api-key"
```

### Linux/Mac
```bash
export DASHSCOPE_API_KEY="your-api-key"
```

### 持久化环境变量

- **Windows**: 通过"系统属性" > "环境变量"设置
- **Linux/Mac**: 添加到 `~/.bashrc` 或 `~/.zshrc`

## 检查敏感信息泄露

在提交代码前，请检查：

```bash
# 检查是否有敏感文件被跟踪
git status

# 查看将要提交的内容
git diff --cached

# 确保配置文件未被跟踪
git ls-files | grep -E "(config\.yaml|application\.properties)" | grep -v "\.example"
```

如果发现配置文件被跟踪，立即执行：

```bash
# 停止跟踪文件（保留本地文件）
git rm --cached G4RAG/config.yaml
git rm --cached G4KG_BACKEND/g4kg-demo/src/main/resources/application.properties

# 提交移除
git commit -m "Remove sensitive configuration files from tracking"
```

## 已泄露信息的处理

如果不小心提交了敏感信息到 GitHub：

1. **立即更改所有泄露的密码和密钥**
2. **从 Git 历史中删除敏感信息**
   ```bash
   # 使用 git filter-branch 或 BFG Repo-Cleaner
   # 注意：这会重写 Git 历史
   ```
3. **强制推送到远程仓库**
   ```bash
   git push --force
   ```

## 团队协作

### 新成员入职

1. 获取配置模板文件
2. 联系团队负责人获取真实配置信息
3. 在本地创建配置文件
4. **不要**通过聊天工具或邮件传输配置文件
5. 使用安全的密钥管理工具（如 1Password, Bitwarden）

### 配置更新

当配置模板需要更新时：

1. 只更新 `.example` 文件
2. 在 README 或提交信息中说明变更
3. 通知团队成员同步更新本地配置

## 最佳实践

- ✅ 使用配置模板文件
- ✅ 将敏感配置添加到 `.gitignore`
- ✅ 使用环境变量存储 API 密钥
- ✅ 定期轮换密码和密钥
- ✅ 审查代码中的硬编码敏感信息
- ❌ 不要在代码中硬编码密码
- ❌ 不要在注释中留下真实的连接信息
- ❌ 不要截图包含敏感信息的配置文件

## 联系方式

如发现安全问题，请通过 GitHub Issues 报告（不要在 Issue 中包含敏感信息）。
