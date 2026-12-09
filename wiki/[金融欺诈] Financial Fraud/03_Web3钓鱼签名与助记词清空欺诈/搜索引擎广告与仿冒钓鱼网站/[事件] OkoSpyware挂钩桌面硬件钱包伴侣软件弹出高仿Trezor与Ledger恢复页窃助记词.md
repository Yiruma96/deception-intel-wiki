# [事件] OkoSpyware挂钩桌面硬件钱包伴侣软件弹出高仿Trezor与Ledger恢复页窃助记词

* **攻击类型**：跨模块恶意软件框架（OkoBot）· ClickFix 与 GitHub 假安装包投递 + 桌面硬件钱包伴侣软件进程注入与函数挂钩（Process Injection & API Hooking）+ 高仿设备助记词恢复表单诱导（Seed Phrase Phishing Overlay）
* **活跃时间与地区**：早于 2025 年中期即开始活跃（截至 2026 年 7 月已持续活跃逾一年，Kaspersky GReAT 于 2026 年 1 月识别多起攻击并于 2026 年 7 月 15 日公开披露） · 全球超过 25 个国家（巴西、越南、加拿大、墨西哥和土耳其受影响终端用户数量最多） · 已针对数百名受害者（重点波及加密货币持有者及软件开发者），整个框架包含超过 20 个恶意载荷与植入模块
* **涉事软件与样本**：
  * **恶意框架与模块**：OkoBot 恶意框架（包含 20+ 载荷/植入物），核心组件包括 **OkoSpyware**（监控 Chromium 内核浏览器、捕获按键与目标应用窗口视频流）、**SeedHunter**（监听进程并向硬件钱包伴侣软件注入植入物）、**TookPS**（窃取并外传助记词）、**Rilide** 窃密木马、修改浏览器内存以加载并隐藏恶意扩展的加载器（Loader）；代码中包含俄语残留痕迹（技术手法常见于俄语威胁行为者，但尚无高置信度归因）
  * **伪装安装包与投递载体**：GitHub 托管的虚假软件安装包（例如伪造微软数据库管理工具 **SQL Server Management Studio (SSMS)** 安装程序）、ClickFix 社工诱导脚本
  * **受劫持官方伴侣软件与目标设备**：**Trezor Suite**、**Ledger Wallet**、**Ledger Live**（针对接入电脑的 **Trezor** 与 **Ledger** 硬件钱包）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：ClickFix 社工诱导与 GitHub 伪造工具投递

* **行为序列与强迫交互**：
  1. 攻击者主要通过两类入口将 OkoBot 框架植入受害者主机（高度倾向针对开发者群体）：
     * **ClickFix 社工诱导**：利用虚假提示或操作指引诱骗用户在终端自行运行恶意命令/代码。
     * **GitHub 伪装软件投递**：在 GitHub 上发布伪装成合法软件的恶意安装包，例如卡巴斯基研究员捕获的虚假 **SQL Server Management Studio (SSMS)** 安装程序。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段 ClickFix 页面或 GitHub 项目的具体逐字诱骗文案。

#### 阶段 2：多模块驻留、浏览器内存隐藏扩展与进程挂钩

* **行为序列与强迫交互**：
  1. OkoBot 框架在端侧部署超过 20 个功能模块，构建多维监控环境：
     * 恶意加载器直接修改 Chromium 内核浏览器内存，在用户无感知的情况下静默加载并隐藏包括 **Rilide** 窃密木马在内的恶意浏览器扩展。
     * **OkoSpyware** 模块驻留后台，持续记录键盘输入并录制目标应用程序窗口的视频流。
     * **SeedHunter** 模块持续枚举系统活动进程，一旦发现官方硬件钱包桌面管理软件（**Trezor Suite**、**Ledger Wallet** 或 **Ledger Live**）启动运行，立即向对应进程注入植入物并挂钩关键展示函数。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面文案（注入与浏览器内存篡改均在后台静默执行）。

#### 阶段 3：接入硬件钱包触发定制化高仿助记词恢复页

* **行为序列与强迫交互**：
  1. 当受害者将 **Trezor** 或 **Ledger** 硬件冷钱包接入电脑时，被 **SeedHunter** 注入并挂钩的官方伴侣软件立即触发劫持逻辑，在界面内弹出硬编码的高仿钓鱼恢复页面。
  2. 钓鱼页面针对不同品牌硬件钱包采用完全匹配原生风格的独立布局：
     * **高仿 Ledger 恢复页**：采用深色主题与 `LEDGER` 顶部标识，伪造三步验证进度条（`1 DEVICE` → `2 RECOVERY` → `3 VERIFICATION`），以“验证设备所有权（verify your device ownership）”为由，提供 `12 WORDS`、`18 WORDS`、`24 WORDS` 切换标签及逐格编号输入框，诱导用户点击 `VERIFY & CONTINUE`。
     * **高仿 Trezor 恢复页**：采用浅色卡片布局与绿色锁形徽标，在顶部弹出红色警示语“无法读取数据（Unable to read data）”，随后引导用户“尝试使用助记词恢复 Trezor（Try to Restore Trezor using your Mnemonic Phrase）”，提供 `12`、`18`、`20`、`24`、`33` 词数选项及对应编号输入框，诱导用户逐词输入并点击 `NEXT`。
* **真实诱骗原话 / 界面文案**：

> **【高仿 Ledger 硬件钱包设备所有权核验钓鱼页文案（报告实景图）】**
> * `"LEDGER — ENTER YOUR RECOVERY PHRASE"`（LEDGER —— 输入您的恢复助记词）
> * `"Please enter your recovery phrase to verify your device ownership"`（请输入您的恢复助记词以验证您的设备所有权）
> * `"1 DEVICE / 2 RECOVERY / 3 VERIFICATION"`（1 设备 / 2 恢复 / 3 验证）
> * `"12 WORDS"` / `"18 WORDS"` / `"24 WORDS"` / `"CLEAR ALL"` / `"VERIFY & CONTINUE"`（12 词 / 18 词 / 24 词 / 全部清除 / 验证并继续）

> **【高仿 Trezor 硬件钱包数据异常恢复钓鱼页文案（报告实景图）】**
> * `"! Unable to read data"`（！无法读取数据）
> * `"Try to Restore Trezor using your Mnemonic Phrase"`（尝试使用您的助记词恢复 Trezor）
> * `"How many words does your Mnemonic contain?"`（您的助记词包含多少个词？）
> * `"12"` / `"18"` / `"20"` / `"24"` / `"33"` / `"Enter word 1"` ... `"Enter word 12"` / `"NEXT"`（词数选项 / 输入第 1–12 个词 / 下一步）

![阶段 3 实景（报告原图）：Kaspersky 披露的 OkoBot/SeedHunter 挂钩弹出高仿 Ledger（左）与 Trezor（右）助记词恢复钓鱼界面截图](../../../assets/report_screenshots/p2_cred/www-kaspersky-com-b741e3e930_a47dbc1a.png)

#### 阶段 4：助记词外传与全量资产窃取

* **行为序列与强迫交互**：
  1. 受害者在桌面端高仿伴侣软件界面中逐词敲入原本物理隔离在硬件钱包中的 12/18/20/24/33 位恢复助记词。
  2. 框架中的 **TookPS** 模块随即捕获并外传助记词，同时 OkoBot 协同采集受害主机本地文件、浏览器凭据、键盘击键与目标应用窗口视频录像回传攻击者，直接接管并转移受害者硬件钱包中的加密资产。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段后续界面文案。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Kaspersky: OkoSpyware Framework Targeting Trezor & Ledger Seed Phrases](https://www.kaspersky.com/about/press-releases/kaspersky-reveals-a-new-malicious-framework-targeting-cryptocurrency-users-with-the-use-of-okospyware)
