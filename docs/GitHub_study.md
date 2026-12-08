## 一、GitHub 界面各入口

| 入口 | 作用 |
| --- | --- |
| **仓库（Repository）** | 存放代码、提交历史、分支、文档的容器，GitHub 的基本单元 |
| **Star** | 收藏 + 点赞，方便之后在自己的 Star 列表找到；反映项目热度，**不订阅通知** |
| **Watch** | 订阅项目动态，接收 Issue、PR 等变更通知，可选通知级别 |
| **Fork** | 在自己账号下复制一份仓库，获得写权限，用于贡献代码、二次开发 |
| **Issue** | 任务/问题单，用于提 bug、需求、讨论，可打标签、指派、关联 PR |
| **Pull Request（PR）** | 请求把自己的分支合入目标仓库，承载代码评审与讨论 |
| **Insights** | 数据面板：提交频率、贡献者、访问流量、分支网络等 |

## 二、如何搜索开源项目

- 直接输入功能/技术关键词，如 `web crawler`、`image segmentation`；
- 用**高级搜索限定条件**提高精准度：

```
web crawler stars:>1000 language:Python
```

含义：找 Python 语言、Star 超过 1000 的爬虫项目。常用限定符：

| 限定符 | 含义 |
| --- | --- |
| `stars:>1000` | 星标数大于 1000 |
| `language:Python` | 主要语言为 Python |
| `pushed:>2025-01-01` | 最近一次推送晚于该日期（判断是否活跃） |
| `forks:>500` | Fork 数 |
| `topic:machine-learning` | 按 topic 标签 |
| `license:mit` | 开源协议 |
| `in:readme xxx` | 在 README 中搜索 |

也可用 `sort:stars` 按星标排序，或在左侧 Filters 面板逐项勾选。

## 三、克隆别人的项目并跑起来

1. `git clone 仓库地址` 拉到本地；
2. 先读 **README.md**：了解项目用途、环境要求、启动步骤；
3. 安装依赖：Python 项目看 **requirements.txt**（`pip install -r requirements.txt`），前端看 `package.json`（`npm install`）；
4. 配置环境变量：把 **.env.example** 复制为 `.env`，按说明填好密钥、数据库地址等；
5. 按 README 执行启动命令，验证是否跑通；
6. 遇到报错依次排查：版本差异、缺依赖、缺环境变量、路径问题。