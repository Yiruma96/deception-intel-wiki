# [APT] 浏览器 FakeCAPTCHA、FileFix 与 CrashFix 命令诱导

* **攻击类型**：ClickFix命令诱导
* **活跃时间与地区**：2024–2026 · 全球（Windows / macOS）
* **涉事软件与样本**：Lumma Stealer（`d9ab6cfa60cc75785e31ca9b5a31dae1c33022bdb90cb382ef3ca823c627590d`、`2bc23b53bb76e59d84b0175e8cba68695a21ed74be9327f0b6ba37edc2daaeef`）、Latrodectus（`5809c889e7507d357e64ea15c7d7b22005dbf246aefdd3329d4a5c58d482e7e1`）、StealC FileFix（`70AE293EB1C023D40A8A48D6109A1BF792E1877A72433BCC89613461CFFC7B61`）、CrashFix 伪造 uBlock Origin Lite（`c46af9ae6ab0e7567573dbc950a8ffbe30ea848fac90cd15860045fe7640199c`）、macOS Atomic Stealer（AMOS）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 通过被入侵网站、SEO 投毒、伪造 Google Meet/Zoom 会议链接或恶意广告将受害者导入高仿验证/故障修复页；CrashFix 变体则先诱骗安装伪造的 `uBlock Origin Lite` 浏览器扩展，主动触发浏览器卡死崩溃。 | **【安全防护核验 / 故障报错恐吓】**<br>「Verify You Are Human」<br>「How to fix」 |
| **2. 剪贴板静默投毒** | 受害者点击网页上的复选框或「修复」按钮后，页面通过 JavaScript 静默将混淆后的 PowerShell、`mshta` 或 `curl` 下载执行指令写入系统剪贴板，并在尾部拼接伪装注释以掩盖真实命令。 | **【伪装人机验证标识】**<br>「I am not a robot – reCAPTCHA Verification ID: XXXX」<br>「Cloud Identificator: 2031」 |
| **3. 端内强迫交互** | 页面展示分步快捷键图文指引，强迫受害者自行绕过浏览器沙箱执行命令：<br>• **经典 ClickFix**：指示按 `Win + R` 打开运行框 → `Ctrl + V` 粘贴 → `Enter` 回车；<br>• **FileFix 变体**：指示在网页打开文件选择对话框 → 按 `Ctrl + L` 聚焦文件资源管理器地址栏 → `Ctrl + V` 粘贴并回车；<br>• **macOS Script Editor 变体**：通过 `applescript://` 协议直接拉起 macOS 脚本编辑器并诱导点击运行。 | **【故障修复 / 磁盘清理诱导】**<br>「No file is found」<br>「Reclaim Disk Space on your Mac」 |
| **4. 载荷落地与收割** | 受害者手动回车后，PowerShell/mshta/AppleScript 拉取并执行二阶段木马（Lumma、Latrodectus、StealC、Python RAT 或 AMOS），窃取浏览器 Cookie、保存密码、加密钱包扩展及系统凭据。 | — |

### 汇聚信源与样本
* [Proofpoint: ClickFix Social Engineering Technique Floods Threat Landscape (2024-11-18)](https://www.proofpoint.com/us/blog/threat-insight/security-brief-clickfix-social-engineering-technique-floods-threat-landscape)
* [Sekoia: ClickFix Tactic — The Phantom Meet (2024-10-17)](https://blog.sekoia.io/clickfix-tactic-the-phantom-meet/)
* [SentinelOne: How ClickFix Is Weaponizing Verification Fatigue (2025-05-22)](https://www.sentinelone.com/blog/how-clickfix-is-weaponizing-verification-fatigue-to-deliver-rats-infostealers/)
* [Unit 42: Preventing ClickFix Attack Vector (2025-07-10)](https://unit42.paloaltonetworks.com/preventing-clickfix-attack-vector/)
* [Microsoft: Think Before You ClickFix (2025-08-21)](https://www.microsoft.com/en-us/security/blog/2025/08/21/think-before-you-clickfix-analyzing-the-clickfix-social-engineering-technique/)
* [Acronis TRU: FileFix in the Wild (2025-09-16)](https://www.acronis.com/en/tru/posts/filefix-in-the-wild-new-filefix-campaign-goes-beyond-poc-and-leverages-steganography/)
* [Microsoft: ClickFix Variant CrashFix Deploying Python RAT Trojan (2026-02-05)](https://www.microsoft.com/en-us/security/blog/2026/02/05/clickfix-variant-crashfix-deploying-python-rat-trojan/)
* [Jamf: ClickFix macOS Script Editor Atomic Stealer (2026-04-08)](https://www.jamf.com/blog/clickfix-macos-script-editor-atomic-stealer/)
