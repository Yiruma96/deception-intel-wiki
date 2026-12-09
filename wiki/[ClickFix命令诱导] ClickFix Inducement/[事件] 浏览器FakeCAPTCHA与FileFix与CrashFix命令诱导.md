# [事件] 浏览器FakeCAPTCHA与FileFix与CrashFix命令诱导

* **攻击类型**：ClickFix 命令诱导（涵盖经典 FakeCAPTCHA / 假报错 / 假会议 ClickFix、FileFix 文件上传地址栏诱导、CrashFix 恶意扩展致崩诱导及 macOS `applescript://` Script Editor 诱导）
* **活跃时间与地区**：2024年3月—2026年4月 · 全球范围（覆盖美国、加拿大、瑞士、德国、乌克兰、葡萄牙、卢森堡、法国、匈牙利、墨西哥及亚太等，同时影响 Windows 与 macOS）。定量指标：Proofpoint 2024年3–10月单月最多观测到 15 起战役（9月峰值），其中 2024年9月 GitHub 漏洞通知战役波及全球至少 300 家组织；Unit 42 统计 2025年上半年已协助处置近 12 起由 ClickFix 引发的应急响应事件；Microsoft Threat Intelligence 披露 2025年初每月有数千台企业与终端设备在已启用 EDR 的情况下触发 ClickFix 命令，2025年4月单日即可通过恶意广告重定向导流数万至数十万独立访客；Acronis TRU 披露 2025年 ClickFix 攻击总量激增超 500%，其监测的 FileFix 站点内嵌 16 种语言本地化文案。
* **涉事软件与样本**：
  * **恶意家族与载荷**：`Lumma Stealer`、`Latrodectus`、`Brute Ratel C4`、`NetSupport RAT`、`DarkGate`、`AsyncRAT` / `PureLog Stealer`、`XWorm`（含 HVNC 插件）、`SectopRAT`、`MintsLoader`、`Lampion`、`Stealc`、`Rhadamanthys`、`StealC`、`ModeloRAT`（Python RAT）、`r77` Rootkit（OBSCURE#BAT）、`Lucky Volunteer`、`ScreenConnect`（合法远控工具被滥用）、`Atomic macOS Stealer (AMOS)`。
  * **涉案开源工具与黑产套件**：GitHub 开源演示工具 `reCAPTCHA Phish`、`ClearFake` JS 注入框架、地下论坛兜售的 `"Win + R"` ClickFix 生成器（月租 200–1,500 美元或一次性买断 200–500 美元）。
  * **关键恶意浏览器扩展与载荷 SHA-256**：
    * **Lumma Stealer**：`d9ab6cfa60cc75785e31ca9b5a31dae1c33022bdb90cb382ef3ca823c627590d`、`d737637ee5f121d11a6f3295bf0d51b06218812b5ec04fe9ea484921e905a207`、`2bc23b53bb76e59d84b0175e8cba68695a21ed74be9327f0b6ba37edc2daaeef`（`PartyContinued.exe`）、`06efe89da25a627493ef383f1be58c95c3c89a20ebb4af4696d82e729c75d1a7`（`Boat.pst` CAB 包）。
    * **Latrodectus**：`5809c889e7507d357e64ea15c7d7b22005dbf246aefdd3329d4a5c58d482e7e1`（`libecf.dll`）、`52e6e819720fede0d12dcc5430ff15f70b5656cbd3d5d251abfc2dcd22783293`（PowerShell 下载器）、`57e75c98b22d1453da5b2642c8daf6c363c60552e77a52ad154c200187d20b9a`（JS 下载器）、`33a0cf0a0105d8b65cf62f31ec0a6dcd48e781d1fece35b963c6267ab2875559`（JS 下载器）。
    * **NetSupport RAT 加载器与本体**：`CBAF513E7FD4322B14ADCC34B34D793D79076AD310925981548E8D3CFF886527`（`msvcp140.dll`）、`506ab08d0a71610793ae2a5c4c26b1eb35fd9e3c8749cd63877b03c205feb48a`（`libsqlite3-0.dll`）、`5C762FF1F604E92ECD9FD1DC5D1CB24B3AF4B4E0D25DE462C78F7AC0F897FC2D`（`data_3.bin`）、`9DCA5241822A0E954484D6C303475F94978B6EF0A016CBAE1FBA29D0AED86288`（`data_4.bin`）、`3ACC40334EF86FD0422FB386CA4FB8836C4FA0E722A5FCFA0086B9182127C1D7`（`client32.exe`）。
    * **Fake Google Meet 集群（Stealc / Rhadamanthys / AMOS）**：`92a8cc4e385f170db300de8d423686eeeec72a32475a9356d967bee9e3453138`（`fix-error` HTA）、`a834be6d2bec10f39019606451b507742b7e87ac8d19dc0643ae58df183f773c`（`stealc.exe`）、`2853a61188b4446be57543858adcc704e8534326d4d84ac44a60743b1a44cbfe`（`ram.exe`）、`94379fa0a97cc2ecd8d5514d0b46c65b0d46ff9bb8d5a4a29cf55a473da550d5`（`Launcher_v1.94.dmg`）。
    * **FileFix（StealC，9 个关联哈希）**：`70AE293EB1C023D40A8A48D6109A1BF792E1877A72433BCC89613461CFFC7B61`、`06471E1F500612F44C828E5D3453E7846F70C2D83B24C08AC9193E791F1A8130`、`08FD6813F58DA707282915139DB973B2DBE79C11DF22AD25C99EC5C8406B234A`、`2654D6F8D6C93C7AF7B7B31A89EBF58348A349AA943332EBB39CE552DDE81FC8`、`FD30A2C90384BDB266971A81F97D80A2C42B4CEC5762854224E1BC5C006D007A`、`1D9543F7C0039F6F44C714FE8D8FD0A3F6D52FCAE2A70B4BC442F38E01E14072`、`1801DA172FAE83CEE2CC7C02F63E52D71F892D78E547A13718F146D5365F047C`、`7022F91F0534D980A4D77DF20BEA1AE53EE02F7C490EFBFAE605961F5170A580`、`B3CE10CC997CD60A48A01677A152E21D4AA36AB5B2FD3718C04EDEF62662CEA1`。
    * **CrashFix 假扩展与载荷**：恶意扩展 ID `cpcdkmjddocikjdkbbeiaafnpdbdafmi`（伪装 `uBlock Origin Lite`，SHA-256：`c46af9ae6ab0e7567573dbc950a8ffbe30ea848fac90cd15860045fe7640199c`、`01eba1d7222c6d298d81c15df1e71a492b6a3992705883c527720e5b0bab701a`、`6f7c558ab1fad134cbc0508048305553a0da98a5f2f5ca2543bc3e958b79a6a3`、`3a5a31328d0729ea350e1eb5564ec9691492407f9213f00c1dd53062e1de3959`、`6461d8f680b84ff68634e993ed3c2c7f2c0cdc9cebb07ea8458c20462f8495aa`、`37b547406735d94103906a7ade6e45a45b2f5755b9bff303ff29b9c2629aa3c5`）、`ct.exe`（重命名自 `finger.exe`，SHA-256：`beb0229043741a7c7bfbb4f39d00f583e37ea378d11ed3302d0a2bc30f267006`）、`script.ps1`（SHA-256：`c76c0146407069fd4c271d6e1e03448c481f0970ddbe7042b31f552e37b55817`）。
    * **其它关联载荷与下载源**：疑似 AsyncRAT（`5d5b4f259ef3b3d20f6ef1a63def6dee9326efe2b7b7b7e474008aa978f1f19b`、`e726d3324ca8b9a8da4d317c5d749dd0ad58fd447a2eb5eee75ef14824339cd5`）、Microsoft 披露 5 个涉案 Web/文件 SHA-256（`061d378ffed42913d537da177de5321c67178e27e26fca9337e472384d2798c8`、`592ef7705b9b91e37653f9d376b5492b08b2e033888ed54a0fd08ab043114718`、`8fb329ae6b590c545c242f0bef98191965f7afed42352a0c84ca3ccc63f68629`、`d9ffe7d433d715a2bf9a31168656e965b893535ab2e2d9cab81d99f0ce0d10c9`、`f77c924244765351609777434e0e51603e7b84c5a13eef7d5ec730823fc5ebab`）。
  * **核心恶意域名与 C2 基础设施**：
    * *Landing / 仿冒域名*：`github-scanner[.]com`、`ricardo[.]aljiri[.]es`、`promtcraft[.]online`、`oktacheck.it[.]com`、`docusign.sa[.]com`、`doccsign.it[.]com`、`dosign.it[.]com`、`iplogger[.]co`、`mein-lonos-cloude[.]de`、`access-ssa-gov[.]es`、`binancepizza[.]info`、`panel-spectrum[.]net`、`guildmerger[.]co`、`meet[.]google[.]com-join[.]us` 等 7 个假 Google Meet 域名、`us01web-zoom[.]us` 等 Zoom 仿冒集群、`facebook[.]meta-software-worldwide[.]com` 等 FileFix 域名、`www[.]nexsnield[.]com`（CrashFix 扩展遥测域名）、`dryvecar[.]com`（macOS Script Editor）。
    * *C2 与载荷托管*：`eemmbryequo[.]shop`、`sumeriavgv[.]digital`、`webbs[.]live`、`mh-sns[.]com`、`lasix20[.]com`、`80.77.23[.]48`、`95.182.97[.]58`、`91.103.140[.]200:9078`、`85.209.11[.]155`、`77.221.157[.]170:3004`、`185[.]147[.]124[.]40:4404`、`77[.]90[.]153[.]225`、`69[.]67[.]173[.]30`、`144[.]31[.]221[.]197`、`158[.]247[.]252[.]178`、`170[.]168[.]103[.]208`、`applemacios[.]com`、Cloudflare Quick Tunnels（`*.trycloudflare[.]com`）及 Bitbucket/Dropbox 公开托管链接。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：多渠道触达与高仿情境诱饵（邮件、GitHub 通知、恶意广告、被黑网站与恶意扩展）

* **行为序列与强迫交互**：
  1. **电子邮件与 HTML 附件 / 跳转链（2024年3月—2025年6月）**：
     * **Storm-1607 / TA571（2024年3–6月）**：向美国和加拿大组织发送数万封支付/发票主题邮件，内附 `reports_528647.html`、`Report_<数字>.html` 或 `scan_doc_<数字>.html`，打开即渲染伪造 Microsoft Word 新建文档界面及报错弹窗。
     * **无链接纯文本更新邮件（2024年9月5日）**：发件人伪装为 `Security Agent <resizenreyl6@web[.]de>`，邮件正文不含任何恶意附件或链接，仅提示存在严重软件漏洞并直接附上编码后的 PowerShell“更新指令”。
     * **GitHub 通知滥用（2024年9月18日）**：攻击者在公开代码仓库创建 Issue 或发表安全警告评论，利用 GitHub 官方邮件通知机制向仓库维护者发送“安全漏洞”警告邮件，诱导点击跳转至仿冒站点 `github-scanner[.]com`，波及全球至少 300 家组织。
     * **乌克兰语靶向邮件（2024年10月31日，疑似 UAC-0050）**：使用乌克兰语发送文件共享邮件并附带压缩 HTML，诱导打开后显示英文版假 reCAPTCHA 页面。
     * **仿冒美国社会保障局（SSA，2025年6月）**：借用被黑巴西合法域名发信，谎称收件人社保对账单异常；`Download Statement` 按钮套用 Google Ads URL 重定向掩盖真实跳向西班牙顶级域名 `access-ssa-gov[.]es`（背景模糊化仿冒 SSA 官网）。
     * **葡萄牙 Lampion 战役（2025年5–6月）**：先向葡萄牙（后扩展至瑞士、卢森堡、法国、匈牙利、墨西哥）政企与金融交通机构发送带 ZIP 附件的钓鱼邮件，内含 HTML 重定向至伪造的葡萄牙税务局网站。
  2. **恶意广告、SEO 投毒与盗版流媒体劫持（2024年10月—2026年1月）**：
     * **ChatGPT 主题广告（2024年10月）**：通过大型科技媒体上的 Outbrain 信息流广告投放 `"Unlock the Power of ChatGPT"`，导流至伪装 LLM 提示词工具 `promtcraft[.]online` 的假验证社区页。
     * **盗版电影弹窗（2025年4月）**：用户在免费流媒体网站点击“Play”按钮时，新标签页弹出 ClickFix 假验证页，日均导流数万至数十万独立访客。
     * **CrashFix 恶意广告与浏览器崩溃（2026年1月）**：用户搜索广告拦截器时误点恶意广告，跳转至 Chrome Web Store 安装高仿 `uBlock Origin Lite` 的恶意扩展（ID：`cpcdkmjddocikjdkbbeiaafnpdbdafmi`）；扩展将安装/卸载 UUID 上报至仿冒域名 `www[.]nexsnield[.]com` 后延迟潜伏，随后制造死循环触发浏览器拒绝服务崩溃，并弹出伪造的 `CrashFix` 安全警告弹窗。
  3. **假视频会议与被黑网站劫持（2024年10月—2025年9月）**：
     * **假 Google Meet / Zoom 会议（Sekoia 归因俄语团伙 SNE 与 Scamquerteo）**：向 Web3/加密资产从业者分发高度仿真的会议链接（如 `hxxps://meet[.]google[.]com-join[.]us/wmq-qcdn-orj`），打开后弹出麦克风/耳机故障提示框。
     * **被黑网站 Web 注入与假苹果维护页**：Storm-0249 等利用 WordPress 漏洞注入脚本（含 ClearFake），短暂显示原网页后整页替换为 Cloudflare Turnstile、DocuSign（`docusign.sa[.]com`）、Okta（`oktacheck.it[.]com`）、Discord（`guildmerger[.]co/verify/eminem`）或 Spectrum（`panel-spectrum[.]net`）验证框；FileFix 战役则仿冒 Meta/Facebook 安全中心，恐吓受害者账号已被举报将在 7 天内停用、180 天内永久删除；Jamf 披露的 macOS 战役则仿冒苹果官方支持页，标题为帮用户释放 Mac 磁盘空间。
* **真实诱骗原话 / 界面文案**：

> **【邮件主题与广告引流原话（Proofpoint / Microsoft 报告披露）】**
> * 假安全更新邮件发件人与主题：`From: Security Agent <resizenreyl6@web[.]de>` / `Subject: Important Software Update: Action Required.`（“重要软件更新：需要立即操作。”）
> * 假美国社保局（SSA）邮件按钮：`"Download Statement"`（“下载对账单”）
> * Outbrain 恶意广告文案：`"Unlock the Power of ChatGPT"`（“解锁 ChatGPT 的强大功能”）
>
> **【假报错 / 假安全申诉 / 假苹果维护页界面文案（Proofpoint / Acronis / Jamf / Microsoft）】**
> * 早期 ClearFake 假 Google Chrome 崩溃框（图 1 实拍）：`"Aw, Snap! Something went wrong while displaying this webpage."`（“糟糕，显示此网页时出错了。”） / `"To display this web page correctly, please install the root certificate. Click the \"Fix it\" button and follow the further instructions."`（“为正确显示此网页，请安装根证书。点击 ‘Fix it’ 按钮并按照后续说明操作。”）
> * 假 Word / 附件按钮文案：`"How to fix"`（“如何修复”） / `"Solution"`（“解决方案”）
> * 假人机验证复选框与备用按钮：`"Verify You Are Human"` / `"Verify you are human"`（“验证您是真人”） / `"Verify"`（“验证”） / `"Alternate verification"`（“替代验证”）
> * 假苹果 macOS 页面标题（Jamf）：`"Reclaim disk space on your Mac"`（“在您的 Mac 上释放磁盘空间”） / 按钮 `"Execute"`（“执行”）
> * **【原文转述话术（Acronis TRU FileFix Meta 假申诉页）】**：网页恐吓受害者称其 Facebook 账号已被举报，将在 7 天内被停用（并给出具体停用日期），若 180 天内不采取行动将被永久删除；随后宣称 Meta 团队已向其共享一份包含申诉说明或违规详情的 PDF 文件（早期版本要求上传身份证件以防删号）。
> * **【原文转述话术（Sekoia 假 Google Meet 页面）】**：页面弹出警告窗口，虚假提示受害者的麦克风和耳机存在技术故障（`"displaying pop-up windows falsely indicating problems with the microphone and headset"`），下方提供 `"Try Fix"`（“尝试修复”）按钮。

![阶段 1-3 实景（报告原图）：早期 ClearFake/ClickFix 伪造 Google Chrome「Aw, Snap!」崩溃弹窗，诱导点击 Copy 并按指引打开 PowerShell 粘贴执行](../assets/report_screenshots/p4_cf/www-proofpoint-com-8d76d717ce_92d851f5.png)

#### 阶段 2：点击诱饵触发静默剪贴板投毒（或协议拉起 Script Editor）

* **行为序列与强迫交互**：
  1. **网页端 Clipboard API / `execCommand` 静默写入**：受害者点击 `"Verify you are human"`、`"Fix it"`、`"How to fix"`、`"Try Fix"`、`"Alternate verification"` 或 FileFix 页面的文件上传按钮后，主页面或隐藏 iframe（如 `binancepizza[.]info` 的 `field.html` 通过 `runVerification()` 动画后向父窗口发送 `postMessage("trigger")`）立即调用 `navigator.clipboard.writeText(...)` 或旧版 `document.execCommand('copy')`，将混淆后的恶意命令悄悄写入剪贴板。
  2. **注释/变量尾部遮蔽真实指令**：为防止受害者在狭窄的单行输入框（如 `Win + R` 仅显示 `MAX_PATH` 即约 259 字符的有限宽度，或文件资源管理器地址栏）中看到前面的 `powershell`/`mshta`/`curl` 载荷，攻击者在命令末尾用大量空格加 `#` 注释或 PowerShell 尾随变量 `$z=' ...'` 填充伪装标识（例如 FileFix 直接在 `$z` 变量中拼接虚假 PDF 本地路径 `C:\Users\Default\Documents\Meta\Facebook\Shared\Incident_reported.pdf`）。
  3. **macOS Script Editor 绕过机制（2026年4月）**：鉴于 Apple 在 `macOS 26.4` 中新增了对粘贴进 Terminal 命令的预执行安全扫描，Jamf 披露的新变体彻底放弃剪贴板，在用户点击 `"Execute"` 按钮后直接触发 `applescript://` URL Scheme，由浏览器弹出权限确认框请求打开 macOS 系统自带的 **脚本编辑器（Script Editor）** 并预填好恶意脚本。
* **真实诱骗原话 / 界面文案**：

> **【剪贴板末尾用于视觉遮蔽的伪装校验标识（Microsoft / Unit 42 / Acronis）】**
> * `✅ “I am not a robot – reCAPTCHA Verification ID: XXXX”`（“我不是机器人 – reCAPTCHA 验证 ID：XXXX”）
> * `# # I am not a robot: CAPTCHA Verification UID: XXXX\`（“我不是机器人：CAPTCHA 验证 UID：XXXX”）
> * `# “Human, not a robot: CAPTCHA: Verification ID: XXXX”`（“人类，非机器人：CAPTCHA：验证 ID：XXXX”）
> * `✔️ “Cloud identificator:XXXX”` / `"Cloud Identificator: 2031"`（“云端标识符：2031”）
> * PowerShell 内部伪装字符串：`"Microsoft Defender Services Secure Access"`（“Microsoft Defender 服务安全访问”）
> * FileFix 剪贴板尾部虚假路径：`"C:\Users\Default\Documents\Meta\Facebook\Shared\Incident_reported.pdf"`
>
> **【原文转述话术（Jamf macOS `applescript://` 弹窗）】**：浏览器弹出系统对话框，询问用户是否 `"Allow"`（允许）、`"Cancel"`（取消）或 `"Always Allow"`（始终允许）该网页打开 `Script Editor`（在 macOS 26.4 Tahoe 环境下还会进一步提示允许将脚本保存至磁盘后执行）。

#### 阶段 3：跨表面端内强迫交互（`Win+R` / `Win+X` / 文件资源管理器地址栏 / Script Editor）

* **行为序列与强迫交互**：
  1. **经典 ClickFix（`Win + R` 与 `Win + X` / 右键终端）**：页面弹出图文操作卡，指示受害者按下 `Win + R` 调出 Windows“运行”对话框（或右键开始菜单打开 Windows PowerShell / Terminal，亦即 `Win + X` 路径以规避禁用运行框的组策略），按 `Ctrl + V` 粘贴剪贴板内容并按 `Enter` 执行；Sekoia 观测的假 Google Meet 页面同样提示 `"Press the key combination"` 与 `"CTRL+V"`。
  2. **FileFix（HTML 上传框唤醒资源管理器地址栏）**：跳过已被部分安全软件和组策略盯防的 `Win + R` 与终端窗口，利用正常 `<input type="file">` 上传控件弹出系统级“文件资源管理器（File Explorer）”选择窗口；随后弹窗催促受害者按 `Ctrl + L`（或点击顶部地址栏）聚焦路径栏、按 `Ctrl + V` 粘贴“Meta 共享的 PDF 路径”并按 `Enter` 回车——浏览器进程随即直接触发地址栏中隐藏的 PowerShell 命令，同时弹窗谎称找不到文件以拖延或阻塞受害者继续申诉。
  3. **CrashFix（崩溃恐慌迫使立即自救）**：恶意扩展制造浏览器无限循环假死崩溃后，弹出高危样式的 `CrashFix` 警告窗，趁用户急于恢复浏览器标签页与工作状态的心理，引导其执行剪贴板中的 `finger.exe`（伪装重命名为 `ct.exe`）或命令链。
  4. **macOS 双轨（Terminal 密码循环 vs Script Editor 点击运行）**：在 2025 年 Spectrum 假验证页中，macOS 受害者按网页指示打开 Terminal 粘贴运行脚本后，脚本会持续弹窗伪造 `"System Password:"` 诱导输入开机密码（并用 `dscl . -authonly` 校验真伪直到输对为止）；而在 2026 年 Script Editor 变体中，用户只需在浏览器确认打开 Script Editor 并点击运行预填脚本即可。
* **真实诱骗原话 / 界面文案**：

> **【早期 Fake Chrome 窗口分步操作文案（图 1 实拍，Proofpoint）】**
> * `"Copy the code"`（“复制代码”）
> * `"1. Right-click the Start button and run \"Windows PowerShell\" (\"Windows Terminal\")."`（“1. 右键点击开始按钮并运行 ‘Windows PowerShell’（‘Windows 终端’）。”）
> * `"2. Right-click in the console window."`（“2. 在控制台窗口中右键点击。”）
> * `"Wait for the operation to complete and reload the page."`（“等待操作完成并重新加载页面。”）
> * `"Open video instruction"`（“打开视频教程”） / `"Reload page"`（“重新加载页面”） / `"How to fix"`（“如何修复”）
>
> **【FileFix 阻塞反馈弹窗原话（Acronis TRU 披露）】**
> * 命令行执行后伪造的弹窗报错：`"No file is found"`（“未找到文件”） / `"Cannot open file!"`（“无法打开文件！”）
> * 点击网页 Continue 按钮后的催促提示：`"Please complete the steps."`（“请完成上述步骤。”）
>
> **【Sekoia 假 Google Meet 关键词 & macOS 假权限密码框原话】**
> * `"Press the key combination"`（“按下组合键”） / `"CTRL+V"`
> * macOS 终端持续循环逼问密码提示（Microsoft）：`"System Password:"`（“系统密码：”）

#### 阶段 4：LOLBin 内存加载、隐写解包、持久化驻留与多家族窃密收割

* **行为序列与强迫交互**：
  1. **Windows 经典 ClickFix 落地链**：
     * **Lumma Stealer（Unit 42 2025年4月案例）**：`mshta` 跳转仿冒域名 `iplogger[.]co` 下载 Base64 编码的 PowerShell，拉取 Cloudflare R2 上的 `PartyContinued.exe`，释出 CAB 包 `Boat.pst`；经 `extrac32` 解包并用 `copy /b` 拼接碎片伪造为 `Slovenia[.]com`（实为 `AutoIt3.exe`）与 `G`（`.a3x` 载荷），窃取 Chromium 密码等回传 `sumeriavgv[.]digital`。
     * **NetSupport RAT（Unit 42 2025年5月案例）**：`cmd.exe` 下载并解压包含合法 `jp2launcher.exe`（或 `filezilla.exe`）的压缩包至 `%APPDATA%/Local/Temp/`，侧载恶意 `msvcp140.dll`（或 `libsqlite3-0.dll`），随后拉取并异或解密 `data_3.bin`/`data_4.bin` 注入子进程，最终释放 `client32.exe` 至 `C:\ProgramData\SecurityCheck_v1\` 并建立登录计划任务。
     * **Latrodectus（Unit 42 2025年3–4月）**：`curl.exe` 下载 JS 脚本 `la.txt` 并以 `cscript` 运行，调用 `msiexec.exe` 安装远程 MSI 释放恶意 `libcef.dll`/`libecf.dll` 并通过合法程序侧载自身注入 Shellcode。
     * **XWorm HVNC（Proofpoint 2024年10月）**：`mshta` 运行受 ProtWare HTML Guardian 混淆的 HTA 脚本，分两路远程 PowerShell 调用 `RegAsm` 加载 Base64 编码的 XWorm（开启 HVNC 隐藏虚拟桌面完全控屏）及 `SharpHide` 创建的隐藏注册表自启项。
     * **Stealc / Rhadamanthys（Sekoia 假 Google Meet）**：`mshta` 运行 `fix-error` HTA 内的混淆 VBScript，先强杀父进程 `mshta.exe`，再用 `bitsadmin` 下载经 HijackLoader 加壳的 `stealc.exe` 与 `ram.exe`，同时通过 `api.ipify[.]org` 获取公网 IP 并回传 `webapizmland[.]com` 及俄语黑产团伙的 Telegram 统计机器人（`#SNE | GMEET OTSTUK`）。
     * **Lampion 与 OBSCURE#BAT（Microsoft 2025年）**：Lampion 连续写入三层混淆 `.vbs` 并创建隐藏计划任务及开机 `.cmd` 通过 `rundll32.exe` 加载大体积 DLL；OBSCURE#BAT 通过 `files.catbox[.]moe/snenal.bat` 部署开源 `r77` Rootkit 深度隐匿。
  2. **FileFix 隐写链与 StealC 收割（Acronis TRU 2025年9月）**：
     * 文件资源管理器地址栏触发高混淆单行 PowerShell，从 Bitbucket（`bitbucket[.]org/pibejiloiza/...`）下载看似无害的 AI 生成风景图（草地木屋、露珠蜗牛 JPG），从特定字节偏移（如 `1101253`）提取明文二阶段 PowerShell，再以 RC4 解密并 Gzip 解压图像中加密的多个 EXE/DLL 载荷；通过 `conhost.exe` 启动 Go 语言编写的反虚拟机加载器，12 分钟后自删原文件，最终在内存解密执行 `StealC` 窃密器——窃取 Chrome/Firefox/Opera/QQ 浏览器/夸克/UC/搜狗/傲游等浏览器数据、20 余种加密货币钱包、Telegram/Discord/Thunderbird、OpenVPN/ProtonVPN 以及 AWS/Azure 云凭据并回传德国 C2 `77[.]90[.]153[.]225`。
  3. **CrashFix 伪装 `finger.exe` 与 Python RAT（Microsoft 2026年1–2月）**：
     * 崩溃弹窗诱导执行命令，将系统原生 `C:\Windows\System32\finger.exe` 复制到临时目录并重命名为 `ct.exe`，连接 `69[.]67[.]173[.]30` 取回海量字符编码混淆脚本并落地 `script.ps1`；脚本检测 Wireshark/Process Hacker/WinDbg 等分析工具并判断是否加域，仅对加域企业高价值目标从 Dropbox/远程服务器下载便携版 WinPython（`WPy64-31401`），利用 `pythonw.exe` 无窗口后台运行 `modes.py`（即 `ModeloRAT`）向 `http://{C2}:80/beacon/{client_id}` 发送心跳、执行 `nltest`/`whoami`/`net use` 侦察、写入 `HKCU\...\Run` 及名为 `"SoftwareProtection"` 的 5 分钟周期计划任务（运行 `run.exe` + `udp.pyw`）。
  4. **macOS AMOS 窃密链（Microsoft 2025年6月 / Jamf 2026年4月）**：
     * 2025 年版本利用盗取并由 `dscl . -authonly` 验证后的管理员密码，执行 `sudo -S xattr -c` 清除 `/tmp/update` 的隔离属性并运行 `AMOS`；2026 年 Script Editor 版本执行 `tr` 反混淆后的 `curl -kSsfL ... | zsh`，解码 Base64+Gzip（或 `bunzip2`）二阶段脚本下载 Mach-O 二进制至 `/tmp`，剥离扩展属性后执行最新版 `Atomic Stealer`，全面窃取浏览器 Cookie、钥匙串密码与加密钱包资产。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段进一步界面诱骗文案（执行后主要为后台静默窃密、持久化或假报错阻断）。

---

### 真实样本静态逆向与代码对抗特征

* **网页端剪贴板注入与反分析机制**：
  * **双层触发与 API 演进**：早期使用已弃用的 `document.execCommand('copy')`（如 ClearFake 的 `unsecuredCopyToClipboard` 函数，代码中含俄语注释），2025 年起广泛采用 `iframe`（`field.html`）向父页面发送 `postMessage("trigger")` 后调用现代 Clipboard API `navigator.clipboard.writeText(...)`；FileFix 更将约 18,000 行原始 JS 压缩为仅 12 行，并辅以随机字母变量/函数名、死代码混淆与 16 国语言动态本地化。
  * **Sekoia 后端遥测代码（`77.221.157[.]170:3004/server.js`）**：连接 MongoDB 追踪“worker（引流马仔）”归属，并在受害者访问假 Google Meet 与下载载荷时实时向 Telegram Bot（如 `#SNE | GMEET OTSTUK`）推送上线统计与波兰等地理线索。
* **命令层与 LOLBin 对抗手法**：
  * **RunMRU 截断欺骗与注释变体**：利用 Windows `Win + R` 框 `MAX_PATH`（259 字符）可视限制与空格填充，早期在尾部追加 `#` 注释；Acronis TRU 披露的 FileFix 改用结尾赋值变量 `$z=' ...Incident_reported.pdf'` 替代 `#` 号，绕过专门匹配 `#` 的 ClickFix 检出规则。
  * **字符拼接与隐蔽 LOLBin 滥用**：包括 `cmd.exe` 多层嵌套与脱字符（`^`）转义、PowerShell 拆分 `[System.IO.File]` 等 .NET 类名为碎片变量并结合十六进制 XOR 加密 URL（如 FileFix）、媒体扩展名伪装（`.hta.mp4`、`.mp3`、`.ogg`）、以及滥用冷门原生工具 `finger.exe`（重命名为 `ct.exe` 通过 TCP 79 端口取回字符编码载荷）。
* **二阶段 Loader 逆向要点**：
  * **NetSupport `msvcp140.dll` / `libsqlite3-0.dll`（Unit 42）**：由合法 `jp2launcher.exe` / `filezilla.exe` 侧载触发，逐字节在栈上拼装后段代码，调用 `curl.exe` 下载 `data_3.bin`/`data_4.bin` 后以滚动异或密钥 `https://google[.]com/` 内存解密并创建互斥体 `nx0kFgSPY8SDVhOMjmNgW`，两版样本共享同源 MsiShell PDB 调试路径。
  * **Lumma AutoIt 拼接加载器（Unit 42）**：先执行 `tasklist | findstr` 探测 `opssvc`、`wrsa`、`bdservicehost`、`SophosHealth`、`AvastUI`、`AVGUI`、`nsWscSvc`、`ekrn` 等安全软件进程，再用 `set /p ="MZ"` 写入 PE 头并用 `findstr /V "Tr"` 与 `copy /b` 将多个伪装成 `.pst` 的碎片合并为可执行的 AutoIt3 引擎与 `.a3x` 载荷。
  * **Latrodectus 诱饵脚本混淆（Unit 42）**：弃用早年无意义乱码注释，改用看似合法企业软件名称的大型垃圾 JSON 变量（如 `var_Apple_Palantir38`、`func_Slack_encryption84`）干扰静态启发式分析。
  * **FileFix Go 语言沙箱绕过加载器（Acronis TRU）**：全部字符串与 API 名称均加密存储并在运行时解析，唯独解密辅助函数名保留明文（如 `getNtAllocateVirtualMemory`、`getEnumDisplayDevicesA`）；调用 `EnumDisplayDevicesA` 对比解密后的虚拟机显卡黑名单，通过后在内存释放 Shellcode 解包 StealC。
  * **CrashFix 便携式 Python RAT 架构（Microsoft）**：自带完整 `WPy64-31401` 环境摆脱受害主机依赖，通过 `pythonw.exe` 无黑框执行 `modes.py`（`ModeloRAT`），对内网加域主机差异化下发扩展侦察脚本。
  * **终端取证关键痕迹**：Windows 端 `Win + R` 路径会在 `HKCU\Software\Microsoft\Windows\CurrentVersion\Explorer\RunMRU` 留下完整执行记录（失败则不写入）并在 `explorer.exe` 加载 `tiptsf.dll`；`Win + X` 路径则伴随 `explorer.exe` 拉起 `powershell.exe` 及 `%LocalAppData%\Microsoft\Windows\WinX\` 目录对象访问日志；FileFix 路径中 `powershell.exe` 的父进程直接为浏览器进程，具备极强异常进程树特征。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Proofpoint: ClickFix Social Engineering Technique Floods Threat Landscape (2024-11-18)](https://www.proofpoint.com/us/blog/threat-insight/security-brief-clickfix-social-engineering-technique-floods-threat-landscape)
  * [Sekoia: ClickFix Tactic — The Phantom Meet (2024-10-17)](https://blog.sekoia.io/clickfix-tactic-the-phantom-meet)
  * [SentinelOne: How ClickFix Is Weaponizing Verification Fatigue (2025-05-22)](https://www.sentinelone.com/blog/how-clickfix-is-weaponizing-verification-fatigue-to-deliver-rats-infostealers)
  * [Unit 42: Preventing ClickFix Attack Vector (2025-07-10)](https://unit42.paloaltonetworks.com/preventing-clickfix-attack-vector)
  * [Microsoft: Think Before You ClickFix (2025-08-21)](https://www.microsoft.com/en-us/security/blog/2025/08/21/think-before-you-clickfix-analyzing-the-clickfix-social-engineering-technique)
  * [Acronis TRU: FileFix in the Wild (2025-09-16)](https://www.acronis.com/en/tru/posts/filefix-in-the-wild-new-filefix-campaign-goes-beyond-poc-and-leverages-steganography)
  * [Microsoft: ClickFix Variant CrashFix Deploying Python RAT Trojan (2026-02-05)](https://www.microsoft.com/en-us/security/blog/2026/02/05/clickfix-variant-crashfix-deploying-python-rat-trojan)
  * [Jamf: ClickFix macOS Script Editor Atomic Stealer (2026-04-08)](https://www.jamf.com/blog/clickfix-macos-script-editor-atomic-stealer)
