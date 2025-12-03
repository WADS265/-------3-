# GitHub 配置指南

## 1. 确认 Git 已安装

Git 已经成功安装在您的系统上。您可以：

- 重启终端后使用 `git --version` 命令验证安装
- 或直接从开始菜单启动 Git Bash

## 2. 配置 Git 用户信息

打开 Git Bash 或重启后的命令提示符，运行以下命令配置您的 GitHub 用户名和邮箱：

```bash
git config --global user.name "您的 GitHub 用户名"
git config --global user.email "您的 GitHub 邮箱"
```

验证配置：

```bash
git config --global --list
```

## 3. 生成 SSH 密钥（可选但推荐）

使用 SSH 密钥可以避免每次推送代码时输入密码。在 Git Bash 或命令提示符中运行：

```bash
ssh-keygen -t ed25519 -C "您的 GitHub 邮箱"
```

按 Enter 键接受默认设置，无需设置密码（或根据需要设置）。

## 4. 将 SSH 密钥添加到 GitHub

### 4.1 查看生成的 SSH 公钥

在 Git Bash 或命令提示符中运行：

```bash
cat ~/.ssh/id_ed25519.pub
```

复制显示的完整公钥（以 `ssh-ed25519` 开头，以您的邮箱结尾）。

### 4.2 添加到 GitHub

1. 登录 GitHub
2. 点击右上角的头像，选择 "Settings"
3. 点击左侧的 "SSH and GPG keys"
4. 点击 "New SSH key"
5. 在 "Title" 中输入一个描述性名称
6. 在 "Key" 中粘贴您复制的公钥
7. 点击 "Add SSH key"

## 5. 测试连接

在 Git Bash 或命令提示符中运行：

```bash
ssh -T git@github.com
```

如果看到 "Hi username! You've successfully authenticated..." 消息，则表示连接成功。

## 6. 创建本地仓库并推送到 GitHub

### 6.1 初始化本地仓库

在您的项目文件夹中运行：

```bash
git init
git add .
git commit -m "Initial commit"
```

### 6.2 在 GitHub 上创建仓库

1. 登录 GitHub
2. 点击右上角的 "+"，选择 "New repository"
3. 输入仓库名称和描述
4. 选择仓库可见性（Public/Private）
5. 点击 "Create repository"

### 6.3 关联本地仓库和远程仓库

在 GitHub 仓库页面复制 SSH 或 HTTPS URL，然后在本地运行：

```bash
git remote add origin git@github.com:username/repository.git  # SSH 方式
git push -u origin main  # 推送代码并设置上游分支
```

## 7. 常用 Git 命令

```bash
git status  # 查看仓库状态
git add <file>  # 添加文件到暂存区
git commit -m "Commit message"  # 提交更改
git push  # 推送更改到远程仓库
git pull  # 从远程仓库拉取更改
git log  # 查看提交历史
git branch  # 查看分支
git checkout -b <branch>  # 创建并切换到新分支
git merge <branch>  # 合并分支
git clone <url>  # 克隆远程仓库
git fetch  # 获取远程仓库更新
git reset <file>  # 取消暂存文件
git restore <file>  # 恢复文件到未修改状态
git stash  # 暂存未提交的更改
git stash pop  # 恢复暂存的更改
git remote -v  # 查看远程仓库配置
git config --global --edit  # 编辑全局配置文件
git tag <tagname>  # 创建标签
git show <tagname>  # 查看标签信息
git push origin <tagname>  # 推送标签到远程仓库
git branch -d <branch>  # 删除本地分支
git push origin --delete <branch>  # 删除远程分支
```

## 8. 注意事项

- 确保您的 GitHub 用户名和邮箱与 Git 配置一致
- SSH 密钥仅需配置一次
- 首次推送代码时可能需要确认 GitHub 主机的真实性
- 如果使用 HTTPS 方式，每次推送时需要输入 GitHub 个人访问令牌（而非密码）
- 定期使用 `git pull` 同步远程仓库的更改

## 9. 解决常见问题

### 9.1 Git 命令不可用

- 确保 Git 已正确安装
- 重启终端或计算机
- 手动将 Git 安装路径添加到系统环境变量

### 9.2 SSH 连接失败

- 检查 SSH 密钥是否正确生成
- 确认公钥已正确添加到 GitHub
- 确保 `~/.ssh/id_ed25519.pub` 文件存在且内容正确
- 检查防火墙或网络设置

### 9.3 推送失败

- 确保已正确关联远程仓库
- 检查是否有未提交的更改
- 确认您对远程仓库有写权限
- 如果是首次推送，使用 `git push -u origin main` 设置上游分支

---

按照以上步骤，您将成功配置 GitHub 并能够使用 Git 进行版本控制。如有任何问题，请参考 [GitHub 官方文档](https://docs.github.com/zh) 或在 Git Bash 中使用 `git --help` 命令获取帮助。