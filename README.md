# Dev Handbook

新人最容易卡住的操作，用**真实截图 + 编号步骤**讲清楚。纯静态 HTML，双击 `index.html` 就能看。

## 包含的章节

| 章节 | 内容 | 截图来源 |
|---|---|---|
| [GitHub](github/index.html) | Fork / 提 PR / 审 PR / 合并 / 看版本 / 提 Issue | 真实仓库截图 |
| [Docker](docker/index.html) | 镜像与容器 / 生命周期 / Dockerfile / 端口与卷 / compose | 示例输出（本机未装 Docker） |
| [Redis](redis/index.html) | 连接 / 基础命令 / 三种数据结构 / 过期 / 陷阱 | 本机真实执行 |
| [SQL](sql/index.html) | 建表 / 查询 / JOIN / 聚合 / 安全改删 | 本机真实执行 |
| [云服务器 + Linux 部署](server/index.html) | 买机 / SSH 密钥 / Linux 命令 / systemd / Nginx / HTTPS / 排错 | 混合（SSH 密钥与 curl 真实，远程操作示例） |
| [计算机网络](network/index.html) | 网址到页面全链路 / IP 端口 / DNS / TCP / HTTP / 排查工具 | 本机真实执行 |
| [命令行](cli/index.html) | 导航 / 重定向 / 管道 / grep / PATH / PowerShell 对照 | 本机真实执行 |
| [Web 网页](web/index.html) | HTML / CSS（真实渲染对比）/ JS / F12 / 写第一个页面 | 真实抓取 + 真实渲染 |
| [从开发到上线](workflow/index.html) | 需求 / 设计 / 开发 / 测试 / 上线 / 维护全流程（面向没实习过的学生） | 真实仓库 + 真实 CI 失败与修复 |

## 怎么看

```bash
git clone https://github.com/escape9th/dev-handbook.git
cd dev-handbook
# 然后直接双击 index.html，或用浏览器打开
```

不需要装任何东西，纯静态页面。总目录支持章节关键词搜索，手机阅读时可展开本章目录。

### 生成可部署网站（维护者）

```bash
python tools/build_site.py
python tools/check_links.py --root site-output
python -m http.server 8080 --directory site-output
```

在浏览器打开 `http://localhost:8080` 预览。输出只包含目录页、章节网页、CSS/JS 与图片，不会把构建工具或仓库配置放进网站。如果输出目录已存在，使用 `--output` 指定新目录。

GitHub Pages 工作流为**手动触发**：先检查截图等发布内容，再到仓库 Settings → Pages 将 Source 设为 GitHub Actions；在 Actions → Publish handbook to GitHub Pages 中选择 main 并点击 Run workflow。工作流会校验链接，通过后上传站点；它不会在合并 PR 时自动上线。

可选浏览器回归测试（先 `pip install playwright` 和 `python -m playwright install chromium`）：`python tools/browser_smoke.py --root site-output`，检查手机和桌面布局、搜索与章节锚点。

## 目录结构

```
.
├── index.html              # 总目录
├── assets/handbook.css     # 共用样式
├── github/                 # 每章一个目录
│   ├── index.html
│   └── annotated/*.png
├── docker/
│   ├── index.html
│   └── shots/*.png
├── redis/
├── sql/
├── server/                 # 云服务器 + Linux 部署
├── network/                # 计算机网络
├── cli/                    # 命令行
├── web/                    # Web 网页
├── workflow/               # 从开发到上线（全流程）
└── tools/                  # 截图生成脚本
    ├── term_render.py      # 终端风格截图渲染器（共用）
    ├── check_links.py      # CI：检查死链与图片引用
    ├── build_redis.py      # 真实执行 memurai-cli 生成截图
    ├── build_sql.py        # 真实执行 SQLite 生成截图
    ├── build_docker.py     # 示例输出（本机无 Docker）
    ├── build_server.py     # SSH 密钥/curl 真实执行 + 远程操作示例
    ├── build_network.py    # ping / nslookup / curl / tracert / netstat 真实执行
    ├── build_cli.py        # Git Bash + PowerShell 真实执行
    ├── build_web.py        # curl 抓源码 + 无头浏览器真实渲染
    └── build_workflow.py   # 真实仓库历史 / PR / CI / Release
```

## 截图是怎么来的

- **真实执行类**（Redis / SQL / 云服务器章节的 SSH 密钥与 curl）：脚本真的跑命令，把真实输出填进模板再截图 —— 图里的数据不是编的。
- **示例类**（Docker、以及服务器章节的 apt / systemctl / nginx / 远程连接）：本机没有对应环境，图中明确标注「示例输出」。
- **GitHub 类**：用无头 Edge 打开真实页面截图，再用 Pillow 画红框和编号。

重新生成：

```bash
python tools/build_redis.py
python tools/build_sql.py
python tools/build_docker.py
python tools/build_server.py
```

## 想加新章节？

1. 新建 `新章节/index.html`，引用 `../assets/handbook.css`
2. 截图放 `新章节/shots/`
3. 在根 `index.html` 加一张卡片

## 更新记录

每个版本改了什么见 [CHANGELOG.md](CHANGELOG.md)。

## License

MIT
