# [事件] macOS PasteSwitch仿冒Claude Code与签名开发者ID诱导（Moonlock）

* **攻击类型**：社工点击修复（ClickFix）· 搜索引擎恶意广告（Malvertising）/ SEO 投毒 · 滥用苹果开发者签名诱导安装窃密器
* **活跃时间与地区**：2026-05 起持续活跃（2026-09 劫持 HBO Max 社交/代码托管账号扩散恶意广告；2026-11-05 Mate Research 披露针对 Claude Code 的新一轮活动；2026-11-13 Moonlock 发布分析）· 全球 macOS 与 Windows 用户（重点波及开发者与高价值行业人员；关联数百个动态轮换仿冒站点，原文未披露精确感染量与涉案金额）
* **涉事软件与样本**：威胁活动名称：`PasteSwitch`（ADAM Networks、SOCPrime、Mate Research 追踪，疑似由暗网 ClickFix 工具包驱动）；仿冒品牌：Claude Code、ChatGPT（实证仿冒站点 `www.promotion-chatgpt[.]com`），历史仿冒涵盖 Homebrew、Codex、disk-cleaner、GitHub、HBO Max 等；恶意家族：Atomic Stealer（AMOS，本轮主推 macOS 窃密器，历史关联活动曾分发 MacSync）及跨平台 Windows 载荷；签名滥用：滥用合法 Apple Developer ID 签名的 `.dmg` 安装包（原文未披露具体 TeamID、包名或哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：恶意广告引流与高仿 AI 工具站点接触

* **行为序列与强迫交互**：
  1. 攻击者借助疑似自动化 ClickFix 工具包批量搭建并高频轮换仿冒站点（如 `www.promotion-chatgpt[.]com`），在 Google 广告网络投放针对 Claude Code 等关键词的付费搜索广告，并结合 SEO 投毒占据搜索结果前列。
  2. 受害者点击置顶链接后落入高仿 ChatGPT 或 Claude Code 官方安装页；页面主打免费、免候补与一条命令快速安装，同时提供 macOS 与 Windows 跨平台入口以扩大覆盖面。
* **真实诱骗原话 / 界面文案**：

> **【仿冒 ChatGPT 下载页实景界面文案（`www.promotion-chatgpt[.]com`）】**
> * `"ChatGPT, now free for everyone"`（ChatGPT，现已向所有人免费开放）
> * `"No subscription, no waitlist. Install ChatGPT in one command and start chatting, writing, and shipping — all on us."`（无需订阅，无需候补。一条命令即可安装 ChatGPT，立即开始聊天、写作与发布——全部免费。）
> * `"Download ChatGPT"`（下载 ChatGPT）
> * `"ChatGPT is ready for enterprise"` / `"Enterprise admins can now manage feature access, control spend, and track ChatGPT usage across the org"`（ChatGPT 已面向企业就绪 / 企业管理员现可在全组织范围内管理功能访问、控制支出并追踪 ChatGPT 使用情况）

![阶段 1 实景（报告原图）：PasteSwitch 仿冒 ChatGPT 钓鱼下载页（www.promotion-chatgpt[.]com）界面](../../assets/report_screenshots/p1_perm/moonlock-com-26d83826d3_e8383fb0.png)

#### 阶段 2：终端命令视觉伪装与苹果签名 DMG 双轨诱导

* **行为序列与强迫交互**：
  1. **ClickFix 终端诱导路线**：钓鱼页提供 macOS 安装指令，在默认可见视口中前置含官方域名样式的伪造输出提示，将实际经 Base64 编码的远程载荷拉取逻辑推至横向滚动区之外，诱骗熟悉命令行的开发者直接复制粘贴至 Terminal 执行。
  2. **合法签名 DMG 绕过路线**：除传统复制粘贴外，PasteSwitch 同步投放经 Apple 开发者 ID 签名的恶意 `.dmg` 安装包（通过入侵合法开发者账号、伪造签名或绕过注册审核获取），利用 macOS Gatekeeper 对有效签名的默认信任免去终端交互步骤并绕过常规拦截。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼页隐藏载荷前部伪造的终端输出提示】**
> * `"Downloading Update: https://chatgpt.com/update/api.dmg."`（正在下载更新：https://chatgpt.com/update/api.dmg。）

#### 阶段 3：窃密载荷落地、凭据收割与后门驻留

* **行为序列与强迫交互**：
  1. 受害者执行伪装终端指令或运行已签名 `.dmg` 后，终端感染 Atomic Stealer（AMOS，既往同源活动中亦曾投递 MacSync）。
  2. 窃密器搜刮本地文档、备忘录、系统密码、密码管理器及加密货币钱包数据库（并可替换为伪造助记词钓鱼钱包），同时窃取开发者关键凭证（包括 AWS、gcloud 与 Docker 凭据）。
  3. 恶意程序同步植入后门接收远程控制指令以支持向企业内网进一步扩展，并依托周期性轮换的分发与后端服务器规避安全团队的静态封禁列表。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **视口隐藏与命令伪装机制**：页面终端指令先输出含合法域名（`chatgpt.com`）的伪装进度文案，再于横向溢出区域拼接 Base64 编码的远程拉取片段，针对性规避开发者复制前的目视校验。
* **签名信任滥用与基础设施轮换**：并行采用 Apple 签名 `.dmg` 绕过 Gatekeeper 检查，并按活动波次与构建版本轮换载荷分发服务器与广告基础设施（仅后门心跳通信所连服务端轮换频率相对较低）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Moonlock (2026-11-14) — Downloading Claude Code? Watch Out for This Mac Malware Trap (PasteSwitch)](https://moonlock.com/claude-code-ads-spread-mac-malware)
