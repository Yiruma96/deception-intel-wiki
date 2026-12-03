# [事件] JackFix 全屏假更新锁键与 GlitchFix（ErrTraffic）网页故意乱码命令诱导

* **攻击类型**：ClickFix命令诱导
* **活跃时间与地区**：2025.11–2026 · 全球（Windows / macOS / Android / Linux）
* **涉事软件与样本**：JackFix（投递 Rhadamanthys、Vidar 2.0、RedLine、Amadey 等多达 8 款窃密木马）、ErrTraffic TDS 套件（Censys 命名 `GlitchFix`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | • **JackFix 羞耻感高压引流**：经恶意广告将用户导入克隆的知名成人网站（如仿冒 PornHub、xHamster），利用受害者担心浏览隐私暴露的恐慌心理放大服从度；直连访问恶意 URL 则被重定向至 Google 或 Steam 以逃避安全扫描；<br>• **GlitchFix（ErrTraffic）水坑引流**：入侵正规网站后注入恶意脚本，人为篡改网页文字为乱码、扭曲页面排版并打乱鼠标指针，制造「浏览器渲染故障 / 字体缺失」假象。 | **【系统紧急更新 / 字体与渲染故障恐吓】**<br>JackFix 全屏标题：「Critical Windows Security Updates」<br>ErrTraffic 预设诱饵模板：「Browser update glitch」「Missing font glitch」 |
| **2. 剪贴板混淆投毒** | 用户点击页面任意位置或伪造的 Cloudflare Turnstile 验证框后，JS 在内存中动态拼接并向剪贴板写入重度十六进制混淆的 PowerShell / `mshta` 载荷，头部伪装成机器人验证 ID 注释。 | **【剪贴板伪装验证头】**<br>「<# I am not a robot - Cloudflare ID: 29b08a65a9582b56 #>」 |
| **3. 端内强迫交互** | • **JackFix 全屏假蓝屏锁键 + UAC 死循环轰炸**：HTML/JS 全屏模拟带旋转进度条的 Windows 更新/蓝屏界面，并**拦截封锁 `Escape`、`F11`、`F5`、`F12`、`Alt+Tab` 快捷键**阻止退出，强迫按 `Win+R` 粘贴运行；二阶段脚本落地后**无限循环弹出管理员 UAC 提权窗**，不点同意则电脑完全无法使用；<br>• **GlitchFix 转向 `Win+X` 快捷键**：绕过对 `Win+R` 运行框的监控，指导受害者按 **`Win + X` 打开高级菜单直接启动 PowerShell / Windows Terminal** 粘贴执行。 | — |
| **4. 盗刷/收割** | 提权后自动写入多项 Microsoft Defender 白名单排除项，JackFix 单次感染采用“广撒网”模式同时释放执行多达 **8 款**商业窃密木马与远控加载器（Rhadamanthys、Vidar 2.0、RedLine 等），彻底搜刮浏览器凭据与加密钱包。 | — |

### 汇聚信源与样本
* [Acronis TRU: Fake Adult Websites Pop Realistic Windows Update Screen to Deliver Stealers via ClickFix ("JackFix") (2025-11-25)](https://www.acronis.com/en/tru/posts/fake-adult-websites-pop-realistic-windows-update-screen-to-deliver-stealers-via-clickfix/)
* [Push Security: ErrTraffic Malicious Copy & Paste Kit Analysis ("GlitchFix") (2026-08-22)](https://pushsecurity.com/threat-intelligence/errtraffic)
* [PolySwarm: The Evolution of ClickFix — Mapping the Growing *Fix Family (2026-08-24)](https://blog.polyswarm.io/the-evolution-of-clickfix-mapping-the-growing-fix-family)
