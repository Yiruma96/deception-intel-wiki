# [事件] Lumma_Stealer假破解软件与Fake_CAPTCHA大面积窃密集群

* **攻击类型**：ClickFix 命令诱导（Fake CAPTCHA 剪贴板投毒） / 搜索投毒与伪造破解软件多向量分发
* **活跃时间与地区**：2024 年末至 2025-07 · 全球北美、欧洲、拉美及亚太（覆盖高科技、金融、制造、零售、政府、法务、能源与汽车等行业）· 2025 年 3–5 月间关联感染超 `394,000` 台 Windows 设备，微软 DCU 于 2025-05-21 联动查封/阻断约 `2,300` 个核心恶意域名；Proofpoint 披露 2024-09-18 GitHub 漏洞通知波次波及全球至少 `300` 家机构；Unit 42 于 2025 上半年观测 ClickFix 周发案峰值达 `126` 起（2025-03-24）并协助近 `10` 起应急响应
* **涉事软件与样本**：
  * **恶意家族与 MaaS 归属**：`Lumma Stealer`（又称 `LummaC2`，开发者及 MaaS 运营追踪为 `Storm-2477`，被 `Octo Tempest`、`Storm-1607`、`Storm-1113`、`Storm-1674` 等勒索同伙使用）；并发投递或配套载荷包括 `XWorm`、`NetSupport RAT`、`Latrodectus`
  * **伪装载体与诱饵**：假破解/盗版软件、搜索引擎恶意广告（冒用 `"Notepad++ download"`、`"Chrome update"`）、仿冒 GitHub 安全漏洞通知与 `reCAPTCHA Phish` 工具包、伪造酒店预订/加拿大健身与在线教育发票邮件、`hCaptcha` / `Cloudflare` 假人机验证页
  * **典型外联基础设施（已去活）**：
    * 链上与 TDS 节点：`data-seed-prebsc-1-s1[.]bnbchain[.]org`（EtherHiding）、`Prometheus TDS`、`binadata[.]com`、`check[.]foquh[.]icu`、`185[.]147[.]125[.]174`
    * 抢注与载荷托管：`iplogger[.]co`、`pub-164d8d82c41c4e1b871bc21802a18154.r2[.]dev`、`pub-626890a630d8418ea6c2ef0fa17f02ef.r2[.]dev`、`github-scanner[.]com/l6E.exe`、`storageinstance[.]oss-ap-southeast-1[.]aliyuncs[.]com/link/process/pennicle[.]txt`
    * C2 节点：`sumeriavgv[.]digital`、`stuffgull[.]top`、`eemmbryequo[.]shop`、`steamcommunity[.]com/profiles/76561199724331900`（Steam 个人主页回退 C2）及加密 Telegram 频道回退 C2
  * **代表性 SHA-256 哈希**：
    * Unit 42：`PartyContinued.exe` `2bc23b53bb76e59d84b0175e8cba68695a21ed74be9327f0b6ba37edc2daaeef`、`Boat.pst`（CAB 归档）`06efe89da25a627493ef383f1be58c95c3c89a20ebb4af4696d82e729c75d1a7`
    * Proofpoint：`d9ab6cfa60cc75785e31ca9b5a31dae1c33022bdb90cb382ef3ca823c627590d`、`d737637ee5f121d11a6f3295bf0d51b06218812b5ec04fe9ea484921e905a207`
    * 本地实样 `LummaStealer-hCaptcha-ClickFix`：`93e3d9f27acfa81dc9e186f36a92a4e07a0a464874b5131d1f71268f312215fe`（本地归档：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/raw_archives/LummaStealer-hCaptcha-ClickFix_93e3d9f27acf_93e3d9f27acfa81dc9e186f36a92a4e07a0a464874b5131d1f71268f312215fe.zip`、`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/payloads/LummaStealer-hCaptcha-ClickFix_93e3d9f27acfa81d.html`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：多向量流量劫持与高仿主题诱饵导流

* **行为序列与强迫交互**：
  1. **恶意广告与破解软件引流**：攻击者针对 `"Notepad++ download"`、`"Chrome update"` 等高频软件检索投放恶意竞价广告导流至克隆站点，或在文件分享平台捆绑静默释放的盗版破解包。
  2. **被黑站点与链上 EtherHiding**：2025 年 4 月起，大量被入侵网站内嵌的 JavaScript 直接向币安智能链（BSC）测试网节点拉取动态 ClickFix 诱饵代码，规避传统域名封堵。
  3. **定向邮件与 GitHub 通知**：2024-09-18 团伙在 GitHub 仓库批量提交伪造“安全漏洞”评论触发官方邮件通知；2025-04-07 向加拿大机构发送数千封带收件人邮箱的健身计划/网课发票邮件，经 `Prometheus TDS` 过滤跳转至 `binadata[.]com`；另有利用免费影视流媒体与仿冒酒店预订确认页导流至假人机验证落地页。
* **真实诱骗原话 / 界面文案**：

> **【搜索广告与发票邮件诱饵主题原文】**
> * `"Notepad++ download"` / `"Chrome update"`（英语：竞价投毒靶向搜索词）
> * `"Invoice for [recipient email]"`（英语：2025-04 加拿大定向发票钓鱼主题）
> * `"Security Vulnerability"`（英语：2024-09 伪造 GitHub 通知安全漏洞诱饵）
>
> **【本地实样假 hCaptcha 初始验证卡片（93e3d9f2）】**
> * `"Verify You're Not Bot Check"` / `"Please verify"` / `"I am human"` / `"hCaptcha"`（英语：“人机校验验证” / “请验证” / “我是人类” / “hCaptcha”）
> * `"\"Verification helps keep our platform secure.\""`（英语：“‘验证有助于保障我们平台的安全。’”）

#### 阶段 2：假 CAPTCHA 点击触发剪贴板静默注入与伪装注释遮蔽

* **行为序列与强迫交互**：
  1. 落地页渲染高仿 `"I'm not a robot"` 或 `hCaptcha` / `reCAPTCHA` 验证卡片。受害者点击复选框或验证区域后，后台脚本（如本地实样 `93e3d9f2` 对分段变量拼接）立即调用剪贴板写入接口注入混淆的多阶段系统执行指令。
  2. 为防止受害者在粘贴时察觉异常，部分活动在命令行末尾追加伪装验证注释（如 `"Cloud Identificator: 2031"` 或伪造 reCAPTCHA 文本），利用输入框可视宽度限制将前段恶意命令挤出视野。
* **真实诱骗原话 / 界面文案**：

> **【假 CAPTCHA 验证按钮与剪贴板末尾伪装文本】**
> * `"I'm not a robot"`（英语：“我不是机器人”）
> * `"Cloud Identificator: 2031"`（英语：Unit 42 披露追加于注入命令行末尾的伪装注释）

#### 阶段 3：三步键盘指引诱导 `Win+R` / `Win+X` 绕过浏览器隔离落地载荷

* **行为序列与强迫交互**：
  1. 页面随即切换为分步键盘操作弹窗（如本地实样 `#floating-box`），引导受害者自行按下 `Windows + R`（部分变体改诱按 `Win + X` 唤起终端以避开 `RunMRU` 痕迹）、`CTRL + V` 粘贴并回车。
  2. 执行后，系统原生工具（如 `mshta` 或隐藏窗口脚本解释器）向抢注域名 `iplogger[.]co`、阿里云新加坡 OSS（`pennicle[.]txt`）、Cloudflare R2（`pub-*.r2[.]dev`）或跳板 IP 请求加密脚本并在内存拉起二阶段载荷；在 Unit 42 追踪变体中，阶段器 `PartyContinued.exe` 释放 `Boat.pst`（CAB 归档），经系统工具解包重组出伪装命名的 AutoIt3 执行引擎与 `.a3x` 编译载荷加载 `Lumma Stealer`。
* **真实诱骗原话 / 界面文案**：

> **【本地实样三步键盘运行弹窗文案（93e3d9f2）】**
> * `"Complete the task to proceed."`（英语：“完成任务以继续。”）
> * `"Step 1: Press Windows + R"`（英语：“第 1 步：按 Windows + R”）
> * `"Step 2: Press CTRL + V"`（英语：“第 2 步：按 CTRL + V”）
> * `"Step 3: Press ⏎ Enter"`（英语：“第 3 步：按 ⏎ Enter”）
> * `"Hint: use your keyboard"`（英语：“提示：请使用您的键盘”）

#### 阶段 4：进程镂空隐蔽窃密与多渠道回退 C2 外传（全球 39.4 万+ 感染集群）

* **行为序列与强迫交互**：
  1. 载荷通过进程镂空注入 `msbuild.exe`、`regasm.exe`、`regsvcs.exe` 或 `explorer.exe` 等受信任系统进程中运行，并按 C2 下发的 `"ex"` / `"c"` 配置节动态执行采集。
  2. 批量窃取 Chromium/Edge 与 Mozilla 系浏览器保存密码、会话 Cookie、自动填充数据，收割 MetaMask、Electrum、Exodus 等加密钱包本地密钥与扩展数据，以及 VPN（`.ovpn`）、邮件/FTP 客户端、Telegram 数据与桌面敏感文档（`.pdf`/`.docx`/`.rtf`），并可追加下发剪贴板劫持插件与挖矿模块。
  3. 窃取数据以分块形式经 HTTPS 回传藏于 Cloudflare 代理后的 Tier 1 C2；若主节点失联，按固定顺序回退查询加密的 Telegram 频道与 Steam 个人资料页获取新 C2 地址。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（报告原图）：微软披露的 Lumma Stealer 全球 Windows 设备感染与遭遇热力分布图](../assets/report_screenshots/p4_cf/www-microsoft-com-f28ea26b29_b07e7e16.png)

---

### 真实样本静态逆向与代码对抗特征

* **前端热链与片段拼接混淆（本地实样 `93e3d9f2`）**：
  * 该 `4,473` 字节明文 HTML 实样通过外部矢量图库热链 `hCaptcha` 徽标规避本地图像指纹，点击 `#initial-box` 后将解释器文件名与阿里云 OSS 远程拉取语句拆分为多组独立常量拼接，再借 `navigator.clipboard.writeText` 写入剪贴板并切换至 `#floating-box` 键盘指引，本地单包不包含密码框与家族明文字符串。
* **多阶段二进制免杀与基础设施抗下架设计**：
  * `Lumma` 核心模块（C++/ASM）集成 LLVM 控制流平坦化、自定义栈解密、大栈变量、死代码与系统调用/天堂之门技术以干扰静态反编译；`PartyContinued.exe` 阶段器采用白工具解包 CAB 并拼接重组 AutoIt3 宿主与脚本载荷。
  * 分发层叠加 BSC 链上合约托管（EtherHiding）与 Cloudflare R2 / 公有云 OSS 高信誉托管；通信层结合 ChaCha20 保护的 Telegram 与自定义栈加密的 Steam 主页回退指针保持 C2 韧性。
* **防御缓解要点**：围绕初始访问、用户执行与防御规避三大战术环节，重点拦截浏览器非官方验证页写入剪贴板后引发的 `Win+R`/`Win+X` 命令行执行链，限制脚本宿主与无签名可执行体访问公有云对象存储与未受控域名，并对受信任系统进程出现异常进程镂空及 DPAPI 凭据批量读取行为实施阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Microsoft Security Blog: Lumma Stealer — Breaking Down Delivery Techniques & 394,000+ Infections (2025-05-21)](https://www.microsoft.com/en-us/security/blog/2025/05/21/lumma-stealer-breaking-down-the-delivery-techniques-and-capabilities-of-a-prolific-infostealer)
  * [Palo Alto Unit 42: Preventing ClickFix Attack Vector Delivering Lumma Stealer](https://unit42.paloaltonetworks.com/ja/preventing-clickfix-attack-vector)
  * [Proofpoint: ClickFix Social Engineering Technique Floods Threat Landscape](https://www.proofpoint.com/jp/blog/threat-insight/security-brief-clickfix-social-engineering-technique-floods-threat-landscape)
* **真实下载样本**：
  * MalwareBazaar 在野样本（SHA-256：`93e3d9f27acfa81dc9e186f36a92a4e07a0a464874b5131d1f71268f312215fe`）：[bazaar.abuse.ch/sample/93e3d9f27acfa81dc9e186f36a92a4e07a0a464874b5131d1f71268f312215fe/](https://bazaar.abuse.ch/sample/93e3d9f27acfa81dc9e186f36a92a4e07a0a464874b5131d1f71268f312215fe/)
  * 本地样本总库路径（原始归档）：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/raw_archives/LummaStealer-hCaptcha-ClickFix_93e3d9f27acf_93e3d9f27acfa81dc9e186f36a92a4e07a0a464874b5131d1f71268f312215fe.zip`
  * 本地样本总库路径（解包载荷）：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/payloads/LummaStealer-hCaptcha-ClickFix_93e3d9f27acfa81d.html`
  * 关联本地样本剖析档案：`[sample] ClickFix_LummaStealer_FakeHCaptcha_AliOSS_Pennicle_HTML_93e3d9f2.md`
