# [事件] 假MS Word与Chrome编码错误弹窗How to fix诱粘贴命令加载DarkGate

* **攻击类型**：ClickFix 命令诱导（伪造浏览器/办公软件编码与根证书报错弹窗、HTML/SVG 邮件附件与剪贴板执行诱骗）
* **活跃时间与地区**：2024-03 至 2024-11（Proofpoint 重点追踪期，关联 2025-11-13 本地 SVG 实样捕获）· 全球欧美、瑞士与乌克兰等企业及政府机构（含运输、物流、财务与法务行业）· 2024-03 至 2024-10 月度活跃行动数自 `2` 起飙升至 9 月峰值 `15` 起、10 月 `11` 起（8 个月累计观测 `54` 起）；其中 2024-09-18 GitHub 漏洞通知波次至少波及全球 `300` 家机构
* **涉事软件与样本**：
  * **仿冒软件与诱饵载体**：`Microsoft Word`、`Google Chrome`（经典 `"Aw, Snap!"` 报错与根证书/显卡驱动缺失弹窗）、运输物流专用软件、HTML 附件（`Report_<随机数字>.html`、`scan_doc_<随机数字>.html`）、GitHub 安全漏洞通知与 `reCAPTCHA Phish` 工具包、瑞士电商 `Ricardo`、纯文本假软件更新邮件（发件人 `Security Agent <resizenreyl6@web[.]de>`）、`ChatGPT` 恶意广告（`PromtCraft`）、乌克兰语涉密文档压缩 HTML（疑似 `UAC-0050`）及本地司法传票 SVG 附件 `Court-Order.svg`（`ClickFix-SVGAwSnap`）
  * **投递恶意家族**：`DarkGate`、`AsyncRAT`、`DanaBot`、`Lumma Stealer`、`NetSupport RAT`、`Brute Ratel C4`、`Latrodectus`、`XWorm`（含 HVNC 插件与 `SharpHide` 持久化）、疑似 `PureLog Stealer` 与 `Lucky Volunteer`
  * **关联聚类与基础设施（已去活）**：早期活动关联 `TA571`、`ClearFake`、`TA578` 及 `UAC-0050`；典型载荷与 C2 端点包括 `github-scanner[.]com/l6E.exe`、`ricardo[.]aljiri[.]es/ricardo/captchaV4DE/`、`dropbox[.]com/.../Captcha_V4ID882994ft[.]zip`、`188[.]119[.]113[.]152/x64_stealth[.]dll`、`Greshunka[.]com`、`Tiguanin[.]com`、`Bazarunet[.]com`（Brute Ratel C2）、`rilomenifis[.]com`、`isomicrotich[.]com`（Latrodectus C2）、`promtcraft[.]online` / `promptcraft[.]online`、`185[.]147[.]124[.]40:4404`（XWorm C2）、`31[.]214[.]157[.]49` / `178[.]215[.]224[.]252`（Lucky Volunteer），以及本地 SVG 实样载荷点 `hxxp://31[.]57[.]147[.]77:6464/gethta`
  * **代表性 SHA-256 哈希**：
    * Proofpoint 披露载荷：`Lumma Stealer` `d9ab6cfa60cc75785e31ca9b5a31dae1c33022bdb90cb382ef3ca823c627590d`、`d737637ee5f121d11a6f3295bf0d51b06218812b5ec04fe9ea484921e905a207`；疑似 `AsyncRAT` `5d5b4f259ef3b3d20f6ef1a63def6dee9326efe2b7b7b7e474008aa978f1f19b`、`e726d3324ca8b9a8da4d317c5d749dd0ad58fd447a2eb5eee75ef14824339cd5`
    * 本地实样 `ClickFix-SVGAwSnap`：`2775c1d2171875e487766b9da1816c5920049eee782d232b3ee2494c17b56089`（本地归档：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/ClickFix-SVGAwSnap_2775c1d21718_2775c1d2171875e487766b9da1816c5920049eee782d232b3ee2494c17b56089.zip`、`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/payloads/ClickFix-SVGAwSnap_2775c1d2171875e4.svg`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借受损网站、HTML/SVG 附件、恶意广告与通知邮件切入用户工作流

* **行为序列与强迫交互**：
  1. **受损网页与早期 Word/Chrome 模板（2024-03 起）**：`TA571` 与 `ClearFake` 等团伙劫持网站或投递商务主题邮件（预算、财务、发票、物流），诱使受害者打开网页或以 `Report_`、`scan_doc_` 开头的 HTML 附件。
  2. **多主题变体扩散（2024-09 至 2024-10）**：9 月起衍生出伪造 GitHub 漏洞通知（`300+` 机构受波及）、德语 `Ricardo` 仿冒页、不含任何链接/附件仅附带指令的纯文本假系统更新邮件（`Security Agent`）、经 Outbrain 信息流投放的 `ChatGPT` 恶意广告（`promtcraft[.]online`），以及乌克兰语压缩 HTML 附件波次。
  3. **SVG 传票演进实样（2025-11-13）**：本地实样 `Court-Order.svg` 以仅 `2,153` 字节的非可执行矢量图附件绕过邮件网关，双击后在浏览器渲染成高仿故障界面。
* **真实诱骗原话 / 界面文案**：

> **【纯文本更新邮件与 ChatGPT 恶意广告诱饵文案】**
> * `"Important Software Update: Action Required."`（英语：2024-09-05 假安全更新邮件主题，宣称存在未点名的不安全软件需立即手动执行脚本更新）
> * `"Unlock the Power of ChatGPT"`（英语：2024-10 Outbrain 恶意广告引流文案）

![阶段 1 实景（报告原图）：Proofpoint 统计的 2024 年 3–10 月 ClickFix 活跃行动数量月度变化趋势图](../assets/report_screenshots/p4_cf/www-proofpoint-com-8d76d717ce_4d0e95f1.png)

#### 阶段 2：渲染高仿 Word/Chrome 错误弹窗或 `Aw, Snap!` 崩溃页制造“自助修复”压力

* **行为序列与强迫交互**：
  1. 网页或 HTML/SVG 附件渲染出高度逼真的软件异常对话框：早期 `ClearFake` 仿冒 `Google Chrome` 经典 `"Aw, Snap!"` 页面谎称需安装根证书以正常浏览；`MS Word` 与 `Report_`/`scan_doc_` 模板则弹出编码/显示错误，并在右下角突出显示 `"How to fix"`、`"Solution"` 或 `"Copy"` 按钮。
  2. 在 `Court-Order.svg` 实样中，SVG 顶部使用 Chrome `#4285f4` 蓝条与 `"Aw, Snap!"` 标识，主体谎称网页使用了高级图形功能且当前缺少图形驱动导致崩溃，以此向收件人施加即时修复压力。
* **真实诱骗原话 / 界面文案**：

> **【ClearFake 仿 Chrome "Aw, Snap!" 根证书报错弹窗原话（Figure 1 实景）】**
> * `"Aw, Snap! Something went wrong while displaying this webpage."`（英语：“哦豁，崩溃了！显示此网页时出现错误。”）
> * `"To display this web page correctly, please install the root certificate. Click the \"Fix it\" button and follow the further instructions."`（英语：“要正确显示此网页，请安装根证书。点击‘Fix it’按钮并按后续指引操作。”）
> * `"Copy"` / `"How to fix"` / `"Solution"`（英语：诱导复制脚本的核心交互按钮文案）
>
> **【本地 SVG 实样假 Chrome 崩溃页文案（2775c1d2）】**
> * `"Google Chrome"` / `"Aw, Snap!"`（英语：“Google Chrome” / “哦豁，崩溃了！”）
> * `"This webpage uses advanced graphics."` / `"To view this content, install the missing graphics driver."`（英语：“此网页使用了高级图形功能。” / “要查看此内容，请安装缺失的图形驱动程序。”）
> * `"Something went wrong"` / `"Your browser crashed due to missing graphics driver."`（英语：“出了点问题” / “由于缺少图形驱动程序，您的浏览器已崩溃。”）

![阶段 2 实景（报告原图）：ClearFake 早期仿冒 Google Chrome "Aw, Snap!" 根证书报错与 "How to fix" 诱导弹窗实景](../assets/report_screenshots/p4_cf/www-proofpoint-com-8d76d717ce_92d851f5.png)

#### 阶段 3：诱导点击复制或手工粘贴命令至系统终端 / 运行框执行

* **行为序列与强迫交互**：
  1. **自动写入剪贴板分支**：受害者点击 `"How to fix"`、`"Solution"` 或 `"Copy"` 后，脚本静默将 Base64 编码的 PowerShell 命令写入剪贴板，随即弹出第二步操作框引导开启 `Windows PowerShell`、`Windows Terminal` 或 `Win+R` 运行框粘贴执行（`reCAPTCHA Phish` 变体还会在命令行末尾追加假验证消息以遮蔽前段恶意文本）。
  2. **手工复制分支（含 SVG `<foreignObject>` 实样）**：纯文本假更新邮件与 `Court-Order.svg` 均不依赖自动剪贴板 API，而是要求用户打开终端或输入 `cmd` 后手动复制并粘贴框内呈现的编码指令。
* **真实诱骗原话 / 界面文案**：

> **【ClearFake 假 Chrome 控制台执行指引（Figure 1 实景）】**
> * `"1. Right-click the Start button and run \"Windows PowerShell\" (\"Windows Terminal\")."`（英语：“1. 右键单击开始按钮并运行‘Windows PowerShell’（‘Windows Terminal’）。”）
> * `"2. Right-click in the console window. Wait for the operation to complete and reload the page."`（英语：“2. 在控制台窗口中右键单击。等待操作完成并重新加载页面。”）
>
> **【本地 SVG 实样三步修复指引（2775c1d2）】**
> * `"To fix this issue:"` / `"1. Press Windows key + R"` / `"2. Type 'cmd' and press Enter"` / `"3. Copy and paste the following command:"`（英语：“要解决此问题：” / “1. 按 Windows 键 + R” / “2. 输入 ‘cmd’ 并按 Enter” / “3. 复制并粘贴以下命令：”）
> * `"This will update your browser and fix the crash."`（英语：“这将更新您的浏览器并修复崩溃。”）

#### 阶段 4：拉取加密 HTA / DLL / 压缩包并在内存激活多家族末端木马

* **行为序列与强迫交互**：
  1. 受害者执行剪贴板或手动粘贴的命令后，系统外壳分别拉起多阶段载荷链：在早中期报错波次中直接投递 `DarkGate`、`AsyncRAT`、`DanaBot`、`Lumma Stealer` 或 `NetSupport RAT`（如 `7zip` 解压带密码 `7z` 归档）；在 9 月 HTML 附件波次中拉取远端 DLL 启动 `Brute Ratel C4` 并下发 `Latrodectus`。
  2. 在 `ChatGPT` 恶意广告波次中，`mshta` 执行经 `ProtWare HTML Guardian` 混淆的 HTA 脚本并调用两段远程 PowerShell，借 `RegAsm` 内存拉起 `XWorm`（含 HVNC）及 `SharpHide` 注册表隐藏自启项；在 `Court-Order.svg` 实样中，编码指令解码后从裸 IP 下载内容至 `%TEMP%\update.hta` 并交由 `mshta.exe` 启动。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **纯矢量无脚本 `<foreignObject>` 规避（本地实样 `2775c1d2`）**：
  * 该 `2,153` 字节单行 `Court-Order.svg` 完全不含 `<script>` 标签，也不调用浏览器剪贴板写入接口，仅利用 `<foreignObject>` 嵌套亮黄色横向滚动 XHTML 文本容器展示 UTF-16LE Base64 封装的 `-EncodedCommand` 参数，在有效绕过前端 JS 剪贴板监控的同时将远端裸 IP 下载端点与 `mshta` 启动链隐匿于编码串内。
* **前端文本反转、套件定制与 LLM 辅助生成迹象**：
  * Proofpoint 观测到 `Report_`/`scan_doc_` HTML 附件采用字符串整体反转混淆网页正文以逃避静态扫描；`ChatGPT` 伪装站则叠加 `ProtWare HTML Guardian` 加密与带俄语解释性注释的定制脚本，呈高度疑似由 LLM 辅助生成的特征。
  * 在心理机制层面，攻击者精准利用终端用户“独立排查故障”的直觉，将“制造故障界面”与“提供一键修复方案”合二为一，从而绕过传统邮件附件与宏观策略防线。
* **防御缓解要点**：围绕初始访问、用户执行与防御规避三大战术环节，重点拦截含 `<foreignObject>` 且出现报错修复/`Win+R`/编码命令行语义的 SVG 与混淆 HTML 附件，并对“伪造应用崩溃/证书报错页引导打开终端或 `cmd` 拉起编码 PowerShell、BITS 传输、`RegAsm` 或 `mshta` 加载临时 HTA”的执行链实施强阻断与安全意识演练。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Proofpoint: ClickFix Social Engineering Technique Floods Landscape](https://www.proofpoint.com/us/blog/threat-insight/security-brief-clickfix-social-engineering-technique-floods-threat-landscape)
* **真实下载样本**：
  * MalwareBazaar 在野样本 `ClickFix-SVGAwSnap`（SHA-256：`2775c1d2171875e487766b9da1816c5920049eee782d232b3ee2494c17b56089`）：[bazaar.abuse.ch/sample/2775c1d2171875e487766b9da1816c5920049eee782d232b3ee2494c17b56089/](https://bazaar.abuse.ch/sample/2775c1d2171875e487766b9da1816c5920049eee782d232b3ee2494c17b56089/)
  * 本地样本总库路径（原始归档）：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/ClickFix-SVGAwSnap_2775c1d21718_2775c1d2171875e487766b9da1816c5920049eee782d232b3ee2494c17b56089.zip`
  * 本地样本总库路径（解包载荷）：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/payloads/ClickFix-SVGAwSnap_2775c1d2171875e4.svg`
  * 关联本地样本剖析档案：`[sample] ClickFix_SVG_ChromeAwSnap_2775c1d2.md`
