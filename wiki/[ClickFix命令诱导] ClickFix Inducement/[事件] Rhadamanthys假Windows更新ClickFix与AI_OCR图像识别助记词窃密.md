# [事件] Rhadamanthys 假 Windows 更新全屏 ClickFix 与 AI OCR 图像识别助记词窃密

* **攻击类型**：ClickFix 全屏假系统更新 / 假冒主题网页剪贴板诱骗（结合 PNG 像素隐写与无文件内存注入）投递 AI OCR 窃密木马
* **活跃时间与地区**：2022 年首次出现（2024 年发布集成 AI OCR 的 v0.7.0；2025 年 8 月至 11 月多波次 ClickFix 活动高发；2025 年 11 月 13 日遭国际执法行动 Operation Endgame 打击基础设施，2025 年版 0.9.X 系列仍在地下市场演变） · 北美、南美、欧洲及娱乐/媒体与地面运输（Surface Transportation）等行业 · 原文披露地下租赁价 250 美元/30 天（或 300–500 美元/月），Operation Endgame 专项打击使受其覆盖的邮件恶意活动在 Proofpoint 监测中的占比由 2023 年 3 月的 17% 降至 2025 年 9 月的 1%
* **涉事软件与样本**：
  * **恶意家族**：`Rhadamanthys`（开发者代号 `"kingcrete2022"`，MaaS 模式运营，配套售卖 `Elysium Proxy Bot` 与加密加壳服务 `Crypt Service`；2025 年部分活动亦伴随 `LummaC2`、`CastleLoader`、`DOILoader`、`zgRAT` 等）
  * **仿冒诱饵与载体**：全屏假 Windows 安全更新提示页、伪造 Cloudflare Turnstile 验证页、仿冒物流公司表单页、Lovable App 构建的假冒 `"YouTube DMCA"` 版权申诉页、`shielders.msi`（SHA-256：`13f0bf908679bea560806fd3c14ef581b3cadbab2ff07a6adf04d97995924707`）、`DpiChrysler.exe`（SHA-256：`b0c9d619256fdf220fbb39945fac5a040b5e836f1eae0459b4fcbf2b451420a7`）
  * **恶意域名与 IP / C2**：
    * 网页注入与落地页：`tdsworkout[.]com`、`103[.]136[.]68[.]61`、`cashorix[.]xyz`、`xpoalswwkjddsljsy[.]com`、`galaxyswapper[.]pro`、`193[.]24[.]211[.]233`、`Budparbanjarnegara[.]com`、`appeal[.]strike-submit[.]com`、`policy[.]video`、`support-review[.]org`、`trust-review[.]org`、`compliance-review[.]org`、`channel-review[.]org`、`application-review[.]org`、`submit-appeal[.]com`、`theguardshield[.]com`、`cloudwardena[.]com` 等
    * ClickFix HTA / PS1 / Bin 载荷地址与哈希：`http[:]//141[.]0x62[.]80[.]175/kick[.]dat`（SHA-256：`ff14b28408121ebe4a5d0c2f14b9dc99e987e89b56392dc214481197d4815456`）、`http[:]//xoiiasdpsdoasdpojas[.]com/`（PS1 SHA-256：`c9026ffc02f11204ac1eb1183376a5cee74f7897d948bdcd59c06f31de2671fa`）、`https[:]//google[.]strike-submit[.]com/DMCA_Notice[.]hta`、`https[:]//google[.]strike-submit[.]com/agreeses[.]bin`（ClickFix 载荷 SHA-256：`bc2508708feb0ccc652494f8e28620bd871a8b6e1d26c7cdd61ab070f2594bbc`、`ccdd8a6dc97eeba07e586f059eae7944dd767519f2c3b2233ff90d3dc4e8e3f0`）
    * Rhadamanthys C2：`https[:]//84[.]200[.]80[.]8/gateway/53c06hop.fp0g1`、`https[:]//85[.]192[.]61[.]140/gateway/h2u7sp2d[.]ab87a`、`193[.]221[.]200[.]93`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：被黑网站注入、物流仿冒与 YouTube DMCA 版权申诉引流

* **行为序列与强迫交互**：
  1. **被黑站点网页注入 + 假 Windows 更新全屏诱骗（2025 年 10–11 月）**：多个威胁团伙通过邮件发送指向被入侵合法网站（如 `tdsworkout[.]com`）的链接；受害者访问后，被注入的脚本加载攻击者托管的假冒 Cloudflare Turnstile 校验框，一旦通过点击校验，浏览器随即切换为**全屏模式**，展示高度仿真的蓝底“Windows 安全更新卡在 95%”界面。
  2. **物流公司与 YouTube 版权申诉变体（2025 年 8–10 月）**：在 Proofpoint 披露的另外两起关联活动中，攻击者分别通过邮件诱使地面运输行业收件人访问仿冒物流公司网页签署表单并点击 `"submit"` 后跳转至 ClickFix 页面；或向娱乐与媒体机构发送内嵌 PDF 的邮件，经 `policy[.]video` / `support-review[.]org` 跳转至利用 `Lovable App` 搭建的假冒 `"YouTube DMCA"` 版权申诉页（`appeal[.]strike-submit[.]com`），要求输入其 YouTube 频道 URL 并实时抓取频道元数据以虚构“需要提交申诉”的紧迫感。
* **真实诱骗原话 / 界面文案**：

> **【全屏假 Windows 安全更新 95% 卡住界面原话】**
> * `"Working on updates. Please do not turn off your computer. Part 3 of 3: Check security 95% complete. Attention! To complete the update, install the critical Security Update"`（正在处理更新。请勿关闭计算机。第 3 部分（共 3 部分）：检查安全性 95% 已完成。注意！要完成更新，请安装关键安全更新）
>
> **【原文转述话术】**
> * 物流仿冒网页要求收件人签署表单并点击 `"submit"` 按钮；假冒 `"YouTube DMCA"` 网站要求目标输入其 YouTube 频道 URL 并声称该频道需要进行版权申诉。

![阶段 1 实景（报告原图）：Malwarebytes 披露的全屏假 Windows 安全更新 95% 界面及 Win+R 粘贴运行指引](../assets/report_screenshots/p4_cf/www-malwarebytes-com-aa40718378_85593953.png)

#### 阶段 2：诱导复制粘贴 `Win+R` 运行恶意 `mshta` / PowerShell 指令

* **行为序列与强迫交互**：
  1. 在全屏假 Windows 更新界面下方（以及物流/YouTube DMCA 变体的 ClickFix 弹窗中），攻击者将后台已写入剪贴板的恶意指令包装为“安装关键安全更新”或完成验证的操作步骤，逐步指示用户按下 `Win + R` 打开「运行」对话框，按 `Ctrl + V` 粘贴后点击 `"OK"` 或按 `"Enter"` 执行。
  2. 被粘贴执行的首阶段指令通常为调用 `mshta.exe` 或 PowerShell 下载远程脚本（例如 `http[:]//141[.]0x62[.]80[.]175/kick[.]dat` 或 `https[:]//google[.]strike-submit[.]com/DMCA_Notice[.]hta`）；为逃避常规拦截名单，URL 中常对 IP 第二八位字节采用十六进制编码（如 `0x62` 对应 `98`）并频繁轮换路径。
* **真实诱骗原话 / 界面文案**：

> **【假 Windows 更新页操作指引原话】**
> * `"Step 1 - Hold "[Windows]" Press "R""`（第 1 步 - 按住“[Windows 徽标键]”并按“R”）
> * `"Step 2 - Hold "Ctrl" Press "V""`（第 2 步 - 按住“Ctrl”并按“V”）
> * `"Step 3 - Press "OK" or "Enter""`（第 3 步 - 按“OK”或“Enter”）

#### 阶段 3：PNG 像素红通道隐写、无文件解密与合法进程内存注入

* **行为序列与强迫交互**：
  1. **PNG 隐写与内存加载链路（Malwarebytes 2025-11 报告）**：`mshta.exe` 拉取混淆 JScript 后执行包含大量垃圾代码干扰分析的 PowerShell，进而解密并加载 `.NET` 程序集加载器；该加载器从外观完全正常的 PNG 资源图像像素颜色数据（特别是**红色通道**）中通过自定义隐写算法提取并解密隐藏的 Shellcode。
  2. 加载器随后利用经典内存注入手法（调用 `VirtualAllocEx`、`WriteProcessMemory` 与 `CreateRemoteThread`）将还原的 Shellcode 注入 `explorer.exe` 等受信任系统进程内存中无文件运行，最终落地 `Rhadamanthys`（部分波次亦投递 `LummaC2`）。
  3. **多加载器与宏链变体（Proofpoint 2025-08–10 报告）**：在 YouTube DMCA 活动中，HTA 通过修改注册表启用 VBA 宏，在内存中通过 COM 静默构建含分段 Base64 拼装 `AutoOpen` 宏的 Excel 工作簿，下载 `agreeses[.]bin` 并向 Excel 进程注入 64 位 Shellcode（疑似由商业工具 MacroPack Pro 生成）；在物流仿冒活动中，ClickFix 指令下载 tar 压缩包运行 `CastleLoader`，继而加载 `DOILoader` 与 `Rhadamanthys`。此外，v0.7.0 起 Rhadamanthys 亦广泛支持以 MSI 安装包（如 `shielders.msi`）形式投递以规避检测。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：全量凭据窃取与 AI OCR 图像识别助记词收割

* **行为序列与强迫交互**：
  1. Rhadamanthys 在受害者终端运行后，收集浏览器凭据、Cookie、系统指纹信息、应用程序数据及加密货币钱包信息。
  2. 自 **v0.7.0** 起，Rhadamanthys 集成了客户端 **AI OCR（光学字符识别）**能力，可自动扫描受害者本地磁盘上的图片与截图文件，识别并提取其中记录的加密货币钱包助记词（Seed Phrases），连同识别图像一并回传至 C2 服务器（如 `84[.]200[.]80[.]8`、`85[.]192[.]61[.]140`、`193[.]221[.]200[.]93`）进行盗币变现。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **URL 编码与多阶段脚本混淆**：第一阶段 `mshta.exe` 请求的载荷地址对 IP 第二八位字节实施十六进制编码（如 `141[.]0x62[.]80[.]175`）并轮换 URI 路径；第二阶段 PowerShell 填充垃圾代码干扰静态分析；YouTube 变体通过 HTA 篡改注册表放行宏并在内存中通过 COM 对象静默拼装含 Base64 分段的 `AutoOpen` 宏执行 `VirtualAlloc` + `RtlMoveMemory` + `CreateThread` 注入。
* **PNG 像素隐写与无文件执行**：在 Malwarebytes 披露的 ClickFix 波次与 Proofpoint 记录的 2025 年 0.9.X 系列更新中，恶意 Shellcode 被编码隐藏于 PNG 图像像素色彩通道（重点为红色通道）中，运行期由 `.NET` 加载器从原始图像像素重建并解密后直接注入 `explorer.exe` 等受信任系统进程，规避磁盘静态查杀。
* **AI OCR 客户端扫描与防御对策**：v0.7.0 在客户端集成基于机器学习/AI 的 OCR 引擎专职定位包含钱包助记词的图像，并引入 MSI 安装包伪装与重执行延迟机制；Recorded Future 提出可通过预先在终端创建已知 Rhadamanthys 互斥体作为“Kill Switch”阻断其运行。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Recorded Future: Rhadamanthys Stealer Adds Innovative AI OCR Feature in Version 0.7.0](https://www.recordedfuture.com/research/rhadamanthys-stealer-adds-innovative-ai-feature-version)
  * [Malwarebytes: New ClickFix Wave Infects Users with Hidden Malware in Images & Fake Windows Updates (2025-11)](https://www.malwarebytes.com/blog/news/2025/11/new-clickfix-wave-infects-users-with-hidden-malware-in-images-and-fake-windows-updates)
  * [Proofpoint: Operation Endgame Quakes Rhadamanthys](https://www.proofpoint.com/us/blog/threat-insight/operation-endgame-quakes-rhadamanthys)
