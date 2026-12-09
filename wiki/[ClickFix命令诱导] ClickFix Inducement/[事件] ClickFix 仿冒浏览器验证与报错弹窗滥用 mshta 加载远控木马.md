# [事件] ClickFix 仿冒浏览器验证与报错弹窗滥用 mshta 加载远控木马

* **攻击类型**：ClickFix 命令诱导 · 假浏览器报错/人机校验剪贴板劫持与离地脚本加载
* **活跃时间与地区**：2024-03 至 2025-09 规模化活跃（Proofpoint 披露 2024-03 至 2024-10 多波战役，Splunk 于 2025-09 发布跨年分析；关联本地实样捕获至 2026-12）· 全球范围（波及欧美、瑞士及乌克兰等地区企业、开发团队与政府机构）· 定量指标：伪造 GitHub 安全警报战役波及全球至少 300 家组织；Splunk 在 12 起独立攻击中识别出几乎完全一致的 `stageClipboard` 模板，单次感染中观测到最多同时部署 5 种不同恶意软件家族。
* **涉事软件与样本**：
  * **仿冒应用与诱饵品牌**：Google Chrome、Microsoft Word、Google reCAPTCHA、Cloudflare（及 Cloudflare WARP）、GitHub（`github-scanner[.]com`）、瑞士电商 Ricardo（`ricardo[.]aljiri[.]es`）、ChatGPT / PromtCraft 恶意广告（`promtcraft[.]online` / `promptcraft[.]online`）、虚假软件更新发件人 `Security Agent <resizenreyl6@web[.]de>`、乌克兰政务/文档主题（疑涉 `UAC-0050`）及交通运输/物流行业定制页面；开源诱饵套件 `reCAPTCHA Phish`。
  * **恶意家族与离地载体**：`XWorm`（含 HVNC 插件及 `SharpHide` 隐藏注册表持久化）、`AsyncRAT`、`Lumma Stealer`、`NetSupport RAT`、`Brute Ratel C4`、`Latrodectus`、`PureLog Stealer`、`Redline Stealer`、`Vidar Stealer`、`Quasar RAT`、`Danabot`、`DarkGate`、`Lucky Volunteer`、`PureHVNC`、`ClickFix-MoneyLoader`、`ClickFix-JScript`；离地工具 `mshta.exe`、`powershell.exe`、`RegAsm`、`BitsTransfer`、`7zip`；混淆套件 `ProtWare HTML Guardian Personal Edition`。
  * **权威报告核心 IOC 与哈希（SHA-256）**：`185[.]147[.]124[.]40/Capcha[.]html`（XWorm C2 `185[.]147[.]124[.]40:4404`）、`github-scanner[.]com/l6E.exe`（Lumma C2 `eemmbryequo[.]shop` 等及 `steamcommunity[.]com/profiles/76561199724331900`）、`185[.]91[.]69[.]119`（AsyncRAT C2）、`188[.]119[.]113[.]152/x64_stealth[.]dll`（Brute Ratel C2 `Greshunka[.]com` 等 / Latrodectus C2 `rilomenifis[.]com`）、`31[.]214[.]157[.]49/chrome[.]zip`（`178[.]215[.]224[.]252/v10/ukyh[.]php`）、`jessespridecharters[.]com/v/`、`yogasitesdev[.]wpengine[.]com/2/15.ps1`；SHA-256 含 `d9ab6cfa60cc75785e31ca9b5a31dae1c33022bdb90cb382ef3ca823c627590d`、`d737637ee5f121d11a6f3295bf0d51b06218812b5ec04fe9ea484921e905a207`（Lumma Stealer）、`5d5b4f259ef3b3d20f6ef1a63def6dee9326efe2b7b7b7e474008aa978f1f19b`、`e726d3324ca8b9a8da4d317c5d749dd0ad58fd447a2eb5eee75ef14824339cd5`（AsyncRAT）。
  * **关联本地实样（4 份）**：`LummaStealer-ClickFix`（`Your file is ready!.htm`）SHA-256 `6bd0257f45b4ed35455ccbb648bc727ac6bb0dbe5ca043ef85924e4ee466a12a`；`ClickFix-JScript`（`smpackage.js`）SHA-256 `ba44ca2e7aaacbda5ed0f0e916fc3010cc0815b152ecd5d8a0bdccc7124af067`；`ClickFix-MoneyLoader`（`deploy.ps1`）SHA-256 `4520efe170d891bdf640b61969a98fcce6aef933c9badca4b12b2bc247ef8db7`；`FakeCaptcha-PureHVNC-BAT`（`inv.bat`）SHA-256 `7a2cb732e58e653ebc09553930861bc08d76875cb8d2d1b0c87565282e74eaa5`（完整路径见文末归档）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：多渠道鱼叉投递、恶意广告与被黑网站引流

* **行为序列与强迫交互**：
  1. **早期与批量分流（2024-03 至 2024-10）**：最初见于 `TA571` 与 `ClearFake` 簇，后续扩展至多类未归因团伙，通过被黑网页、SEO 盗版资源、电子邮件链接及 `Report_<数字>.html` / `scan_doc_<数字>.html` 或压缩 HTML 附件触达受害者。
  2. **典型定向诱饵**：2024-09-18 利用真实 GitHub Issue/评论邮件通知机制向项目维护者发送伪造安全漏洞警告并引流至仿冒域名（影响至少 300 家组织）；2024-09 面向瑞士机构发送德语仿冒 Ricardo 邮件；2024-10 通过大型科技站 Outbrain 广告位投放「ChatGPT」主题广告导流至 `promtcraft[.]online`；2024-10-31 疑涉 `UAC-0050` 以乌克兰语邮件及压缩 HTML 附件投递。
* **真实诱骗原话 / 界面文案**：

> **【邮件主题与广告诱饵文案】**
> * `"Important Software Update: Action Required."`（2024-09-05 伪装安全更新邮件主题：“重要软件更新：需要采取行动。”）
> * `"Unlock the Power of ChatGPT"`（2024-10 Outbrain 恶意广告引流文案：“解锁 ChatGPT 的力量”）
>
> **【本地实样 `6bd0257f` 假下载准备进度条文案】**
> * `"Your File is Getting Ready..."` / `"🛠️ File is being compiled..."` / `"✅ Ready!"`（“您的文件正在准备中…… / 文件正在编译打包中…… / 已就绪！”）

![阶段 1 实景（报告原图）：Proofpoint 统计的 2024 年 3 月至 10 月观测到的 ClickFix 战役月度数量变化趋势](../assets/report_screenshots/p4_cf/www-proofpoint-com-8d76d717ce_4d0e95f1.png)

#### 阶段 2：假浏览器报错与高仿 reCAPTCHA 界面渲染及剪贴板覆写

* **行为序列与强迫交互**：
  1. 受害者打开落地页或 HTML 附件后，前端弹出高仿 Google Chrome「崩溃/缺失根证书」对话框、Microsoft Word 编码异常弹窗，或基于开源 `reCAPTCHA Phish` 改造的「验证您是真人」窗口（统一引用 Google reCAPTCHA 官方徽标、Font Awesome 图标与 Cloudflare CDN 资源及隐私/条款链接增强可信度）。
  2. 用户点击「Fix it」「How to fix」「Solution」或「我不是机器人」复选框时，页面脚本借助 `navigator.clipboard.writeText()` 或隐藏 `<textarea>` 配合 `document.execCommand("copy")` 静默写入攻击指令，并在尾部追加伪装验证哈希注释（如 `✅ "I am not a robot - reCAPTCHA Verification Hash: ..."`），使后续粘贴窗口优先呈现无害文本。
  3. 在本地关联样本 `6bd0257f`（`Your file is ready!.htm`）中，页面先通过工作量证明（MD5）与 6 组公网 IP 接口过滤爬虫，再动态篡改只读下载框并伪装「Copy Link」与压缩包密码 `2025` 触发剪贴板替换。
* **真实诱骗原话 / 界面文案**：

> **【Proofpoint 披露早期假 Chrome 报错与附件按钮文案】**
> * `"Aw, Snap! Something went wrong while displaying this webpage."`（“哦豁！显示此网页时出现问题。”）
> * `"To display this web page correctly, please install the root certificate. Click the \"Fix it\" button and follow the further instructions."`（“为正确显示此网页，请安装根证书。点击 ‘Fix it’ 按钮并按照后续说明操作。”）
> * `"Verify You Are Human"` / `"Solution"` / `"How to fix"`（“验证您是真人” / HTML 附件修复按钮：“解决方案” / “如何修复”）
>
> **【Splunk 披露假 reCAPTCHA 模板与剪贴板掩护后缀】**
> * `「私はロボットではありません」` / `<h2>あなたがロボットではないことを確認します</h2>`（日文版报告对应模板：“我不是机器人 / 验证您不是机器人”）
> * `✅ "I am not a robot - reCAPTCHA Verification Hash: 328459"`（剪贴板命令尾部伪装字符串：“我不是机器人 - reCAPTCHA 验证哈希：328459”）
>
> **【本地实样 `6bd0257f` 假下载就绪文案】**
> * `"Your file is ready!"` / `"✔️ Your file is ready and verified"` / `"📋 Copy Link"` -> `"✓ Copied!"` / `"🔐 Archive password: 2025"`（“您的文件已准备就绪并验证通过 / 复制链接 -> 已复制 / 压缩包密码：2025”）

![阶段 2 实景（报告原图）：早期 ClearFake 假冒 Google Chrome 根证书错误弹窗及引导打开 PowerShell 粘贴执行的界面截图](../assets/report_screenshots/p4_cf/www-proofpoint-com-8d76d717ce_92d851f5.png)

#### 阶段 3：诱导快捷键调起运行框 / 终端手动粘贴并触发 mshta 离地执行

* **行为序列与强迫交互**：
  1. 页面展示清晰的逐步指引，诱导用户按下 `Win + R` 打开「运行」对话框或打开 Windows Terminal / PowerShell，随后按 `Ctrl + V`（或右键粘贴）并回车执行；部分无自动复制脚本的软件更新邮件则直接诱导用户手动复制执行编码后的脚本指令。
  2. 在 ChatGPT 恶意广告链中，运行框调用系统 `mshta.exe` 访问经 `ProtWare HTML Guardian Personal Edition` 混淆的远程 HTA/HTML 页面，进而隐蔽拉起两路远程 PowerShell 脚本；另有变体通过隐藏窗口 PowerShell 或 `BitsTransfer`、`7zip`（如解压口令 `"fJgGDNG_yudnt4YBJtYJfnJ"`）加载后续组件。
  3. 关联本地样本呈现多种二阶段变形：`deploy.ps1`（`4520efe1`）伪造「Cloudflare WARP Security Update」控制台界面并借助官方 Adoptium OpenJDK 17 运行远程 `.jar`；`inv.bat`（`7a2cb732`）借助 `conhost.exe --headless` 拉起 32 位隐藏 PowerShell。
* **真实诱骗原话 / 界面文案**：

> **【Proofpoint 截图与本地实样操作引导原话】**
> * `"1. Right-click the Start button and run \"Windows PowerShell\" (\"Windows Terminal\")."` / `"2. Right-click in the console window. Wait for the operation to complete and reload the page."`（假 Chrome 弹窗引导：“1. 右键点击开始按钮并运行 ‘Windows PowerShell’（‘Windows Terminal’）。2. 在控制台窗口中右键点击。等待操作完成并重新加载页面。”）
> * `"1. Copy the download link below"` / `"2. Paste it into your browser's address bar"` / `"3. Start downloading the file"`（本地样本 `6bd0257f`：“1. 复制下方的下载链接；2. 粘贴至浏览器地址栏；3. 开始下载文件”）
> * `"Cloudflare WARP Security Update"` / `"Applying security update"` / `"Verification Passed"` / `"Secure tunnel established."`（本地样本 `4520efe1` 控制台伪装文案：“Cloudflare WARP 安全更新 / 正在应用安全更新 / 验证通过 / 安全隧道已建立。”）

#### 阶段 4：多族窃密器与远控木马落地（XWorm / AsyncRAT / Lumma / PureHVNC）

* **行为序列与强迫交互**：
  1. **`mshta` → `RegAsm` 内存植入**：在 ChatGPT 伪装链中，第一路脚本经 `RegAsm` 内存解码运行内置 HVNC 插件的 `XWorm` 以获取全量远程桌面操控能力；第二路脚本运行 `SharpHide` 工具写入隐藏注册表启动项实现开机持久化。
  2. **多载荷并发投递**：其他同期 ClickFix 链分别落盘或内存加载 `AsyncRAT`、`Lumma Stealer`、`NetSupport RAT`、`Brute Ratel C4`、`Latrodectus` 及 `Lucky Volunteer`（单次感染最高观测到 5 个家族并发投放），窃取浏览器密码、Cookie、信用卡与加密钱包，或建立长期远控通道。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **网页侧欺骗结构与剪贴板掩护模式（Splunk ClickGrab 分析及实样 `6bd0257f`）**：
  * 落地页普遍组合 `<div class="recaptcha-box">` 仿冒框架、合法第三方图标与 CDN 样式库，并利用 `stageClipboard` 函数在命令行末尾追加 `#` 注释与伪装验证哈希文案以欺骗视觉；HTML 附件及着陆页还采用字符串反转、`noindex` 防抓取、工作量证明计算与多端点出口 IP 探针规避爬虫分析。
* **二阶段脚本与加载器对抗演化（综合 Proofpoint 报告及 4 份本地实样）**：
  * **商业/虚拟机混淆壳**：前端 HTA 借助 `ProtWare HTML Guardian` 加密；本地二阶段脚本 `smpackage.js`（`ba44ca2e`）长达 `165.4 KB`，依托 `globalThis` 等多运行时探针与 `vmG_516a69` 属性描述符代理隐藏异步通信，核心字节码经自定义字符表解码并由 `Reflect.apply` 间接调度；`inv.bat`（`7a2cb732`）膨胀至 `568 KB`，通过未定义英文生僻词环境变量宏及多语系 Unicode 符号（康熙部首、易经卦象等）逐字符切割指令，经 `cmd.exe` 原生环境变量折叠自还原。
  * **白名单篡改与自带合法运行时（BYOR）**：`deploy.ps1`（`4520efe1`）执行前调用 `Add-MpPreference` 将自身目录及 `java.exe`/`javaw.exe` 加入 Windows Defender 排除列表，随后从 GitHub 官方仓库拉取带正版签名的 Adoptium OpenJDK 17 运行远端 `.jar`，并经由 `Win32_Process.Create` 脱离控制台窗口驻留。
* **防御缓解要点**：建议从「进程执行管控、脚本策略收敛、剪贴板交互拦截」三类父类控制展开治理：通过应用控制策略（如 WDAC）拦截非授权场景调用 `mshta.exe`、`hh.exe` 与 `RegAsm`；启用 PowerShell 受限语言模式并严格监控非安装程序的 `Add-MpPreference` 调用；结合策略禁用 `Win+R` 运行快捷键或采用浏览器/终端剪切板审查机制（如 PasteEater 理念）在粘贴执行前显式暴露被注释隐藏的完整命令行。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ClickFix Malware & Social Engineering Threat Grows - Proofpoint](https://www.proofpoint.com/us/blog/threat-insight/security-brief-clickfix-social-engineering-technique-floods-threat-landscape)
  * [Unveiling Fake CAPTCHA and ClickFix Attacks - Splunk](https://www.splunk.com/ja_jp/blog/security/unveiling-fake-captcha-clickfix-attacks.html)
* **真实下载样本**：
  * MalwareBazaar（`LummaStealer-ClickFix` `Your file is ready!.htm`，SHA-256：`6bd0257f45b4ed35455ccbb648bc727ac6bb0dbe5ca043ef85924e4ee466a12a`）：[bazaar.abuse.ch/sample/6bd0257f45b4ed35455ccbb648bc727ac6bb0dbe5ca043ef85924e4ee466a12a/](https://bazaar.abuse.ch/sample/6bd0257f45b4ed35455ccbb648bc727ac6bb0dbe5ca043ef85924e4ee466a12a/) | 本地总库：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/raw_archives/LummaStealer-ClickFix_6bd0257f45b4_6bd0257f45b4ed35455ccbb648bc727ac6bb0dbe5ca043ef85924e4ee466a12a.zip`、`payloads/LummaStealer-ClickFix_6bd0257f45b4ed35.htm` | 解析档案：`wiki/[ClickFix命令诱导] ClickFix Inducement/[sample] ClickFix_202509_LummaStealer_YourFileIsReady_5xIPRecon_6bd0257f.md`
  * MalwareBazaar（`ClickFix-JScript` `smpackage.js`，SHA-256：`ba44ca2e7aaacbda5ed0f0e916fc3010cc0815b152ecd5d8a0bdccc7124af067`）：[bazaar.abuse.ch/sample/ba44ca2e7aaacbda5ed0f0e916fc3010cc0815b152ecd5d8a0bdccc7124af067/](https://bazaar.abuse.ch/sample/ba44ca2e7aaacbda5ed0f0e916fc3010cc0815b152ecd5d8a0bdccc7124af067/) | 本地总库：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/ClickFix-JScript_ba44ca2e7aaa_ba44ca2e7aaacbda5ed0f0e916fc3010cc0815b152ecd5d8a0bdccc7124af067.zip`、`payloads/ClickFix-JScript_ba44ca2e7aaacbda.js` | 解析档案：`wiki/[ClickFix命令诱导] ClickFix Inducement/[sample] ClickFix_2026Dec_SMPackage_GlobalThisVMObfJS_ba44ca2e.md`
  * MalwareBazaar（`ClickFix-MoneyLoader` `deploy.ps1`，SHA-256：`4520efe170d891bdf640b61969a98fcce6aef933c9badca4b12b2bc247ef8db7`）：[bazaar.abuse.ch/sample/4520efe170d891bdf640b61969a98fcce6aef933c9badca4b12b2bc247ef8db7/](https://bazaar.abuse.ch/sample/4520efe170d891bdf640b61969a98fcce6aef933c9badca4b12b2bc247ef8db7/) | 本地总库：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/ClickFix-MoneyLoader_4520efe170d8_4520efe170d891bdf640b61969a98fcce6aef933c9badca4b12b2bc247ef8db7.zip`、`payloads/ClickFix-MoneyLoader_4520efe170d891bd.ps1` | 解析档案：`wiki/[ClickFix命令诱导] ClickFix Inducement/[sample] ClickFix_MoneyLoader_2026Dec_CloudflareWARP_AdoptiumJRE_4520efe1.md`
  * MalwareBazaar（`FakeCaptcha-PureHVNC-BAT` `inv.bat`，SHA-256：`7a2cb732e58e653ebc09553930861bc08d76875cb8d2d1b0c87565282e74eaa5`）：[bazaar.abuse.ch/sample/7a2cb732e58e653ebc09553930861bc08d76875cb8d2d1b0c87565282e74eaa5/](https://bazaar.abuse.ch/sample/7a2cb732e58e653ebc09553930861bc08d76875cb8d2d1b0c87565282e74eaa5/) | 本地总库：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/FakeCaptcha-PureHVNC-BAT_7a2cb732e58e_7a2cb732e58e653ebc09553930861bc08d76875cb8d2d1b0c87565282e74eaa5.zip`、`payloads/FakeCaptcha-PureHVNC-BAT_7a2cb732e58e653e.bat` | 解析档案：`wiki/[ClickFix命令诱导] ClickFix Inducement/[sample] Windows_202603_FakeCaptcha_PureHVNC_InvBAT_568KB_DictAndCJKUnicode_EnvObf_7a2cb732.md`
