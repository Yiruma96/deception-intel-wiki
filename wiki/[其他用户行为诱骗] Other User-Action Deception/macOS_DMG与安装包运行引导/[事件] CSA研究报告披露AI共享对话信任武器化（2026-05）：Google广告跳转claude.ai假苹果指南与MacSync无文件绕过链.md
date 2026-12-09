# [事件] CSA研究报告披露AI共享对话信任武器化（2026-05）：Google广告跳转claude.ai假苹果指南与MacSync无文件绕过链

* **攻击类型**：恶意广告引流 + AI 平台共享对话信任武器化 + ClickFix 假冒官方技术支持终端命令诱骗 + macOS 纯内存多态窃密（MacSync MaaS）
* **活跃时间与地区**：2025 年 11 月起持续演进（2025 年 12 月首次大规模滥用 ChatGPT 与 Grok 共享对话投递 AMOS 及迭代 MacSync；2026 年 2 月确认波及美国州/地方/部落/领地 SLTT 政府机构；2026 年 5 月 10 日由 Trendyol Group 安全工程师 Berk Albayrak 首次发现并由 BleepingComputer 独立证实第二套并行仿冒基础设施，2026 年 5 月 12 日云安全联盟 CSA 发布研究报告） · 全球（macOS 桌面用户、开发人员及企业与政府机构环境）
* **涉事软件与样本**：滥用合法平台与仿冒品牌：Google Ads 赞助广告展示合法域名 `claude.ai`（此前波次曾滥用 `chatgpt.com`、`grok.x.com` 以及 Squarespace 托管页），共享对话页面仿冒“Claude Code on Mac”官方安装指南并署名“Apple Support”；恶意家族：MacSync（Malware-as-a-Service 窃密木马）、Atomic macOS Stealer（AMOS，2025 年 12 月前序波次）；涉及载荷与系统组件：服务端按次动态生成的 gzip 压缩内存脚本 `loader.sh`、macOS 原生 AppleScript 引擎 `osascript`（并行仿冒波次另涉及 Windows 平台 `mshta.exe` 与 macOS 混淆 Mach-O 反向 Shell 后门）；报告未披露具体 SHA-256 哈希与 C2 域名。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：Google 搜索广告占位与合法 AI 域名信任背书

* **行为序列与强迫交互**：
  1. 攻击者针对 macOS 软件下载与排障高频词（如搜索下载 Claude 客户端）购买 Google 搜索赞助广告。
  2. 该广告展示的目标域名并非传统恶意广告常用的仿冒拼写域名（lookalike domain），而是完全合法、具备有效 TLS 证书的一方平台域名 `claude.ai`。
  3. 当受害者点击赞助广告时，页面直接加载托管于 Anthropic 官方基础设施上的公开共享对话 URL（BleepingComputer 后续证实同期存在两套相互独立、并行运作的基础设施）。
  4. 与此同时，Bitdefender 还记录到另一条并行分支：恶意 Google 广告跳转至托管在 Squarespace 上、仿冒 Claude Code 官方文档站点的页面，分别向 Windows 与 macOS 用户投递 `mshta.exe` 载荷或混淆 Mach-O 后门。
* **真实诱骗原话 / 界面文案**：

> **【Google 搜索诱饵关键词】**
> * `"Claude mac download"`（搜索查询：“Claude Mac 下载”）
>
> **【原文转述话术】**
> * 广告合法展示 `claude.ai` 作为目标域名，但点击后并不前往官方下载页，而是将用户导向攻击者预先创建并公开分享的对话链接。

#### 阶段 2：AI 共享对话页假冒“Apple Support”分步安装指南

* **行为序列与强迫交互**：
  1. 受害者进入的共享对话页在视觉排版、品牌标识与浏览器安全锁状态上均与正常 Claude 共享页面完全一致；当前 AI 平台未对共享对话标注“该内容由匿名第三方编写而非由 AI 模型或平台审核”的警示。
  2. 攻击者利用习惯借助 AI 助手获取技术排障指导的用户心理，将对话内容编排为一份条理清晰的“Claude Code on Mac”安装排查指南，并伪冒归因于“Apple Support”以进一步强化权威性。
  3. 该虚假指南引导不熟悉安全或 DevOps 规范的 Mac 用户打开 macOS Terminal（终端），复制页面给出的一段经过 Base64 编码的命令并粘贴执行。
* **真实诱骗原话 / 界面文案**：

> **【虚假指南伪装主题与权威署名】**
> * `"Claude Code on Mac"`（伪装为“Mac 版 Claude Code”官方安装指南）
> * `"Apple Support"`（将操作指令虚假归因于“Apple 官方支持”）
>
> **【原文转述话术】**
> * 共享对话页面伪装成“Apple Support”官方分步安装指南，指示用户在 macOS Terminal 中直接粘贴并执行一段经过 Base64 编码的命令。

#### 阶段 3：终端粘贴执行与纯内存多态无文件绕过

* **行为序列与强迫交互**：
  1. 受害者在 Terminal 中粘贴并运行 Base64 编码命令后，解码后的指令主动连接攻击者控制的基础设施拉取名为 `loader.sh` 的 gzip 压缩 Shell 脚本。
  2. 攻击者服务端采用按次多态（polymorphic delivery）机制，针对每一次下载请求实时生成结构与混淆特征唯一的脚本变体，使依赖已知文件哈希的传统终端防护失效。
  3. `loader.sh` 全程在内存中解压并执行，不向磁盘写入持久化安装文件，彻底规避依赖磁盘文件的静态扫描以及专门查验已安装应用捆绑包的 macOS Gatekeeper 检查。
  4. 第一阶段内存脚本随后调用 macOS 内置 AppleScript 执行引擎 `osascript`（受信任的系统原生组件）直接拉起第二阶段 MacSync 窃密载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：MacSync 全面收割八大类高敏资产

* **行为序列与强迫交互**：
  1. `osascript` 执行第二阶段载荷后，在未向受害者呈现任何异常提示的情况下激活 MacSync MaaS 窃密模块（此前 Jamf Threat Labs 记录其自 2025 年 11 月起历经假冒 ChatGPT Atlas 浏览器、GitHub 主题安装页及 2026 年 2 月无文件内存执行三代演进，并在美国 SLTT 政府环境中确认命中）。
  2. MacSync 在终端静默遍历并打包八大类核心敏感数据：
     - 主流浏览器保存的登录凭据与会话 Cookie；
     - macOS Keychain（钥匙串）中保存的密码与应用密钥；
     - SSH 私钥；
     - AWS 及其他云服务商凭据文件；
     - 加密货币钱包助记词与私钥；
     - Shell 历史命令记录文件；
     - Apple Notes（备忘录）内容；
     - 符合攻击者可配置匹配规则的本地文件。
  3. 全部收割数据被静默外传至攻击者控制服务器，随后由不同 MaaS 租户在地下市场或后续入侵中变现利用。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [AI Chat Trust Weaponized in Mac Malvertising Campaign - Cloud Security Alliance](https://labs.cloudsecurityalliance.org/research/csa-research-note-ai-platform-url-trust-weaponized-malvertis)
