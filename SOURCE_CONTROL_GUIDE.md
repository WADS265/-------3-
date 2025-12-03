# 源代码管理指南

## 项目状态
- ✅ 已创建标准的.gitignore文件
- ⏳ 需要手动初始化Git仓库和配置

## 手动完成源代码管理步骤

### 1. 启动Git Bash
从开始菜单找到"Git Bash"并启动，这是一个专门用于Git操作的终端环境。

### 2. 进入项目目录
在Git Bash中输入：
```bash
cd /f/新建文件夹\ (3)/
```

### 3. 初始化Git仓库
```bash
git init
```

### 4. 配置Git用户信息
```bash
git config --global user.name "Your GitHub Username"
git config --global user.email "your.email@example.com"
```

### 5. 检查.gitignore文件
确保.gitignore文件已创建，包含了必要的忽略规则。

### 6. 查看项目状态
```bash
git status
```

### 7. 添加文件到暂存区
```bash
git add .
```

### 8. 提交初始版本
```bash
git commit -m "Initial commit"
```

### 9. 连接到GitHub仓库（可选）
在GitHub上创建一个新仓库，然后执行：
```bash
git remote add origin https://github.com/your-username/your-repo-name.git
git branch -M main
git push -u origin main
```

## 日常开发流程

### 1. 查看当前状态
```bash
git status
```

### 2. 添加更改
```bash
git add .
```

### 3. 提交更改
```bash
git commit -m "Your commit message"
```

### 4. 推送到远程仓库
```bash
git push
```

### 5. 拉取更新
```bash
git pull
```

## 常用Git命令

| 命令 | 功能 |
|------|------|
| `git init` | 初始化Git仓库 |
| `git status` | 查看工作区状态 |
| `git add <file>` | 添加文件到暂存区 |
| `git add .` | 添加所有更改到暂存区 |
| `git commit -m "message"` | 提交暂存区更改 |
| `git log` | 查看提交历史 |
| `git branch` | 查看分支 |
| `git checkout -b <branch>` | 创建并切换分支 |
| `git checkout main` | 切换到main分支 |
| `git merge <branch>` | 合并分支 |
| `git remote -v` | 查看远程仓库 |
| `git push` | 推送到远程仓库 |
| `git pull` | 拉取远程更新 |

## 注意事项

1. **Git Bash环境**：由于当前PowerShell环境无法识别git命令，请使用Git Bash进行所有Git操作。
2. **用户名和邮箱**：请使用您实际的GitHub用户名和邮箱。
3. **GitHub仓库**：需要先在GitHub上创建仓库才能推送到远程。
4. **.gitignore文件**：已为您创建，包含了Python项目的标准忽略规则。

如果您在操作过程中遇到任何问题，可以随时向我寻求帮助。