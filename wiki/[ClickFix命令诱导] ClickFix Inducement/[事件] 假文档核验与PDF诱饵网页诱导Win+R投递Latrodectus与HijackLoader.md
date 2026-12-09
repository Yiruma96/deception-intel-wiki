# [事件] 假文档核验与PDF诱饵网页诱导Win+R投递Latrodectus与HijackLoader

* **攻击类型**：ClickFix 命令诱导 · 假冒文档签名/身份验证与 PDF 诱饵页（Pastejacking 剪贴板劫持）诱导 `Win + R` / `Win + X` 执行载荷
* **活跃时间与地区**：2024 年底 – 2026 年 6 月（Unit 42 重点观测窗口为 2024 年 12 月 30 日 – 2025 年 5 月中旬，Zscaler 遥测延续至 2026 年 5–6 月）；波及北美、欧洲及全球多行业企业，Unit 42 协助处置近 12 起以此为初始入口的应急响应事件；高发受影响行业依次为高科技、金融服务、制造业、批发零售、州与地方政府、专业及法律服务、公用事业与能源等，其中 NetSupport RAT 分支亦重点波及医疗、法律、电信、零售与采矿业，Lumma Stealer 分支波及汽车、能源、IT 与软件业
* **涉事软件与样本**：仿冒 DocuSign（`docusign.sa[.]com`、`doccsign.it[.]com`、`dosign.it[.]com`）、Okta（`oktacheck.it[.]com`）、Cloudflare、IP Logger（仿冒 `iplogger[.]org`/`iplogger[.]com` 的 `iplogger[.]co`）及 PDF 文件诱饵（`%LocalAppData%\Voter.pdf`）；利用 ClearFake 恶意 JS 基础设施与合法程序侧载（`jp2launcher.exe`、`filezilla.exe`、`AutoIt3.exe`）；投递载荷包括 **Latrodectus**（`libcef.dll` / `libecf.dll`，SHA-256：`5809c889e7507d357e64ea15c7d7b22005dbf246aefdd3329d4a5c58d482e7e1`）、**HijackLoader**、**NetSupport RAT**（`client32.exe`：`3ACC40334EF86FD0422FB386CA4FB8836C4FA0E722A5FCFA0086B9182127C1D7`；`msvcp140.dll`：`CBAF513E7FD4322B14ADCC34B34D793D79076AD310925981548E8D3CFF886527`；`libsqlite3-0.dll`：`506ab08d0a71610793ae2a5c4c26b1eb35fd9e3c8749cd63877b03c205feb48a`；`data_3.bin`：`5C762FF1F604E92ECD9FD1DC5D1CB24B3AF4B4E0D25DE462C78F7AC0F897FC2D`；`data_4.bin`：`9DCA5241822A0E954484D6C303475F94978B6EF0A016CBAE1FBA29D0AED86288`）、**Lumma Stealer**（`PartyContinued.exe`：`2bc23b53bb76e59d84b0175e8cba68695a21ed74be9327f0b6ba37edc2daaeef`；`Boat.pst`：`06efe89da25a627493ef383f1be58c95c3c89a20ebb4af4696d82e729c75d1a7`）、**Scarlet Goldfinch**、**Atomic Stealer** 与 **Havoc**；相关 C2 与分发域包括 `webbs[.]live`、`diab[.]live`、`mhbr[.]live`、`decr[.]live`、`lexip[.]live`、`rimz[.]live`、`byjs[.]live`、`btco[.]live`、`izan[.]live`、`k.veuwb[.]live`、`r.netluc[.]live`、`heyues[.]live`、`k.mailam[.]live`、`sumeriavgv[.]digital`、`stuffgull[.]top`、`agroeconb[.]live`、`animatcxju[.]live`、`pub-*.r2[.]dev`、`loyalcompany[.]net`、`leocompany[.]org`、`mhousecreative[.]com`、`80.77.23[.]48`、`mh-sns[.]com`、`lasix20[.]com`、`ccudmcx[.]xyz`、`195[.]10[.]205[.]212`、`35613analytics[.]com`、`amber-22[.]com`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流

* **行为序列与强迫交互**：
  1. 攻击者通过被攻陷的合法网站（挂马）、恶意广告、仿冒技术支持论坛、YouTube 教程或仿冒商业品牌域名（如伪造电子签名平台 DocuSign 的 `docusign.sa[.]com`、伪造身份认证平台 Okta 的 `oktacheck.it[.]com` 及仿冒 IP Logger 的 `iplogger[.]co`）拦截受害者流量。
  2. 在 Latrodectus 分支（2025 年 3–4 月）与 NetSupport RAT 分支（2025 年 5 月）中，ClearFake 恶意 JavaScript 框架在被入侵站点上接管页面渲染，将访问者重定向至伪装的文档查阅或安全验证落地页。
  3. 2026 年 5 月 Zscaler 监测到该手法持续演进：ClearFake 仍位居月度威胁榜首，同时 Scarlet Goldfinch 等活动簇利用被入侵站点配合 PDF 路径诱饵（将远程载荷落盘命名为 `Voter.pdf`）继续通过浏览器粘贴执行链诱导企业终端失陷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段邮件正文话术，落地页主要伪装为 `"DocuSign"` 文档签署核验或 `"Okta"` 安全检查入口。

![阶段 1 实景（报告原图）：Unit 42 统计的 ClickFix 攻击波及行业分布柱状图](../assets/report_screenshots/p4_cf/unit42-paloaltonetworks--a358213d28_aee23843.png)

#### 阶段 2：端内人机验证伪装与剪贴板静默注入

* **行为序列与强迫交互**：
  1. 仿冒 DocuSign、Okta 或通用文档核验的落地页向用户弹出“需要完成人机验证才能继续访问或签署文档”的提示框，界面中布置 `"Verify you are human"` 复选框。
  2. 当用户点击验证交互元素时，基于 ClearFake 基础设施的 JavaScript 函数 `unsecuredCopyToClipboard`（代码内部保留俄语注释）静默将一段经过编码或混淆的系统命令写入终端剪贴板。
  3. 在 Lumma Stealer 分支中，系统会为每名受害者生成带唯一一次性标识字符串的 `mshta` 命令，用于防分析溯源与按次投递。
* **真实诱骗原话 / 界面文案**：

> **【假冒安全验证页复选框文案】**
> * `"Verify you are human"`（验证您是人类）

#### 阶段 3：Win+R / Win+X 强迫交互与伪造身份码遮蔽

* **行为序列与强迫交互**：
  1. 诱骗界面向目标用户展示“快速修复/验证”步骤：要求按下 `Win + R` 打开 Windows 运行框（或针对熟悉终端的用户改用 `Win + X` 快捷键打开快速访问菜单中的 PowerShell/命令提示符，以避开 `RunMRU` 注册表留痕），随后执行 `Ctrl + V` 粘贴并按回车。
  2. 受害者在窄小的运行框中无法看到完整命令行前缀，仅能看到命令末尾附带的伪造认证注释，误以为其属于正常的云端身份核验流程。
  3. 2026 年 5 月监测到的 HijackLoader 与 NetSupport Manager 变体沿用了相同交互模式，分别在命令行尾部附加带勾号图标的虚假安全检查标识或利用 Unicode 混淆参数调用 `msiexec` 拉取远端安装包。
* **真实诱骗原话 / 界面文案**：

> **【粘贴命令末尾伪装注释文案】**
> * `"Cloud Identificator: 2031"`（云端标识符：2031——Latrodectus 变体在运行框末尾展示的伪装文本）
> * `"# Security check ✔️ I'm not a robot Verification ID: 138105"`（# 安全检查 ✔️ 我不是机器人 验证 ID：138105——HijackLoader 2026 年 5 月变体尾部注释）

#### 阶段 4：多级下载、合法进程侧载与木马部署

* **行为序列与强迫交互**：
  1. **Latrodectus 攻击链**：命令利用 `curl.exe` 从 C2 下载混淆 JavaScript 文件（如 `la.txt`）并交由 `cscript` 执行；脚本随后拉取远程 MSI 安装包并通过 `msiexec.exe` 静默运行，释放恶意 DLL（`libcef.dll` / `libecf.dll`）与一个用于侧载该 DLL 的合法可执行文件，加载后向自身注入 Shellcode 驻留并窃密（部分 2025 年 5 月变体进一步投递 Lumma Stealer）。
  2. **NetSupport RAT 攻击链**：`cmd.exe` 下载并解压 ZIP 压缩包至 `%APPDATA%/Local/Temp/`，启动合法 Java 组件 `jp2launcher.exe`（另一关联变体使用 `filezilla.exe`）侧载恶意加载器 `msvcp140.dll`（或 `libsqlite3-0.dll`）；加载器下载加密文件 `data_3.bin` 与 `data_4.bin` 并在内存解密注入子进程，最终从 `80.77.23[.]48` 拉取 NetSupport RAT 压缩包释放至 `C:\ProgramData\SecurityCheck_v1\client32.exe` 并建立登录自启计划任务。
  3. **Lumma Stealer（AutoIt 加载器）攻击链**：通过 `iplogger[.]co` 重定向下载 Base64 编码的 PowerShell，释放 `PartyContinued.exe`，检查终端安全软件进程后利用 `extrac32` 解出 CAB 档案 `Boat.pst`，通过二进制拼接重造 AutoIt3 引擎（`Slovenia[.]com`）与编译脚本 `G` 并静默启动，收割基于 Chromium 的浏览器密码等敏感凭据并外传至 `sumeriavgv[.]digital`。
  4. **HijackLoader / Scarlet Goldfinch（2026 年 5 月）**：HijackLoader 通过短域拼接 PowerShell 下载器以 DLL 侧载方式内存注入后续载荷；Scarlet Goldfinch 则通过脱字符混淆的 `cmd.exe` 将远端载荷落地为 `%LOCALAPPDATA%\Voter.pdf` 并调用 `mshta` 触发执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Latrodectus 混淆演进**：早期版本的 JS 下载器依赖大量无意义注释进行膨胀混淆；本案披露的 2025 年变体改用大体积垃圾 JSON 变量并赋予看似合法的商业化标识符（如 `var_Apple_Palantir38`、`func_Slack_encryption84`）以逃避静态启发式检测。
* **NetSupport 新型 DLL 侧载加载器（MsiShell 系列）**：Unit 42 在 `msvcp140.dll` 与 `libsqlite3-0.dll` 中提取到一致的 MsiShell 特征 PDB 调试路径；加载器在栈上逐字节还原下一阶段代码、采用动态 API 解析，并以固定字符串 `https://google[.]com/` 作为滚动 XOR 密钥在内存中解密 `data_3.bin` 与 `data_4.bin`，同时注册互斥体 `nx0kFgSPY8SDVhOMjmNgW` 防止重复感染。
* **Lumma Stealer 分片拼装抗分析**：加载器不直接释放完整的 `AutoIt3.exe` 或 `.a3x` 载荷，而是将有效载荷拆分为 `Bell`、`Sewing`、`Monetary`、`Covered` 等十余个碎片文件，结合过滤字符 `"Tr"` 与二进制拼接重组可执行引擎，规避静态文件特征查杀。
* **行为隐蔽与审计规避**：部分分支引导用户改用 `Win + X` 启动终端以绕过传统针对 `RunMRU` 注册表项的审计告警，并采用大小写混淆或特殊字符变体调用系统命令（如 `msIeXec.exe -PAcKᵃGE` 与脱字符 `^` 拼接 `cmd` 指令）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Fix the Click: Preventing the ClickFix Attack Vector - Palo Alto Networks Unit 42](https://unit42.paloaltonetworks.com/preventing-clickfix-attack-vector)
  * [Intelligence Insights: June 2026 - Zscaler](https://www.zscaler.com/jp/blogs/product-insights/intelligence-insights-june-2026)
