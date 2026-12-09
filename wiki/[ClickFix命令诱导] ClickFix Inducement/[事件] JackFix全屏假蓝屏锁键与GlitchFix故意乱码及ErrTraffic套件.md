# [事件] JackFix 全屏假更新锁键与 GlitchFix（ErrTraffic）故意乱码诱导套件

* **攻击类型**：ClickFix 高压锁屏诱导（JackFix） × 网页故障制造与 TDS 套件（GlitchFix / ErrTraffic）
* **活跃时间与地区**：2025 年 9 月起出现早期站点（Acronis 于 2025-11-25 披露 JackFix）；ErrTraffic 自 2025 年初兜售、2025 年 12 月首次见诸报告并于 2026 年初至年中大规模扩散 · 面向全球（覆盖北美、欧洲、中东多行业及个人用户，支持 Windows、macOS、Android、Linux） · JackFix 单次感染并发投递多达 8 款（极端样本达 14 款）窃密木马与远控，ErrTraffic 在 2026 年 3 月不到三周内高频轮换近 20 个恶意投递域名。
* **涉事软件与样本**：
  * **JackFix 克隆站点与诱饵**：仿冒 xHamster、PornHub 等成人站点及“免费内容”页面（如 `onlimegabests[.]online`、`updatesbrows[.]app`、`verificationsbycapcha[.]center`、`securitysettings[.]live`、`lcontrols1[.]ru`–`lcontrols10[.]ru`、`dcontrols[.]pro`、`fcontrols[.]pro`、`hcontrol[.]pro` 等 29 个域名与 11 个 IP）；二阶段重型 PowerShell 体积达 20,000 词至 13 MB 以上，单次并联投递 Rhadamanthys、Vidar 2.0、RedLine、Amadey 及自研基础 `.NET` 内存加载 RAT。
  * **ErrTraffic（Censys 命名 GlitchFix）套件**：多平台恶意复制粘贴 TDS 工具包，关联 4 个 Polygon 区块链智能合约（`0x08207B087F61d7e95E441E15fd6d40BEfd6eD308`、`0xB6bC9e1D0b2fB96Ab7C47E04Cb0BE477410bC1f2`、`0x83833C5D676cA06E941A32310AE67D0890F657eE`、`0x0C7Cb01C83203aC0a50Abc3a9AFF3c9Ca727eF55`），动态解析 `cloudflare-check[.]cfd`、`myverifyblog[.]sbs`、`webanalytics-cdn[.]cfd`、`idcheckbrowese[.]codes` 等高周转域名。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高羞耻心理引流与人为制造网页故障（JackFix / GlitchFix）

* **行为序列与强迫交互**：
  1. **JackFix 成人站羞耻引流**：疑经恶意广告或弹窗将用户导流至高仿 xHamster 等站点（早期直接展示露骨画面，主流版本采用模糊背景叠加年龄确认弹窗），并故意弹出浏览器的“显示通知”权限框，诱使用户无论点击确认、拒绝还是页面空白处均触发后续劫持。
  2. **GlitchFix（ErrTraffic）条件水坑篡改**：入侵正常网站并植入分发脚本，先查验防重复 Cookie（`_cf_verified=`、`_wp_perf_ok=`）并识别屏幕尺寸与 User-Agent（自动跳过移动与平板端），随后主动破坏网页排版、将文字替换为乱码、扰动光标，制造“浏览器异常或缺少字体”的视觉实证，再弹出对应修复提示或仿冒 Cloudflare Turnstile 浮层。
* **真实诱骗原话 / 界面文案**：

> **【通知请求与 ErrTraffic 故障模板文案】**
> * `"Show notifications"`（“显示通知”——浏览器原生权限弹窗，作为诱骗点击触发器）
> * `"Browser update glitch"` / `"Font required glitch"` / `"Missing font glitch"`（ErrTraffic 内置“浏览器更新故障”“所需字体故障”“缺失字体故障”模板与假 Cloudflare Turnstile / reCAPTCHA 面板）

![阶段 1 实景（报告原图）：JackFix 仿冒 xHamster 页面通过浏览器“Show notifications”弹窗诱导点击，任意交互即触发全屏劫持](../assets/report_screenshots/p4_cf/www-acronis-com-9760d8de60_ec0d435d.png)

#### 阶段 2：全屏假 Windows 更新锁键与剪贴板混淆投毒

* **行为序列与强迫交互**：
  1. 用户一旦与 JackFix 页面交互，脚本立即请求浏览器全屏并渲染高仿 Windows 蓝屏安全更新界面（含 CSS 圆点旋转动画及推演至 95% 的安装进度），同步尝试屏蔽 `Escape`、`F11`、`F5`、`F12` 等快捷键（主流新版浏览器中 `Esc` 与 `F11` 仍可退出，但刷新与调试键受阻）。
  2. 后台利用十六进制数组动态拼接剪贴板写操作与载荷；JackFix 强迫用户在“疑似涉黄设备急需安全更新”的高压恐吓下按 `Win + R` 粘贴执行 `cmd`/`mshta` 指令。
  3. **GlitchFix 快捷键迁移**：2026 年初 ErrTraffic 广泛引导受害者按 `Win + X` 打开高级菜单直接启动 PowerShell 粘贴带假验证头的十六进制异或脚本，至 2026 年中又部分回流为短小远程加载单行指令。
* **真实诱骗原话 / 界面文案**：

> **【JackFix 全屏假更新界面与 ErrTraffic 剪贴板伪装头原话】**
> * `"Working on updates. Please do not turn off your computer. Part 3 of 3: Check security 95% complete"`（“正在处理更新。请勿关闭您的计算机。第 3 部分（共 3 部分）：安全检查 95% 完成”）
> * `"Attention! To complete the update, install the critical Security Update 1. [Win] + R 2. Ctrl + V 3. Enter"`（“注意！为完成更新，请安装关键安全更新：1. Win+R 2. Ctrl+V 3. 回车”）
> * `"<# I am not a robot - Cloudflare ID: 29b08a65a9582b56 #>"`（“我非机器人 - Cloudflare ID：29b08a65a9582b56”，ErrTraffic 剪贴板混淆头）

![阶段 2 实景（报告原图）：JackFix 全屏渲染的假 Windows 更新提示与 1.Win+R 2.Ctrl+V 3.Enter 强迫引导界面](../assets/report_screenshots/p4_cf/www-acronis-com-9760d8de60_88e7ea39.png)

#### 阶段 3：条件重定向反探测与 UAC 死循环提权轰炸

* **行为序列与强迫交互**：
  1. JackFix 一阶段 `mshta` 拉取含大量垃圾函数与编码指令的 `.odd` 文件，并继续请求二阶段服务器；该服务器对浏览器直连访问一律重定向至 Google 或 Steam 良性站，仅识别合法 PowerShell 请求特征后方返回二阶段巨型脚本。
  2. 二阶段脚本预先配置大范围 Microsoft Defender 排除列表（覆盖工作路径与各 C2 IP），随后进入死循环持续弹出管理员 UAC 提权请求；用户在未获权限前电脑操作几乎瘫痪，往往误以为是系统更新必需步骤而被迫点击允许（展开 UAC 详情反而会直接显露排除项 IP）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段独立文本话术（UAC 对话框由 Windows 系统原生弹窗呈现，利用系统更新延续心理制造强迫服从）。

#### 阶段 4：安全防护解除与多木马并发收割

* **行为序列与强迫交互**：
  1. 提权完成后生效 Defender 排除项；少数 JackFix 样本直接于内存反射加载解密的 `.NET` 远控程序，绝大多数下载器则采取“广撒网”并发模式，单次感染同步拉取执行多达 **8 款**（个别达 **14 款**）载荷，涵盖最新版 Rhadamanthys、Vidar 2.0、RedLine、Amadey 及各类加载器/RAT。
  2. ErrTraffic 在用户完成操作后借助 `postMessage` 撤除全屏验证浮层并写入 `_cf_verified` / `_wp_perf_ok` 长期 Cookie 避免重复触发，被投递的窃密载荷随即全面搜刮浏览器账号、Cookie、加密货币钱包并维持远控。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面话术。

---

### 真实样本静态逆向与代码对抗特征

* **全链路代码混淆与历史模板遗留**：JackFix 突破传统仅混淆载荷的做法，将网页剪贴板写入逻辑连同载荷一起编码进十六进制数组并在运行时拼接；`.odd` 与二阶段脚本充斥未调用的冗余垃圾代码与随机标识符（伴随疑似 AI 残留注释）；早期网页源码中尚存俄语开发注释、过时 Shockwave Flash（`pu.swf`）残片及来自联合国布干维尔停火会议记录的无意义注释文本。
* **EtherHiding 链上动态路由（ErrTraffic）**：植入脚本通过多节点冗余查询 Polygon 区块链智能合约实时解析最新钓鱼域名，再动态插入全屏高优先级层叠 `div` 与授权写剪贴板的 `iframe`，大幅增强基础设施抗封堵与多端跨平台（Windows/macOS/Android/Linux）分发灵活性。
* **高维行为映射与端侧防护要点**：核心攻击阶段归属于**初始访问**（心理施压与故障制造诱导执行）及**权限提升与防御规避**（UAC 连续弹窗提权、Defender 排除项配置与链上域名轮换）；终端重点管控 `mshta` 外部请求、浏览器全屏事件后的剪贴板高频写入与异常管理员提权循环。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Acronis TRU: Fake Adult Websites Pop Realistic Windows Update Screen to Deliver Stealers via ClickFix ("JackFix") (2025-11-25)](https://www.acronis.com/en/tru/posts/fake-adult-websites-pop-realistic-windows-update-screen-to-deliver-stealers-via-clickfix)
  * [Push Security: ErrTraffic Malicious Copy & Paste Kit Analysis ("GlitchFix") (2026-08-22)](https://pushsecurity.com/threat-intelligence/errtraffic)
  * [PolySwarm: The Evolution of ClickFix — Mapping the Growing *Fix Family (2026-08-24)](https://blog.polyswarm.io/the-evolution-of-clickfix-mapping-the-growing-fix-family)
