# [事件] NetSupport RAT 借 ClickFix 假 Cloudflare Turnstile 验证大规模投递事件

* **攻击类型**：ClickFix 剪贴板劫持（Pastejacking）与人工验证界面仿冒 / 合法二进制 DLL 侧加载（`jp2launcher.exe`、`filezilla.exe`）投递远控木马
* **活跃时间与地区**：2024 年初起 ClickFix 手法持续蔓延，2025 年 5 月本次 NetSupport RAT 专项活动集中活跃，Unit 42 于 2025 年 7 月 10 日披露、微软于 2025 年 8 月 21 日发布深度分析 · 波及全球医疗、法律服务、电信、零售及矿业等行业（Unit 42 统计 ClickFix 受影响行业前三位为高科技、金融服务与制造业；微软观测到 ClickFix 每日波及全球数千台企业及个人终端，2025 年初每月有数千台终端在已启用 EDR 的情况下仍执行了 ClickFix 命令）
* **涉事软件与样本**：
  * **最终载荷**：`NetSupport RAT`（滥用合法远程管理工具 `client32.exe`，落盘路径 `C:\ProgramData\SecurityCheck_v1\client32.exe`，SHA-256：`3ACC40334EF86FD0422FB386CA4FB8836C4FA0E722A5FCFA0086B9182127C1D7`）
  * **仿冒与投放域名 / IP**：`docusign.sa[.]com`、`doccsign.it[.]com`、`dosign.it[.]com`（仿冒 DocuSign）、`oktacheck.it[.]com`（仿冒 Okta）、`binancepizza[.]info`（微软披露的 Cloudflare Turnstile 仿冒页）、`loyalcompany[.]net`、`leocompany[.]org`、`mhousecreative[.]com`、`80.77.23[.]48`
  * **C2 域名**：`mh-sns[.]com`、`lasix20[.]com`
  * **侧加载宿主与恶意 DLL / 加密载荷**：
    * 合法 JRE 组件 `jp2launcher.exe` 侧加载恶意 `msvcp140.dll`（SHA-256：`CBAF513E7FD4322B14ADCC34B34D793D79076AD310925981548E8D3CFF886527`，互斥体：`nx0kFgSPY8SDVhOMjmNgW`）
    * 加密阶段载荷 `data_3.bin`（XOR 加密暂存器，SHA-256：`5C762FF1F604E92ECD9FD1DC5D1CB24B3AF4B4E0D25DE462C78F7AC0F897FC2D`）与 `data_4.bin`（XOR 加密 Shellcode，SHA-256：`9DCA5241822A0E954484D6C303475F94978B6EF0A016CBAE1FBA29D0AED86288`）
    * 同源变体：合法 `filezilla.exe` 侧加载恶意 `libsqlite3-0.dll`（SHA-256：`506ab08d0a71610793ae2a5c4c26b1eb35fd9e3c8749cd63877b03c205feb48a`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒企业服务页面与被黑站点引流

* **行为序列与强迫交互**：
  1. 攻击者搭建高度仿冒热门企业服务的着陆页（如伪装电子签名平台 DocuSign 的 `docusign.sa[.]com`、伪装身份认证平台 Okta 的 `oktacheck.it[.]com`），或利用被入侵的合法站点部署基于 `ClearFake` 基础设施的恶意脚本重定向访客。
  2. 目标用户（涵盖医疗、法律、电信、零售、矿业等机构人员）访问页面后，页面展示与合法服务极为相似的背景及安全验证提示框，诱导用户认为必须先完成人机校验才能继续访问文档或系统。
* **真实诱骗原话 / 界面文案**：原文未披露 DocuSign / Okta 仿冒页正文的完整段落文字，界面主要呈现仿冒品牌页面及安全验证提示框（如 `"Verify you are human"`）。

![阶段 1 实景（报告原图）：Unit 42 统计的 ClickFix 诱骗受影响行业分布（高科技、金融、制造、零售、政府、法律与医疗等）](../assets/report_screenshots/p4_cf/unit42-paloaltonetworks--a358213d28_aee23843.png)

#### 阶段 2：假 Cloudflare Turnstile 勾选触发隐藏 iframe 静默写入剪贴板

* **行为序列与强迫交互**：
  1. 着陆页克隆 Cloudflare Turnstile 验证样式（部分页面通过 `href` 引用 Font Awesome CSS 样式并内嵌隐藏 iframe `field.html`），在页面中显示 `"Verify you are human"` 复选框。
  2. 当用户点击勾选 `"Verify you are human"` 复选框时，脚本通过 `runVerification()` 播放假冒加载转圈动画，并从隐藏 iframe 向父窗口发送 `postMessage("trigger")`。
  3. 父窗口收到 `"trigger"` 消息后，调用浏览器剪贴板接口 `navigator.clipboard.writeText(codeToCopy)`（ClearFake 框架变体中使用 `unsecuredCopyToClipboard` 函数，且源码中留有俄语注释），将经过编码混淆的恶意命令行静默写入用户系统剪贴板。
* **真实诱骗原话 / 界面文案**：

> **【假 Cloudflare Turnstile 人机验证控件文案】**
> * `"Verify you are human"`（验证您是人类）

#### 阶段 3：诱导打开 `Win+R` 运行框并利用伪装注释掩护执行

* **行为序列与强迫交互**：
  1. 剪贴板写入完成后，页面弹出验证指引弹窗，将其包装为“证明您是人类”的必要验证步骤，引导用户按下 `Win + R` 打开 Windows「运行」对话框，随后按 `Ctrl + V` 粘贴剪贴板内容并回车执行。
  2. 由于 Windows「运行」对话框为单行输入框（受 `MAX_PATH` 限制实际最大约 259 字符），攻击者在剪贴板命令末尾追加带有对勾符号和验证编号的伪装注释，使用户在粘贴后仅看到末尾貌似正常校验码的文字，从而忽视前端隐藏的恶意命令。
* **真实诱骗原话 / 界面文案**：

> **【剪贴板命令末尾附带的假人机验证注释原文（微软披露通用变体）】**
> * `✅ “I am not a robot – reCAPTCHA Verification ID: XXXX”`（✅ “我不是机器人 – reCAPTCHA 验证 ID：XXXX”）
> * `# # I am not a robot: CAPTCHA Verification UID: XXXX\`（# # 我不是机器人：CAPTCHA 验证 UID：XXXX）
> * `# “Human, not a robot: CAPTCHA: Verification ID: XXXX”`（# “人类，非机器人：CAPTCHA：验证 ID：XXXX”）
> * `✔️ “Cloud identificator:XXXX”`（✔️ “云端标识符：XXXX”）

#### 阶段 4：DLL 侧加载、内存解密与 NetSupport RAT 持久化驻留

* **行为序列与强迫交互**：
  1. 用户执行粘贴命令后，通过 `cmd.exe` 下载包含合法 Java 运行时组件 `jp2launcher.exe` 及全套依赖的 ZIP 压缩包并解压至 `%APPDATA%/Local/Temp/` 目录（同系列变体亦利用 `filezilla.exe` 作为合法宿主）。
  2. `cmd.exe` 启动合法的 `jp2launcher.exe`，借搜索顺序侧加载同目录下的恶意 `msvcp140.dll`（变体中为 `libsqlite3-0.dll`）。
  3. 恶意 DLL 在栈上逐字节还原下一阶段逻辑并调用 `curl.exe` 从 C2 下载加密载荷 `data_3.bin` 与 `data_4.bin`，随后在内存中使用滚动 XOR 密钥（`https://google[.]com/`）解密并注入 `jp2launcher.exe` 子进程。
  4. `data_4.bin` 中的 Shellcode 加载 `data_3.bin` PE 载荷，后者携带特定 User-Agent 向 `http[:]//80.77.23[.]48/service/settings/5702b2a25802ff1b520c0d1e388026f8074e836d4e69c10f9481283f886fd9f4` 请求最终的 NetSupport RAT 压缩包并在内存中解压。
  5. 载荷将 `client32.exe` 及其依赖写入 `C:\ProgramData\SecurityCheck_v1\` 并启动执行，同时创建在用户登录时自动运行 `client32.exe` 的计划任务实现持久化，连接 `mh-sns[.]com`、`lasix20[.]com` 等 C2 服务器实施远程控制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **网页端剪贴板劫持逻辑**：Microsoft 分析的 Cloudflare Turnstile 仿冒页由主着陆页与隐藏 iframe `field.html` 协同构成：`contentEl` 对应 `"Verify you are human"` 复选框，点击后执行 `runVerification()` 动画并向父窗口发送 `postMessage("trigger")`，父窗口触发 `navigator.clipboard.writeText(codeToCopy)`；Unit 42 追踪的 ClearFake 关联样本则通过 `unsecuredCopyToClipboard` 注入编码后的 PowerShell 命令，并包含俄语开发注释。
* **DLL 侧加载与多阶段内存解密**：Unit 42 对 `msvcp140.dll`（互斥体 `nx0kFgSPY8SDVhOMjmNgW`）的逆向显示，该加载器隶属 MsiShell 工具链，结合了动态 API 解析、栈上逐字节构造后续代码、数据加密及混淆技术；其 PDB 路径特征与另一宗滥用 `filezilla.exe` 侧加载 `libsqlite3-0.dll` 的样本高度一致。
* **防御与溯源特征**：命令经 `Win+R` 执行后会记录于 `HKEY_CURRENT_USER\Software\Microsoft\Windows\CurrentVersion\Explorer\RunMRU` 注册表项中；加载器以合法系统/开源二进制（`jp2launcher.exe`、`filezilla.exe`、`curl.exe`）完成无明显落地主程序的多层解密注入。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Fix the Click: Preventing the ClickFix Attack Vector - Unit 42](https://unit42.paloaltonetworks.com/preventing-clickfix-attack-vector)
  * [Think before you Click(Fix) - Microsoft](https://www.microsoft.com/en-us/security/blog/2025/08/21/think-before-you-clickfix-analyzing-the-clickfix-social-engineering-technique)
