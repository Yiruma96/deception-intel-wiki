# [事件] 搜索投毒结合商用IUAM ClickFix套件批量投递DeerStealer与Odyssey

* **攻击类型**：ClickFix 命令诱导（商用钓鱼套件生成假 CDN / 浏览器人机验证页 + 操作系统指纹分流 + 剪贴板静默注入 + 跨平台窃密木马投递）
* **活跃时间与地区**：2025年7月18日—2025年10月初（Unit 42 监测到的 `IUAM ClickFix Generator` 服务器活跃期，C2 基础设施最早活跃至 2025年4月14日）；结合 Push Security 2026年下半年监测数据 · 全球范围（目标域名涵盖美国、澳大利亚 `.com.au`、印度 `.in`、南非 `.co.za` 等多国业务站点）。定量指标：Unit 42 披露 18 个 Odyssey 样本与 8 个 DeerStealer 样本、8 个 Odyssey C2 IP 与 38 个关联恶意域名；Push Security 统计显示 ClickFix 类攻击在 2026年 Q2 平均占其全部检测量的 52%、2026年8月升至 67%，其中 `80%`（4/5）通过 Google/Bing 等搜索引擎（被黑站点、恶意广告及 SEO 投毒）触发，商业化/半商业化套件 `ERRTRAFFIC`（月租 300–380 美元、至少 11 个确认采用团伙）、`TURNTIP`、`NOCHAIN` 合计占 ClickFix 检测量的 73%（`ERRTRAFFIC` 单月占 34%），同期外部披露跨 2,200+ 组织的 5,400+ 小企业站、1,509 个 WordPress 站与 700+ Ghost CMS 站被注入 ClickFix 载荷。
* **涉事软件与样本**：
  * **钓鱼生成套件**：`IUAM ClickFix Generator`（部署于 `38.242.212[.]5:3000`，基于 Express 框架与 Tailwind CSS 构建，界面附带比特币捐赠地址 `bc1q3qhxwwwe02hvU2mzff2rufygk8h2mawmVfuu09`），以及同类商业套件 `ERRTRAFFIC`、`CLEARFAKE`、`NOCHAIN`、`TURNTIP`。
  * **恶意家族**：`DeerStealer`（Windows 窃密器）、`Odyssey`（macOS 窃密器，在 Exploit 与 XSS 等暗网论坛以 MaaS 形式运营）。
  * **投递阶段脚本与安装包**：Windows 批处理 `cv.bat`（SHA-256：`2b74674587a65cfc9c2c47865ca8128b4f7e47142bd4f53ed6f3cb5cf37f7a6b`）、DeerStealer MSI 安装包（SHA-256：`ead6b1f0add059261ac56e9453131184bc0ae2869f983b6a41a1abb167edf151`）。
  * **Odyssey 样本 SHA-256（18 个）**：`397ee604eb5e20905605c9418838aadccbbbfe6a15fc9146442333cfc1516273`、`7a8250904e6f079e1a952b87e55dc87e467cc560a2694a142f2d6547ac40d5e1`、`7765e5e0a7622ff69bd2cee0a75f2aae05643179b4dd333d0e75f98a42894065`、`d81cc9380673cb36a30f2a84ef155b0cbc7958daa6870096e455044fba5f9ee8`、`9c5920fa25239c0f116ce7818949ddce5fd2f31531786371541ccb4886c5aeb2`、`9090385242509a344efd734710e60a8f73719130176c726e58d32687b22067c8`、`8ed8880f40a114f58425e0a806b7d35d96aa18b2be83dede63eff0644fd7937d`、`7881a60ee0ad02130f447822d89e09352b084f596ec43ead78b51e331175450f`、`d375bb10adfd1057469682887ed0bc24b7414b7cec361031e0f8016049a143f9`、`039f82e92c592f8c39b9314eac1b2d4475209a240a7ad052b730f9ba0849a54a`、`82b73222629ce27531f57bae6800831a169dff71849e1d7e790d9bd9eb6e9ee7`、`d110059f5534360e58ff5f420851eb527c556badb8e5db87ddf52a42c1f1fe76`、`816bf9ef902251e7de73d57c4bf19a4de00311414a3e317472074ef05ab3d565`、`72633ddb45bfff1abeba3fc215077ba010ae233f8d0ceff88f7ac29c1c594ada`、`cd78a77d40682311fd30d74462fb3e614cbc4ea79c3c0894ba856a01557fd7c0`、`00c953a678c1aa115dbe344af18c2704e23b11e6c6968c46127dd3433ea73bf2`、`fe8b1b5b0ca9e7a95b33d3fcced833c1852c5a16662f71ddea41a97181532b14`、`966108cf5f3e503672d90bca3df609f603bb023f1c51c14d06cc99d2ce40790c`。
  * **DeerStealer 样本 SHA-256（8 个）**：`029a5405bbb6e065c8422ecc0dea42bb2689781d03ef524d9374365ebb0542f9`、`081921671d15071723cfe979633a759a36d1d15411f0a6172719b521458a987d`、`2b74674587a65cfc9c2c47865ca8128b4f7e47142bd4f53ed6f3cb5cf37f7a6b`、`6e4119fe4c8cf837dac27e2948ce74dc7af3b9d4e1e4b28d22c4cf039e18b993`、`ba5305e944d84874bde603bf38008675503244dc09071d19c8c22ded9d4f6db4`、`f2a068164ed7b173f17abe52ad95c53bccf3bb9966d75027d1e8960f7e0d43ac`、`3aee8ad1a30d09d7e40748fa36cd9f9429e698c28e2a1c3bcf88a062155eee8c`、`ead6b1f0add059261ac56e9453131184bc0ae2869f983b6a41a1abb167edf151`。
  * **Odyssey C2 IPv4（8 个）**：`45.146.130[.]129`、`45.135.232[.]33`、`83.222.190[.]214`、`194.26.29[.]217`、`88.214.50[.]3`、`45.146.130[.]132`、`45.146.130[.]131`、`185.93.89[.]62`；恶意 IP URL：`hxxps[:]//188.92.28[.]186`。
  * **关联恶意与仿冒域名（38 个）**：
    * **Odyssey 相关（23 个）**：`Odyssey1[.]to`、`Odyssey-st[.]com`、`sdojifsfiudgigfiv[.]to`、`Charge0x[.]at`、`speedtestcheck[.]org`、`claudflurer[.]com`、`teamsonsoft[.]com`、`Macosapp-apple[.]com`、`tradingview.connect-app.us[.]com`、`treadingveew.dekstop-apps[.]com`、`treadingveew.last-desk[.]org`、`tradingviewen[.]com`、`financementure[.]com`、`Cryptoinfnews[.]com`、`Emailreddit[.]com`、`Macosxappstore[.]com`、`Cryptoinfo-news[.]com`、`Cryptoinfo-allnews[.]com`、`apposx[.]com`、`ttxttx[.]com`、`Greenpropertycert[.]com`、`cloudlare-lndex[.]com`、`Dactarhome[.]com`、`ibs-express[.]com`。
    * **DeerStealer 相关（15 个）**：`favorite-hotels[.]com`、`watchlist-verizon[.]com`、`Growsearch[.]in`、`Creatorssky[.]com`、`quirkyrealty[.]com`、`Sharanilodge[.]com`、`asmicareer[.]com`、`crm.jskymedia[.]com`、`coffeyelectric[.]com`、`Sifld.rajeshmhegde[.]com`、`Pixelline[.]in`、`techinnovhub[.]co[.]za`、`fudgeshop[.]com[.]au`、`evodigital[.]com[.]au`、`365-drive[.]com`。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：SEO 投毒、恶意广告与被黑站点 DOM 劫持引流

* **行为序列与强迫交互**：
  1. **外部入口导流**：攻击者不再依赖易被邮件网关拦截的直投邮件，而是通过搜索引擎投毒（SEO Poisoning）、恶意广告（Malvertising，如仿冒 TradingView、Claude Code、NotebookLM 等工具与 AI 安装指南）或大批量入侵合法网站（尤以 WordPress、Ghost CMS 及中小企业站为主）来捕获自然搜索流量（Push Security 统计 2026 年 80% 命中载荷经 Google、Bing 等搜索入口访问）。
  2. **域名仿冒与整页样式覆盖**：攻击者既注册高度相似的仿冒域名（如 `claudflurer[.]com`、`cloudlare-lndex[.]com`、`tradingview.connect-app[.]us[.]com`、`treadingveew.dekstop-apps[.]com`、`Macosapp-apple[.]com`、`365-drive[.]com`），也直接在被入侵合法网站中注入恶意 JavaScript，利用 Tailwind CSS 覆盖原站 DOM 布局，使页面整体切换为仿冒 CDN 浏览器安全校验页，绕过传统邮件网关与域名信誉拦截（部分套件如 `ERRTRAFFIC`/`CLEARFAKE` 更通过 EtherHiding 从 Polygon 或 BNB Smart Chain 智能合约动态拉取页面配置与载荷）。
* **真实诱骗原话 / 界面文案**：

> **【套件生成页面默认标题与异常流量提示（`IUAM ClickFix Generator` 默认配置及 `speedtestcheck[.]org` 实测页面）】**
> * `"Just a moment..."`（“请稍候……”）
> * `"acbproxy.vip"`（套件配置演示站点域名字段）
> * **【原文转述话术】**：仿冒 `speedtestcheck[.]org` 的安全校验页向访客展示检测到异常网络流量的提示信息（`"displaying a message about unusual web traffic detected"`），在部分变体中通过模糊背景文章制造网站仍在加载的视觉假象。

#### 阶段 2：商用套件配置与操作系统指纹分流（假人机验证渲染）

* **行为序列与强迫交互**：
  1. **工具化零门槛生成**：运营者在 `IUAM ClickFix Generator` 后台（Web 界面，TCP 3000 端口）自定义目标域名、页签标题、复选框文本、校验失败/求助提示、移动端拦截提示以及安全弹窗指令，并选择混淆强度（`Medium` / `High` / `Stealth`）与行为开关（`Enable Mobile Detection`、`Enable Clipboard Copy`、`Enable Auto-verification`、`Enable OS Detection`）。
  2. **移动端阻断与桌面端引导**：当开启移动端检测时，脚本识别手机浏览器并提示受害者切换至桌面端浏览器完成验证。
  3. **多分支 OS 指纹识别（战役 1 vs 战役 2）**：
     * **单平台分支（战役 1，投递 DeerStealer）**：未启用 OS 检测，对所有访客统一渲染伪装的 Cloudflare 人类验证复选框与 Windows 指令。
     * **跨平台分支（战役 2，投递 Odyssey）**：页面 JavaScript 解析浏览器 `navigator.userAgent` 字符串实现三类分流：
       * *变体 1（双平台投放）*：对 Windows 访客准备 PowerShell 恶意命令（投递未识别 Windows 恶意程序），对 macOS 访客准备 Base64 编码的终端命令以投递 Odyssey。
       * *变体 2（macOS 主攻 + Windows 诱饵兜底）*：向 macOS 访客下发 Odyssey 载荷；向 Windows 访客下发使用西里尔同形异义字符伪装合法域名的无害 PowerShell 诱饵命令（仅用于演完社工流程而不落地木马）；对未知系统返回无害占位命令。
       * *变体 3（macOS 独占）*：仅配置单一 Base64 编码的 Odyssey 下载执行命令，不针对其他系统做分流。
* **真实诱骗原话 / 界面文案**：

> **【假 Cloudflare 校验组件与弹窗界面文案（`IUAM ClickFix Generator` 后台实拍配置字段）】**
> * 复选框及状态文案：`"Verify you are human"`（“验证您是真人”） / `"Verifying..."`（“正在验证……”） / `"Success!"`（“成功！”） / `"Error"`（“错误”）
> * 辅助欺骗按钮文案：`"Stuck here?"`（“卡在这里了吗？”） / `"Having trouble?"`（“遇到问题？”） / `"Send Feedback"`（“发送反馈”）
> * 安全弹窗标题与指引：`"Security by Cloudflare"`（“由 Cloudflare 提供安全保护”） / `"Verification steps"`（“验证步骤”） / `"Let us know you're human, please complete steps:"`（“请按以下步骤操作以证明您是人类：”）

![阶段 2-3 实景（报告原图）：IUAM ClickFix Generator 商用钓鱼套件 Web 配置后台，展示假 Cloudflare 复选框文本、安全弹窗三步引导指令及剪贴板恶意命令配置面板](../assets/report_screenshots/p4_cf/unit42-paloaltonetworks--df63bbb4c5_7d3ea4e5.png)

#### 阶段 3：点击诱导触发静默剪贴板劫持与热键强迫交互

* **行为序列与强迫交互**：
  1. **点击即静默替换剪贴板**：受害者点击“验证您是真人”复选框或页面上的“Copy”按钮时（页面明面展示的文本看似无害校验串，如包含 `Verification ID` 的验证协议文本），后台 JavaScript 立即将预先配置的恶意命令静默写入系统剪贴板。
  2. **按 OS 强迫用户手工唤醒系统外壳**：页面弹出分步指导弹窗（Security Popover），诱导受害者跳过浏览器下载沙箱，亲手用系统快捷键打开高权限命令行入口并粘贴回车执行：
     * **Windows 路径**：传统 `IUAM ClickFix` 模板诱导按下 `Win + R` 调出“运行”对话框后按 `Ctrl + V` 并回车；新兴套件（如 `ERRTRAFFIC`、`TerminalFix`）进一步演化为诱导按下 `Win + X` 再按 `I` 直接唤起管理员权限的 Windows Terminal / PowerShell（规避企业组策略对 `Win + R` 的禁用）。
     * **macOS 路径**：弹窗诱导打开系统终端（Terminal），粘贴剪贴板中的 Base64 编码脚本并按下回车执行。
* **真实诱骗原话 / 界面文案**：

> **【`IUAM ClickFix Generator` Windows 执行指令弹窗原话（图 1 实拍）】**
> * Step 1：`"Press & hold the Windows Key + R"`（“按住 Windows 键 + R”）
> * Step 2：`"In the verification window, press Ctrl + V"`（“在验证窗口中，按 Ctrl + V”）
> * Step 3：`"Press Enter on the keyboard to complete"`（“按下键盘上的 Enter 键以完成”）
> * 伪装协议声明：`"You will observe and agree:"`（“您将查看并同意：”） / `"I am not a robot - Cloudflare Verification ID: {VERIFICATION_ID}"`（“我不是机器人 - Cloudflare 验证 ID：{VERIFICATION_ID}”）
> * 剪贴板写入模板示例：`"notepad # I am not a robot - Cloudflare Verification ID: 91923b"`（实际战役中将 `notepad` 替换为恶意下载命令，并以 `#` 注释后缀伪装成合规验证记录）
>
> **【同生态套件（`CLEARFAKE` / `InstallFix`）macOS 与终端替代指引原话（Push Security 报告披露）】**
> * macOS 弹窗指令：`"To better prove you are not a robot, please: Open Terminal…"`（“为更好地证明您不是机器人，请：打开终端……”）
> * AI 工具安装指南伪装：`"Install on Windows — Quick install via PowerShell"`（“在 Windows 上安装 —— 通过 PowerShell 快速安装”）

#### 阶段 4：无文件/多阶段脚本拉取与双平台窃密木马驻留收割

* **行为序列与强迫交互**：
  1. **Windows 端 DeerStealer 多阶段落地**：受害者在 `Win + R` 框粘贴回车后，PowerShell 命令向攻击者 IP 发起网络请求，将批处理脚本 `cv.bat` 下载至本地临时目录（TEMP）并立即执行；`cv.bat` 随即启动多阶段下载链，拉取并运行伪装或隐蔽的恶意 MSI 安装包，最终在端侧植入 `DeerStealer` 窃密器。
  2. **macOS 端 Odyssey 后台持久化执行**：受害者在终端粘贴回车后，Base64 解码出的 Shell 指令通过 `curl` 下载恶意载荷，并利用 `nohup bash`（或 `openssl base64 -d -A | zsh`）在后台拉起忽略挂断信号（`HUP`）的新 Shell 进程——即使受害者随即关闭终端窗口，后台脚本仍持续运行，完成 `Odyssey` 窃密器下载与执行，随后回连硬编码 C2 服务器回传凭据与敏感资产。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面文案（命令行执行后直接进入静默下载与后台驻留阶段）。

---

### 真实样本静态逆向与代码对抗特征

* **套件服务端架构与反分析配置（Unit 42 曝光 `38.242.212[.]5:3000`）**：
  * 服务端基于 Node.js Express 与 Tailwind CSS 构建；支持 3 档代码混淆预设（`Medium` / `High` / `Stealth`）、自动剪贴板注入 JS 开关、移动端检测阻断、弹窗可关闭性（`Dismissible Popover`）及调试模式（`Debug Mode`）。
  * 在入侵站点部署时，攻击脚本调用 Tailwind CSS 全局覆盖宿主网页 DOM，无需自建高信誉域名即可完整接管视觉呈现。
* **多平台条件分支与俄语开发者残留（Unit 42 逆向战役 2 网页源码）**：
  * 全部变体均共享一致的 HTML 骨架与 JS 函数命名，并通过 `navigator.userAgent` 决定写入剪贴板的命令分支；对非 macOS 访客在部分变体中投放含西里尔（Cyrillic）同形异义字符的 PowerShell 诱饵域名，或在无法识别 OS 时回退至无害文本。
  * 在部分页面 `<script>` 标签内发现俄语开发注释与点击遥测函数 `notifyClick`：页面加载时及用户触发点击时通过 `fetch` 向后端 `stats.php` 上报点击事件，注释直译分别为 `"Add a call to stats.php when the page loads"`（“页面加载时添加对 stats.php 的调用”）与 `"Function for sending click notification"`（“用于发送点击通知的函数”）。
* **命令混淆、LOLBin 轮换与链上配置隐匿（Push Security 监测特征）**：
  * **同形字符与元素碎片化**：页面指导文本为规避安全爬虫与正则匹配，使用西里尔同形字符与零宽连接符拼写快捷键指令，或将英文单词拆分进多个 DOM 元素（如将 `"robot"` 拆为碎片跨标签渲染）。
  * **抗分析环境探测**：普遍集成 Referrer 校验、`webdriver`/无头浏览器检测、Canvas/WebGL 指纹采集、一次性链接、地理/IP 门控与调试器陷阱。
  * **命令行规避技术**：观测到 84 种不同命令形态与 20+ 系统自带可执行程序（LOLBin）轮换，包括使用 `pcalua` 串联 `PowerShell` → `cmd` → `mshta` 并以脱字符（`^`）拆分二进制名与 URL、在 PowerShell 中通过整数数组与固定密钥按位异或（`-bxor 48`）在内存拼装下载 URL、使用 `openssl base64 -d -A` 配合 `rev`/`tr` 管道注入 `zsh`，以及在 macOS 端搭配 `echo` 假装执行 `npm install -g @openai/codex` 掩护真实下载链。
  * **区块链抗封锁（EtherHiding）**：`ERRTRAFFIC v3`、`CLEARFAKE` 与 `NOCHAIN` 均将套件配置或整段恶意 JS 写入 Polygon、BNB Smart Chain 测试网、Base 或 Ethereum Sepolia 公共链智能合约，页面加载时通过公共 RPC 读取配置，无需固定服务器域名即可一键全网轮换载荷（`NOCHAIN` 还会注册浏览器 Service Worker 实现跨访问持久化投递）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [The ClickFix Factory: First Exposure of IUAM ClickFix Generator - Unit 42](https://unit42.paloaltonetworks.com/clickfix-generator-first-of-its-kind)
  * [The numbers behind ClickFix attacks in H2 2026 - Push Security](https://pushsecurity.com/blog/the-state-of-clickfix-by-detection-data)
