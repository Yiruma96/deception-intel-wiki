# [事件] 搜索广告寄生Google Sites高仿OpenAI Codex下载门户：内嵌受控iframe展示macOS终端粘贴安装器投递AMOS链案

* **攻击类型**：恶意搜索广告与合法建站服务滥用（Malvertising / ClickFix）· 伪造 AI 开发工具下载门户诱导 macOS 终端粘贴执行窃密载荷（初始访问与防御规避）
* **活跃时间与地区**：2026 年 8 月由 Cato Networks CTRL 公开披露；面向全球 macOS 开发者群体（同时伴生同源设施的 Claude Code 仿冒变体）。
* **涉事软件与样本**：伪装品牌以 OpenAI Codex 为主（扩展波次仿冒 Claude Code）；滥用合法建站平台 Google Sites（如 `sites[.]google[.]com/view/codex-desktop-app/`、`sites[.]google[.]com/view/codexmac`、`sites[.]google[.]com/view/cdx-off-page`）作为前端信任壳，跨域嵌套攻击者控制的外部 `iframe` 托管域名（`bright-links[.]com`、`swiftsaverfin[.]com` 等）及脚本/遥测基础设施（`trekmesh15[.]com`、`aspencore18[.]com`、`quill-flint[.]com` 等）；最终投递与 Atomic macOS Stealer（AMOS）分发框架高度重合的通用架构（x86_64/arm64）Mach-O 窃密载荷。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：搜索赞助广告置顶劫持 AI 开发工具检索流量

* **行为序列与强迫交互**：
  1. 攻击者围绕 `"codex macos download"` 等开发者高频检索词购买搜索引擎赞助商广告，使恶意条目压过真实 OpenAI 官方结果展示在页面最上方。
  2. 点击广告后，用户跳转至托管于合法 `sites[.]google[.]com` 域名的仿冒 OpenAI Codex 下载门户，利用谷歌自有域名信誉穿透常规 URL 声誉过滤并降低开发者警觉。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 赞助商搜索结果伪装为 OpenAI Codex 官方下载入口；落地页高仿官方下载中心，同时呈现 macOS 与 Linux 两个平台选项，仅对 macOS 访客激活实际载荷投递。

#### 阶段 2：合法站点壳嵌套跨域受控 iframe 与环境门控

* **行为序列与强迫交互**：
  1. 可见的 Google Sites 页面仅充当静态信任外壳，实际交互内容通过嵌入的外部 `iframe`（经谷歌静态内容代理加载）动态呈现，使攻击者能够在不更换顶层合法链接的情况下轮换后端诱导页。
  2. 新版基础设施引入路径与操作系统双重门控机制：仅访问特定拼写变体路径（如 `/codexx/`）且客户端识别为 macOS 时才下发恶意诱导界面；常规路径（如 `/codex/`）或非 macOS 设备仅返回无害仿冒产品页，以规避自动化扫描与安全分析。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：ClickFix 伪装安装向导诱导终端手动粘贴执行

* **行为序列与强迫交互**：
  1. 外部 `iframe` 向 macOS 访客展示高仿开发者 CLI/桌面端安装指引，不提供常规签名安装包，而是诱骗用户打开系统 Terminal 应用并粘贴执行页面提供的单行“安装命令”。
  2. 该命令头部伪装为常见的 Codex npm 安装指令，尾部暗藏经编码的远端脚本拉取与 Shell 管道执行逻辑，借由用户自主操作直接绕过常规浏览器下载告警与拦截。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 仿冒安装器提示 macOS 用户打开系统 Terminal 并粘贴执行伪装为合法 Codex npm 安装步骤的终端命令，借由开发者日常命令行安装习惯将恶意执行转化为“常规配置流程”。

#### 阶段 4：三阶段混淆解密、执行遥测回传与 AMOS 载荷落地

* **行为序列与强迫交互**：
  1. 用户执行终端命令后，首先拉取第一阶段 Shell 加载器，其内部通过冗余死代码掩护编码载荷并在内存动态解码执行第二阶段脚本。
  2. 第二阶段脚本先向攻击者遥测服务器发送 `"event=pasted"` 执行回执，确认目标已成功触发后，再从伪装为软件更新接口的远端地址拉取最终 Mach-O 二进制载荷并落盘至系统临时路径（`/tmp/helper`）。
  3. 脚本主动剥离下载文件的 macOS 扩展隔离属性以削弱 Gatekeeper 告警上下文，随后赋予执行权限并启动通用架构 Mach-O 窃密载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **前后端解耦与基础设施复用**：攻击链将“高信誉合法托管页（Google Sites）”与“外部动态 `iframe` 诱导内容”分离，同时跨多套设施复用 `iframe` 宿主机、遥测域名及特征路径组件，且可快速切换至独立域名的 Claude Code 仿冒主题。
* **渐进式脚本混淆演进**：早期一阶段加载器采用压缩与 Base64 编码配合冗余变量混淆；新版加载器升级为 AES 加密的 gzip 容器，并通过多变量动态拼接重建解密密钥，提升静态拆解门槛。
* **双架构载荷与 AMOS 分发框架同源特征**：最终载荷为兼容 Intel（x86_64）与 Apple Silicon（arm64）的通用 Mach-O 文件，其“编码拉取脚本 → 粘贴遥测回传 → 更新风格 URL 拉载 → 剥离扩展属性执行”全链路与公开披露的 AMOS 投递框架高度一致。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Cato CTRL Insights: Sponsored Search Ads to Google Sites Hosting Fake OpenAI Codex iframe ClickFix Delivering macOS AMOS - Cato Networks](https://www.catonetworks.com/blog/cato-ctrl-when-trust-becomes-payload-in-fake-codex-clickfix-campaign)
