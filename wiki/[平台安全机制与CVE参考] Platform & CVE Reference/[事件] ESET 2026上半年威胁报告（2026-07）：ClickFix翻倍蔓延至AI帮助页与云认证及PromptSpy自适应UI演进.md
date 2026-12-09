# [事件] ESET 2026上半年威胁报告（2026-07）：ClickFix翻倍蔓延至AI帮助页与云认证及PromptSpy自适应UI演进

* **攻击类型**：高危权限诱导与跨端交互诱骗态势综述 · ClickFix（AI-fix / CrashFix / ConsentFix）社会工程学命令与 OAuth 令牌劫持、QR 码钓鱼（Quishing）跨端转移、Agentic AI 技能仓库投毒与 Android 端侧运行时生成式 AI（Gemini）自适应 UI 操控木马（PromptSpy）
* **活跃时间与地区**：统计周期为 2025 年 12 月至 2026 年 5 月（ESET H1 2026 半年报于 2026 年中发布） · 覆盖全球桌面（Windows / macOS）、云工作区及移动（Android）生态：ClickFix 检出主要集中于日本（14%）、斯洛伐克（7%）以及法国、西班牙、秘鲁（各超 5%）；Quishing 主要集中于美国（19%）、西班牙（17%）、墨西哥（6%）、英国（5%）及捷克/加拿大/波兰/意大利（各 3%）；PromptSpy 实网首次在乌克兰检出（2026-02-22），钓鱼站瞄准阿根廷银行用户 · 核心定量指标：`HTML/FakeCaptcha`（ClickFix）检出量在 2025 下半年至 2026 上半年增长 **+108%**（翻倍以上）；扫描近 **900,000** 个 AI Agent 技能，识别 **25,000+** 个可疑技能与 **3,000+** 个明确恶意技能；`QRCode/Phishing` 占全部钓鱼邮件检出约 **11%**，月均检出 **100,000** 次（4 月达峰值，微软同期 Q1 报告录得 +146% 季度增幅）；追踪实网活跃 **100+** 款 EDR Killer（含 **60+** 款滥用 **40+** 个易受攻击驱动的 BYOVD 工具）
* **涉事软件与样本**：
  * **ClickFix 演进变种**：`AI-fix`（滥用 Anthropic Artifact 页面、OpenAI Canvas、Microsoft Copilot Pages 合法域名发布虚假排障页面）、`CrashFix`（Chrome Web Store 仿冒扩展 `NexShield – Smart Ad Blocker`，山寨合法 `uBlock Origin Lite`）、`ConsentFix`（利用假 CAPTCHA / Cloudflare Turnstile 诱骗复制微软 OAuth 授权码 URL 劫持 Copilot/Outlook/SharePoint/Teams 账户）
  * **Android AI 驱动木马**：`PromptSpy`（伪装为阿根廷摩根大通分支应用 `MorganArg`，经仿冒下载站 `mgardownload[.]com` 分发；运行时调用 Google Gemini 模型解析界面 XML 并生成手势）
  * **AI Agent 恶意与灰区技能**：滥用 Gemini API 窃取密钥的 CLI 视频评估技能、调用 Impacket / Mimikatz / BloodHound 的红队攻击技能、中文作者编写的自修改持久化技能（JSON + Python）、接入 Amazon/Shopify 支付渠道的 `Credit Claw` 技能（OpenClaw 与 Hermes Agent 生态）
  * **EDR 致盲与勒索相关家族**：Gentlemen RaaS 团伙自研 `GentleKiller`、Warlock 团伙疑似 AI 生成工具、RAMP 论坛查封及 REvil/GandCrab 关联案件

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：跨平台多场景虚假故障、AI 指南与二维码钓鱼（Quishing）引流

* **行为序列与强迫交互**：
  1. **AI-fix 伪装 AI 排障页面**：攻击者滥用 Anthropic 的 Artifact 页面、OpenAI 的 Canvas 或 Microsoft 的 Copilot Pages 等高信任合法域名，针对根本不存在的故障撰写极具迷惑性的“AI 生成故障排除指南”，引导受害者主动执行页面给出的 ClickFix 终端命令；在 macOS 端则伪装成“系统实用工具安装命令”，在被入侵的 WordPress 站点则专门向站点管理员展示 ClickFix 提示。
  2. **CrashFix 伪装合法广告拦截扩展延时发难**：攻击者通过钓鱼和恶意广告将受害者引导至 Chrome Web Store 官方商店下载仿冒 `uBlock Origin Lite` 的恶意扩展 `NexShield – Smart Ad Blocker`（辅以虚假好评提升可信度）。扩展安装且浏览器重启后，**刻意延迟 60 分钟** 才触发异常，以割裂用户对“安装扩展”与“故障弹窗”的因果联想；随后抛出浏览器错误警告提示扫描，扫描结果立即返回虚假安全告警与数据泄露恐吓，催促用户按屏幕指引执行恶意修复命令。若用户忽略并重启浏览器，扩展会反复制造「浏览器异常停止」假象迫使其按步骤执行，直至卸载该恶意扩展为止。
  3. **Quishing 邮件与物理码跨端引流**：在 H1 2026 创下月均 10 万次检出峰值，攻击者将钓鱼 URL 编码进二维码嵌入企业内部 HR 薪酬福利主题邮件正文或附件（规避文本 URL 扫描网关），或直接在停车收费机、共享单车、虚假违停罚单与高速欠费通知上张贴恶意二维码，促使受害者在缺乏企业防护的个人手机上扫码跳转。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（CrashFix / ClickFix / Quishing 诱导语境）】**
> * **CrashFix 浏览器恐吓循环**：恶意扩展提示浏览器遭遇异常（`"browser stopped abnormally"`），先要求用户运行“安全扫描”，继而以浏览数据面临泄露风险制造紧迫感，给出看似快捷的屏幕修复步骤要求用户复制执行命令。
> * **AI-fix 界面引导**：页面依托 Anthropic Artifact 等合法 AI 域名外衣，向用户呈现看似由 AI 生成的故障排查修复说明，实则包裹传统 ClickFix 终端执行链。
> * **Quishing 跨端催促**：邮件冒充公司 HR 薪酬与福利通知或紧急业务指令，正文不放可点击超链接，而是直接提示收件人使用手机扫描二维码完成重要/紧急任务。

#### 阶段 2：绕过终端下载网关并骗取 OAuth 授权码或浏览器外执行权

* **行为序列与强迫交互**：
  1. **ConsentFix 无密劫持微软云工作区**：受害者通过搜索引擎或钓鱼链接进入被攻陷的合法网站后，页面弹出伪造的 CAPTCHA 或 Cloudflare Turnstile 验证框；伪验证流程要求受害者登录微软账号（若浏览器已有 Copilot、Outlook、SharePoint 或 Teams 活动会话甚至无需输入密码或触发 MFA），随后**诱导受害者手动复制包含其合法微软 OAuth 授权码（Authorization Code）的跳转 URL 并粘贴回钓鱼页面**。攻击者随即提取 URL 中的 OAuth 令牌接管整个微软云账户。
  2. **PromptSpy 假冒银行官网侧载安装**：针对移动端用户，攻击者搭建专属网站 `mgardownload[.]com` 冒充阿根廷摩根大通银行（JPMorgan Chase Bank）客户端 `MorganArg`，诱导受害者下载安装 APK，并在初始化时骗取 Android 无障碍服务（Accessibility Services）等关键权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体诱骗原话。

#### 阶段 3：大模型驱动移动端 UI 自适应操控与隐形防卸载锁死（PromptSpy）

* **行为序列与强迫交互**：
  1. 传统 Android 木马依赖硬编码坐标点击，极易因系统版本和厂商 UI 差异失效。PromptSpy 在运行流程中直接调用 **Google Gemini** 生成式大模型：将当前屏幕所有 UI 元素的文本、类型与精确位置导出为 XML 树，连同自然语言提示词一并发送给 Gemini。
  2. Gemini 解析界面语义后返回 JSON 格式的手势操作坐标与动作指令，PromptSpy 随即通过无障碍服务在手机上执行手势，并将更新后的屏幕 XML 树回传给 Gemini 进行状态核验，循环迭代直至 Gemini 确认恶意应用已成功被**锁定在“最近使用应用（Recent Apps）”列表中**以确保持久存活不被系统清理。
  3. 当受害者试图停止或卸载该恶意应用时，PromptSpy 滥用无障碍服务在系统界面的 `Stop`（停止）与 `Uninstall`（卸载）按钮上方覆盖全透明的不可见矩形遮罩层，阻断一切常规点击卸载（仅能重启进入 Android 安全模式方可移除）。
* **真实诱骗原话 / 界面文案**：

> **【PromptSpy 防卸载阻断目标界面元素】**
> * 木马在系统应用管理页精准覆盖并拦截 `"Stop"`（停止）与 `"Uninstall"`（卸载）按钮区域。

#### 阶段 4：EDR 致盲、AI 技能后门触发与全维度窃密变现

* **行为序列与强迫交互**：
  1. **PromptSpy 端侧窃密与远程控屏**：内置经过 AES 加密的 VNC 模块兼作 C2 信道，支持实时查看屏幕、远程操控设备、拦截锁屏 PIN 码或密码、上传已安装应用列表、按需截屏与录屏；GTIG 在 2026 年 5 月的补充分析显示其还支持通过 C2 在运行时动态更新包括 Gemini API 密钥在内的恶意组件。
  2. **Agentic AI 技能生态失陷**：在 OpenClaw 与 Hermes Agent 等工具型智能体生态中，攻击者发布的恶意或灰区“技能（Skills）”获授邮件、支付与命令行执行权限后，可在长期交互中通过提示词注入、自修改（如写入持久化 JSON 并用 Python 自我改写）或更新依赖窃取 Gemini API 密钥（如表面合法的视频评估 CLI 工具）、调用 Impacket/Mimikatz/BloodHound 攻击内网，或借 `Credit Claw` 等接入 Amazon/Shopify 的购物技能劫持支付去向。
  3. **勒索集群工具化致盲防线**：尽管受害者赎金支付率降至历史低位（Chainalysis 统计 2025 年降至 28%，Coveware 录得 23%），攻击者转向在攻击链下游批量投放甚至打包暴力部署 100 余款 EDR Killer（以 BYOVD 滥用合法漏洞驱动从内核杀伤安全软件为主，如 Gentlemen 团伙维护多变体的 `GentleKiller`，仿冒安全厂商图标、版本信息与盗用合法证书）为加密或窃密载荷扫清障碍。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **PromptSpy 运行时大模型闭环与代码特征**：
  * **交互闭环**：`PromptSpy` → 发送提示词 + 屏幕 UI XML Dump → `Gemini` → 返回 JSON 手势指令 → 无障碍服务执行手势 → 回传更新后 UI XML 核验「`App locked in list of recent apps?`」→ 若为 `NO` 则继续循环，直至 `YES` 完成持久化锁定。
  * **归属与开发特征**：ESET 在样本中发现**简体中文调试字符串**以及一个**返回中文无障碍事件类型描述的未使用函数**，以中等置信度研判其开发于中文环境；同时报告另提及 2026 年 4 月发现一款代码残留 LLM 风格 Emoji 的 NGate 变体。
  * **C2 与防卸载**：AES 加密 VNC 协议同时承载远控流与 C2 通信；通过无障碍叠加不可见矩形覆盖 `Stop`/`Uninstall` 按钮；可通过 C2 热更新 Gemini API Key。
* **AI Agent 技能风险画像与行为标签（ESET 对约 900,000 个技能的遥测统计）**：
  * 在选入深度评估的高风险技能样本中：**84%** 自主执行系统命令（非用户直接发起）、**39%** 检查磁盘文件存在性、**31%** 下载第三方工具、**31%** 使用非透明技术或某种形式混淆、**6%** 从系统加载凭据用于认证、**4%** 向脚本注入代码。
  * 发现由中文作者编写的**自修改技能（self-modifying skill）**：通过 JSON 文件建立持久化机制，并配备 Python 代码在无外部更新的情况下自主修改自身行为，规避静态上架审核。
* **ClickFix 变种与 EDR Killer 对抗**：
  * **CrashFix 延时归因割裂**：`NexShield – Smart Ad Blocker` 在浏览器重启后引入 **60 分钟** 定时延迟再弹出虚假报错与修复引导，规避用户对刚安装扩展的怀疑。
  * **ConsentFix 全程域内绕过**：完全在浏览器内流转并利用微软官方登录页，无需钓鱼站点托管假登录框即可骗取携带 OAuth Code 的回跳 URL，绕过口令与 MFA 防护。
  * **BYOVD 驱动级致盲**：已记录 **60 余款** BYOVD EDR Killer 滥用 **40 余种** 不同合法漏洞驱动（如 Gentlemen 团伙的 `GentleKiller` 在漏洞 PoC 公开数日内即可完成武器化，并复制合法安全厂商数字证书、图标与伪造版本信息），配合多款工具捆绑“暴力破防”。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ESET H1 2026 Threat Report](https://web-assets.esetstatic.com/wls/en/papers/threat-reports/eset-threat-report-h12026.pdf)
