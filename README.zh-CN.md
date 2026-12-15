[![Lam Flask Portfolio](docs/repository-banner.svg)](https://lamportfolio.pythonanywhere.com/)

# Lam 的 Flask 作品集 —— 迷你项目 B：带数据库的 Web 应用

**构建、认证、持久化、验证。**

> English: [README.md](README.md)

## 初次访问

这是一个基于 Flask 和 SQLite 的课程 Web 应用，演示登录、退出、公开留言簿及数据持久化。打开课程演示查看界面，或按作业指南在本地复现身份认证和数据存储。Andrew Lam 的正式专业作品集是独立网站。

[打开课程演示](https://lamportfolio.pythonanywhere.com/) · [作业指南](MINI_PROJECT_B.md) · [专业作品集](https://authority-engine-app.vercel.app/)

**当前边界：** 已提交的课程作业与后续学习扩展具有不同的部署及评分状态；请勿在公开留言簿中输入敏感信息。

[浏览完整作品集](https://github.com/AndrewLamSingapore/AndrewLamSingapore/blob/main/README.zh-CN.md#精选项目)。


[**打开已发布的 Flask 演示**](https://lamportfolio.pythonanywhere.com/) · [**查看源码**](https://github.com/AndrewLamSingapore/lam-flask-portfolio)

本课程作业仓库链接到一个由 SQLite 支持的留言簿 PythonAnywhere 部署。2026 年 12 月 3 日，学习者演示了在线 PythonAnywhere 便签、认证发帖与保留的 Part A 评论，并报告已提交作业。评分仍待定。切勿在公开留言簿中放入私人联系信息或敏感细节。

一个响应式公开作品集介绍与独立认证便签，后端由 **SQLite** 支持。为课程作业 *使用 Flask 在 Python 中构建作品集网站与简单 Web 应用* 而打造。

![项目概览](docs/project-preview.svg)

<!-- portfolio-public-update-20261202 -->
## 公开验证路径

[作品集公开信任中心](https://authority-engine-app.vercel.app/about#trust) · [带日期的公开浏览器审计历史](https://github.com/AndrewLamSingapore/authority-engine/actions/workflows/live-public-browser-evidence.yml) · [生态证据档案](https://github.com/AndrewLamSingapore)。

Authority Engine 的在线浏览器证据流水线使用 Chromium 与 WebKit 捕获其公开生产界面。其固定导航与定期检查记录在 [PR #181](https://github.com/AndrewLamSingapore/authority-engine/pull/181)。这些链接是共享的发现路径，并非声称本仓库的最新部署修订已通过该流水线测试。请分别检查所属项目的源码、当前 CI 与部署。不转移任何私有数据、运行时权限或产品所有权。

## 工作原理 —— 公开引擎与证据

**Flask 与 SQLite 课程作业 —— 模板渲染、经验证的公开留言簿与部署练习。**

**决策/数据流：** 浏览器请求 → 哈希密码认证 → 会话与用户查找 → 服务端授权 → CSRF 与输入校验 → SQLite 评论持久化 → 转义后的模板响应。

**查看实现：** [Flask 应用](flask_app.py)、[模板](templates/index.html)、[测试](tests/test_app.py)、[容器指南](DOCKER.md)、[部署](PYTHONANYWHERE.md)。

**复现并理解其边界：** 遵循记录好的设置后运行 `python -m pytest -q`。这是课程作业，而非规范作品集或生产级后端。留言簿是公开的；切勿输入敏感信息。学习者的在线浏览器证据记录如下；独立运行时验证与最终在线登出证据仍是分开的。

[公开 CI 历史](https://github.com/AndrewLamSingapore/lam-flask-portfolio/actions) · [已审查源码](https://github.com/AndrewLamSingapore/lam-flask-portfolio/tree/c74733c6781c51be4e9ce47b6cd5c5cb5c06a87e)。源码、CI、部署与独立结果是不同的事物。请将凭证、私有数据库内容与会话材料保持在公开源码之外。

## 更广泛的作品集

本仓库仍是独立的 Flask 与 SQLite 课程作业演示，并非规范专业作品集。探索[当前专业作品集](https://authority-engine-app.vercel.app/)、[GitHub 项目目录与发布登记册](https://github.com/AndrewLamSingapore/AndrewLamSingapore#my-work-and-study-journey) 或[领英主页](https://www.linkedin.com/in/lam-teck-sing-andrew-79886719/)。Part B 部署由学习者于 2026 年 12 月 3 日演示。
<!-- /portfolio-public-update-20261202 -->

## 迷你项目 B

[**Part B 升级与 PythonAnywhere 提交指南**](MINI_PROJECT_B.md) —— 登录/登出、哈希用户密码、服务端授权、独立便签，以及交互式用户创建命令。现有 Part A 评论通过增量数据库升级予以保留。新安装请在提交前在主机上运行升级并创建指定测试账户。原始 Part A 部署说明作为历史设置背景保留；更新请遵循 Part B 指南。

## 课程作业里程碑 —— 2026 年 12 月 3 日

- [已合并 Part B 实现](https://github.com/AndrewLamSingapore/lam-flask-portfolio/pull/7)，修订 `c74733c6781c51be4e9ce47b6cd5c5cb5c06a87e`。
- 在已审查 PR 头部的[成功回归与 Docker 持久化工作流](https://github.com/AndrewLamSingapore/lam-flask-portfolio/actions/runs/47010960505)。
- 学习者提供的控制台与浏览器证据：现有 SQLite 备份、模式升级、课程作业用户创建、成功登录与带用户名和时间戳的认证评论，以及保留的原始 Part A 评论。
- 据学习者报告，作业已于 2026 年 12 月 3 日提交给学校。评分、讲师对 SQLite 的接受以及最终在线登出/刷新检查在此未确立。
- AI 辅助课程作业；不声称生产安全认证或独立原创。不公开已知课程作业账户凭证；评分后删除或停用演示账户，并尊重讲师访问要求。

[作品集](https://lamportfolio.pythonanywhere.com/) · [便签](https://lamportfolio.pythonanywhere.com/scratchpad) · [登录](https://lamportfolio.pythonanywhere.com/login)

## 你能得到什么

- 首页、关于、精选作品、工具包、留言簿与联系分区。
- 可编辑的作品集名称与可选领英/邮箱链接。
- 响应式设计、键盘友好导航与移动菜单。
- 认证便签评论表单，使用 Flask-SQLAlchemy 与 SQLite 保存消息。
- 输入校验、CSRF 保护、机器人蜜罐、HTML 转义与安全头。
- Git 配置、自动化测试与分步 PythonAnywhere 部署。

VELYQUA 分区有意被描述为一次**探索**。在声称已完成项目或成就前，请替换或扩展内容。

## 项目文件

```text
lam-flask-portfolio/
├── flask_app.py               # Flask 路由、SQLite 模型、留言簿逻辑
├── wsgi.py                    # WSGI 导入示例
├── requirements.txt           # 运行时依赖
├── requirements-dev.txt       # 运行时 + pytest
├── templates/
│   ├── base.html              # 共享页头/页脚
│   ├── index.html             # 作品集与在线留言簿
│   └── 404.html               # 自定义错误页
├── static/
│   ├── css/styles.css         # 响应式设计
│   ├── js/main.js             # 移动导航 + 字符计数
│   └── favicon.svg
├── tests/test_app.py          # 自动化检查
├── PYTHONANYWHERE.md          # 完整部署指南
├── .env.example               # 可选环境设置参考
└── .gitignore                 # 将密钥与数据库排除在 Git 之外
```

## 在你自己的电脑上运行

在项目文件夹中：

```bash
python -m venv .venv
```

macOS/Linux 上用 `source .venv/bin/activate` 激活；Windows PowerShell 上用 `.venv\Scripts\Activate.ps1`。

然后：

```bash
python -m pip install -r requirements-dev.txt
python -m flask --app flask_app init-db
python -m flask --app flask_app run
```

打开 **http://127.0.0.1:5000**。在另一控制台运行 `python -m flask --app flask_app create-user learner`，选择私有测试密码，然后在 `/login` 登录并在 `/scratchpad` 发帖。应用会创建 `instance/comments.db` 文件保存消息。

仅本地测试时，可使用 `python flask_app.py`。PythonAnywhere **不**用 `app.run()` 提供服务；它使用自己的 WSGI 入口。

## 运行测试

```bash
python -m pytest -q
```

测试覆盖认证、登出、服务端授权、CSRF、校验、转义、持久化、账户创建与 Part A 数据保留。测试所用数据库是一次性的。

## 在 Docker 中运行同一应用

可选的 Docker 版本使用非 root Gunicorn 服务器，启动时初始化 SQLite，并在具名卷中持久化留言簿消息。Windows/macOS/Linux 设置、私有会话密钥、冒烟测试与安全关闭见 **[DOCKER.md](DOCKER.md)**。它独立于 PythonAnywhere 运行。

要发布第二个带持久 SQLite 留言簿的 HTTPS 容器实例，请遵循 **[RAILWAY.md](RAILWAY.md)** 中的 Railway GitHub 连接、服务变量、卷与公开域名设置。

## 个性化内容

| 更改 | 位置 |
| --- | --- |
| 作品集名称 | 环境变量 `PORTFOLIO_NAME`（默认 Lam） |
| 简介、精选项目、技能 | `templates/index.html` |
| 颜色、间距、字体 | `static/css/styles.css` |
| 真实领英主页 | `PORTFOLIO_LINKEDIN`（完整 `https://...` URL） |
| 邮箱联系 | `PORTFOLIO_EMAIL` |
| SQLite 文件 | `APP_DATABASE_PATH`（可选绝对路径） |

可选联系链接在你配置真实值之前保持隐藏。留言簿无论是否配置都可用。

### 设置可选本地设置

以下示例适用于 macOS/Linux Bash（Windows PowerShell 使用 `$env:VARIABLE="value"`）：

```bash
export PORTFOLIO_NAME="Lam"
export PORTFOLIO_LINKEDIN="https://www.linkedin.com/in/lam-teck-sing-andrew-79886719/"
export PORTFOLIO_EMAIL="you@example.com"
```

为在重启间保持会话密钥稳定，请同时把 `SECRET_KEY` 设为安全生成的随机值。未设置时会自动生成随机密钥，但它会在重启时改变并登出访客。`.env.example` 文件仅为参考：本项目**不会**自动加载 `.env` 文件。

## Git 与 GitHub

本课程作业项目已公开在 [AndrewLamSingapore/lam-flask-portfolio](https://github.com/AndrewLamSingapore/lam-flask-portfolio)。请克隆现有仓库，而不是另建副本：

```bash
git clone https://github.com/AndrewLamSingapore/lam-flask-portfolio.git
cd lam-flask-portfolio
git status
```

将本地留言簿数据与凭证排除在 Git 之外。**切勿提交 `instance/comments.db`、`.env` 或私有 API 密钥。** `.gitignore` 已排除这些文件。

## 部署与维护

[PythonAnywhere 部署](https://lamportfolio.pythonanywhere.com/) 是已发布的课程作业目标。WSGI、虚拟环境、SQLite、静态文件与维护说明见 [PYTHONANYWHERE.md](PYTHONANYWHERE.md)。在将其表述为当前可用前，请验证端点与留言簿。

## 技术限制

- SQLite 适合这个小型课程作业站点。PythonAnywhere 提示它不适合繁忙的多进程生产网站。
- 本留言簿是公开的。避免在评论中公开私人联系细节；公开长期站点应增加审核，或在不再需要课程作业时关闭表单。
- `db.create_all()` 会创建缺失的表；它**不是**数据库模式迁移系统。结构变更前请备份现有评论。
- 若在 PythonAnywhere 上编辑代码，请在 **Web** 标签页点击 **Reload** 应用更改。

## 许可证

本入门项目仅供学习与定制。请用你想公开的信息替换占位内容。

## 电影级体验标准

[共享 Authority 电影级设计标准](https://github.com/AndrewLamSingapore/authority-engine/blob/main/docs/CINEMATIC-STANDARD.md) · [电影级展示源码](https://github.com/AndrewLamSingapore/authority-engine/blob/main/src/pages/CinematicShowcase.jsx)。

课程作业界面保持响应式与无障碍；[SVG 项目预览](docs/project-preview.svg) 是合适的轻量视觉辅助。电影级呈现仅用于公开作品集界面，不用于留言簿输入或审核。GitHub 源码与外部托管的 PythonAnywhere 部署是各自独立的发布目标。

<!-- portfolio-cinematic-alignment-20261202 -->
## 更广阔的旅程 —— 从经验到可能

支持应用云学习旅程的 Flask 与 SQLite 课程作业。这是 Andrew Lam 更广泛工作中的一章，连接运营经验、应用 AI、科学好奇心与持续的云工程学习。

[关注电影级旅程](https://authority-engine-app.vercel.app/cinematic) · [查看运营证据](https://authority-engine-app.vercel.app/evidence) · [浏览完整 GitHub 作品集](https://github.com/AndrewLamSingapore) · [在领英上联系](https://www.linkedin.com/in/lam-teck-sing-andrew-79886719/)

Authority Engine 更新后的电影级旅程已合并，其 Maxwell V2 修订确认 READY。Genesis V1–V7 仍是带托管门槛的源码候选；部署与独立验收仍是分开的。每个产品都保留其源码、数据、运行时与发布关卡的所有权。这一叙事对齐并不暗示任何新的私有集成、商业可用性或已验证成果。
<!-- /portfolio-cinematic-alignment-20261202 -->