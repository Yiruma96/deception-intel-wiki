# [事件] 假Google Meet音频驱动故障ClickFix弹窗诱复制运行命令投放Latrodectus

* **攻击类型**：ClickFix 社会工程学命令诱导（依托黑产套件的 Google Meet / Cloudflare Turnstile / CAPTCHA 视觉模板与挂马/恶意广告引流，诱导用户在系统运行框或终端粘贴执行脚本并投递 Latrodectus 等多类载荷）
* **活跃时间与地区**：2024 年初持续活跃至 2025 年 8 月微软专题披露（Storm-0249 于 2025 年 3 月初转向网页挂马投递 Latrodectus，`cqsf[.]live` 活跃于 2025-05-14；地下 ClickFix 构建器自 2024 年底起售卖；Lampion/Spectrum 等关联战役横跨 2025 年 3–6 月） · 全球范围（每日波及全球数千台企业及个人 Windows/macOS 终端，2025 年初即便部署 EDR 的环境仍月均录得数千台设备触发命令执行；恶意广告引流日均可将数万至数十万独立访客导流至诈骗/ClickFix 页；涵盖美国、加拿大、德国、葡萄牙、瑞士、卢森堡、法国、匈牙利、墨西哥等）
* **涉事软件与样本**：
  * **仿冒品牌与商业模板**：地下 "Win + R" ClickFix 构建器内置 **Google Meet**、Google CAPTCHA、Cloudflare Turnstile 视觉模板（订阅价 US$200–1,500/月，单次组件 US$200–500），实际观测战役还仿冒 Microsoft Word Online（`"Aw, Snap!"` 报错）、Discord（`guildmerger[.]co/verify/eminem`）、美国社会保障局 SSA（`access-ssa-gov[.]es`）、Spectrum（`panel-spectrum[.]net`）及葡萄牙税务机关
  * **恶意家族与归因集群**：**Latrodectus**（Storm-0249 驱动挂马投递）、MintsLoader（Storm-0426）、DarkGate（Storm-1607）、LummaStealer、XWorm、AsyncRAT、NetSupport、SectopRAT、ScreenConnect、Lampion、OBSCURE#BAT（改良版 r77 rootkit）、Atomic macOS Stealer（AMOS，含 Poseidon/Odyssey 变体）
  * **核心域名与 IP（含 Latrodectus 及微软披露关联 IOC）**：`cqsf[.]live`（Latrodectus 挂马命令域）、`mein-lonos-cloude[.]de`、`derko-meru[.]online`、`tesra[.]shop`、`access-ssa-gov[.]es`、`binancepizza[.]info`、`panel-spectrum[.]net`、`applemacios[.]com`、`files.catbox[.]moe/snenal.bat`、`185.234.72[.]186`、`45.94.31[.]176`、`3.138.123[.]13`、`16.171.23[.]221`、`3.23.103[.]13`、`83.242.96[.]159`、`5.8.9[.]77`
  * **微软披露样本 SHA-256**：
    * `061d378ffed42913d537da177de5321c67178e27e26fca9337e472384d2798c8`
    * `592ef7705b9b91e37653f9d376b5492b08b2e033888ed54a0fd08ab043114718`
    * `8fb329ae6b590c545c242f0bef98191965f7afed42352a0c84ca3ccc63f68629`
    * `d9ffe7d433d715a2bf9a31168656e965b893535ab2e2d9cab81d99f0ce0d10c9`
    * `f77c924244765351609777434e0e51603e7b84c5a13eef7d5ec730823fc5ebab`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

*(注：微软 2025 年 8 月研究报告将 Google Meet 明确记录为地下商业 ClickFix 构建器提供的典型视觉模板之一，并以 Storm-0249 借挂马页投递 Latrodectus 等实战案例解析该类攻击链；以下严格依据微软报告原文记录的行为序列与页面原话还原。)*

#### 阶段 1：多渠道触达（钓鱼邮件、高流量恶意广告与入侵网站挂马）

* **行为序列与强迫交互**：
  1. **入侵网站挂马（Storm-0249 / Latrodectus 路径）**：自 2025 年 3 月初起，此前依赖邮件投递 Latrodectus 的 Storm-0249 转向利用漏洞（疑似 WordPress 漏洞）入侵合法网站；访客打开正常网页后，原始页面短暂闪现，随即被替换为伪造人机验证的 ClickFix 诱骗页面。
  2. **恶意广告与钓鱼邮件路径**：部分团伙在盗版/免费在线影院页面劫持播放按钮（如点击 `"Play"` 后弹出新标签页），或发送携带 HTML 附件（如 `reports_528647.html`）、Google Ads 跳转链接（按钮 `"Download Statement"`）的邮件，将目标导流至 ClickFix 落地页。
* **真实诱骗原话 / 界面文案**：

> **【导流按钮文案】**
> * `"Download Statement"`（下载对账单）
> * `"Play"`（播放）
>
> **【原文转述话术】**
> * 仿冒美国社会保障局（SSA）的钓鱼邮件在页脚附带真实官方社媒链接以降低疑心，声称收件人的社保对账单存在问题，催促点击 `"Download Statement"` 立即处理；盗版流媒体站则借点击影片播放触发重定向。

#### 阶段 2：高仿故障/人机验证弹窗诱导点击并静默劫持剪贴板

* **行为序列与强迫交互**：
  1. 商业 ClickFix 构建器（"Win + R" 套件）支持一键切换 Google Meet、Google CAPTCHA、Cloudflare Turnstile 等模板及 6 种以上语言，在落地页弹出看似可信的故障修复提示、服务器加入验证或人机校验框。
  2. 受害者勾选验证框或点击修复/验证按钮（如 `"How to fix"`、`"Verify you are human"`、`"Verify"`、`"Alternate verification"`）后，页面播放虚假加载动画并通过浏览器 Clipboard API（`navigator.clipboard.writeText()`，旧版使用 `document.execCommand()`）将恶意命令写入系统剪贴板。
  3. 针对结构更隐蔽的页面（如 `binancepizza[.]info`），勾选事件发生在隐藏 `iframe`（`field.html`）内，通过 `postMessage("trigger")` 通知主页面执行剪贴板写入。
* **真实诱骗原话 / 界面文案**：

> **【落地页按钮与验证文案】**
> * `"Aw, Snap!"`（哎呀，崩溃了！）
> * `"How to fix"`（如何修复）
> * `"Verify you are human"`（验证您是人类）
> * `"Verify"`（验证）
> * `"Alternate verification"`（备选验证）

#### 阶段 3：诱导打开 Win+R 运行框/终端粘贴并借尾部注释遮蔽指令

* **行为序列与强迫交互**：
  1. 写入剪贴板的同时，网页弹窗切换为分步操作指引，诱导用户按下 `Win + R` 打开 Windows 运行对话框（或打开 Windows Terminal / PowerShell），执行粘贴（`Ctrl + V`）并按回车。
  2. 为打消用户疑虑并绕过部分终端多行粘贴警告，攻击者在命令行中嵌入看似正常的验证编号或安全组件字样（部分构建器还在执行后弹出诱饵 PDF 文件以继续欺骗）；在 macOS 目标（如 Spectrum 仿冒站）上，网页甚至仍展示 Windows 步骤提示，但后台剪贴板根据操作系统动态下发不同的执行脚本（macOS 下提示用户输入 `"System Password:"` 并通过目录服务校验后提权清除隔离属性）。
* **真实诱骗原话 / 界面文案**：

> **【剪贴板命令尾部常见伪装确认字串（微软统计）】**
> * `✅ "I am not a robot – reCAPTCHA Verification ID: XXXX"`（✅ “我不是机器人 – reCAPTCHA 验证 ID：XXXX”）
> * `# # I am not a robot: CAPTCHA Verification UID: XXXX\`（# # 我不是机器人：CAPTCHA 验证 UID：XXXX\）
> * `# "Human, not a robot: CAPTCHA: Verification ID: XXXX"`（# “人类，而非机器人：CAPTCHA：验证 ID：XXXX”）
> * `✔️ "Cloud identificator:XXXX"`（✔️ “云标识符：XXXX”）
> * `"Microsoft Defender Services Secure Access"`（“Microsoft Defender 服务安全访问”——混入拼接命令中的良性字样）
> * `"System Password:"`（“系统密码：”——macOS 变体弹出的凭据输入提示）

#### 阶段 4：LOLBin 无文件内存加载与 Latrodectus 等二阶段载荷落地

* **行为序列与强迫交互**：
  1. 用户在 `Win + R` 回车后，`explorer.exe` 调用底层进程创建接口拉起命令解释器或系统原生工具（LOLBins），向远端节点（如 Storm-0249 使用的 `cqsf[.]live`）请求下一阶段脚本或载荷。
  2. 多数最终载荷（包括 **Latrodectus**、LummaStealer、MintsLoader、RAT 及 rootkit）采用无文件或内存注入方式运行，借 `powershell.exe`、`mshta`、`rundll32.exe`、`msbuild.exe`、`regasm.exe` 等合法系统二进制加载 .NET 程序集或 CLR 模块，执行信息窃密、持久化或后续载荷投递（部分变体在执行后还会向 Telegram 频道或 Web 服务器回传感染状态）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **地下商业化 ClickFix 套件架构**：自 2024 年末起黑产论坛出现成熟 "Win + R" 套件，集成多品牌视觉模板（含 Google Meet、Google CAPTCHA、Cloudflare）、多语言文案、诱饵 PDF 展示、反虚拟机检测及 UAC 绕过配置，将原本手工搭建的诱骗链路工业化。
* **隐蔽 `iframe` 与现代剪贴板 API 协同**：高仿 Turnstile 站点常将复选框置于独立 `field.html` 隐藏框架中，点击后借 `runVerification()` 动画与跨域消息 `postMessage("trigger")` 解耦触发主页面 `navigator.clipboard.writeText()`，规避对单页按钮直接绑定剪贴板操作的静态审查。
* **多态命令行混淆与伪装后缀**：针对 `Win + R`（受 `MAX_PATH` 259 字符上限约束）开发出多层嵌套 `cmd.exe` / PowerShell、脱字符 `^` 转义、字符串切片拼接（如通过 `&` 连接和 `$1` 索引取值）、Base64 编码及脚本重命名为 `.mp3`/`.mp4`/`.ogg` 或双扩展名（如 `.hta.mp4`）等混淆技巧，同时在命令行末尾追加含图标的假 CAPTCHA 验证 ID 掩盖真实指令。
* **Windows Run 对话框取证锚点**：经 `Win + R` 成功执行的指令会加载 `tiptsf.dll` 并在注册表 `CurrentVersion\Explorer\RunMRU` 中留存历史记录（执行失败则不落盘），同时表现为 `explorer.exe` 直接派生 `powershell`、`mshta`、`rundll32`、`wscript`、`curl` 等异常子进程链。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Microsoft Security Blog: Analyzing ClickFix Social Engineering](https://www.microsoft.com/en-us/security/blog/2025/08/21/think-before-you-clickfix-analyzing-the-clickfix-social-engineering-technique)
