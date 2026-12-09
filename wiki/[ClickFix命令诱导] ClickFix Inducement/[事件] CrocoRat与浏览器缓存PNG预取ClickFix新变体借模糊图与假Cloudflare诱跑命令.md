# [事件] CrocoRat与浏览器缓存PNG预取ClickFix新变体借模糊图与假Cloudflare诱跑命令

* **攻击类型**：ClickFix 命令诱导 / 社会工程学恶意载荷投递（DNS TXT 记录隐匿二阶段指令 + 浏览器缓存伪装 PNG 预取执行）
* **活跃时间与地区**：2026 年 10 月披露 · 波及全球 Windows 终端（覆盖企业办公终端与个人设备；原文亦提及 ClickFix 类攻击跨平台针对 Windows Run、PowerShell 及 macOS Terminal，未披露具体感染数量与实际损失金额）
* **涉事软件与样本**：恶意家族：CrocoRat（远程访问木马 RAT 及加密货币窃密木马）；仿冒品牌与诱饵组件：仿冒 Cloudflare 徽标、伪造 Google reCAPTCHA 验证复选框、刻意拼写错误的仿冒域名（展示模糊房屋布线图）、假 Zoom 通话技术修复提示；辅助组件：样本包中未执行的 Python 启动器（用于区分企业与个人环境并差异化投递载荷）、被入侵网站集群中预取至浏览器缓存的伪装 PNG 恶意脚本（原文未披露具体域名、IP 或文件哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：诱饵落地页接触与背景/缓存预加载

* **行为序列与强迫交互**：
  1. **CrocoRat DNS TXT 变体（Flare 研究披露）**：受害者疑似通过恶意电子邮件或恶意网站链接，误入一个刻意拼写仿冒的域名落地页；页面以一张模糊的房屋布线图（blurred house-wiring diagram）作为背景诱饵，营造需要验证才能查看内容的视觉假象。
  2. **浏览器缓存 PNG 预取变体（Microsoft Threat Intelligence 披露）**：受害者访问一组已被攻击者入侵的网站集群；在页面向用户发出任何复制或运行命令的指示之前，网页即在后台静默将恶意脚本载荷伪装为 PNG 图片文件，预取（pre-fetch）并写入设备本地的浏览器缓存中。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：伪造 Cloudflare / reCAPTCHA 验证弹窗与剪贴板命令诱导

* **行为序列与强迫交互**：
  1. 页面弹出伪造的 reCAPTCHA 验证复选框，并在旁侧配以仿冒的 Cloudflare 徽标，或呈现虚假的 Zoom 通话更新/技术故障验证提示，诱导受害者点击交互。
  2. 攻击页面将恶意命令写入受害者剪贴板，并在界面上给出经典的 ClickFix 操作指引，诱使受害者按下 `Win+R` 打开 Windows 运行对话框或打开 PowerShell/终端，粘贴并执行剪贴板中的命令。
* **真实诱骗原话 / 界面文案**：

> **【ClickFix 验证提示与操作指引文案】**
> * `"Open PowerShell and paste the text"`（打开 PowerShell 并粘贴文本）
> * `"press Windows+R"`（按下 Windows+R）
> * `"paste this command"`（粘贴此命令）
> * `"verification failed"`（验证失败）
>
> **【原文转述诱骗说辞】**
> * 针对虚假 Zoom 通话等场景，界面提示用户需要安装更新以 `"fix"`（修复）所谓的技术故障。

#### 阶段 3：端侧执行触发隐匿二阶段加载（DNS TXT 查询或读取缓存伪 PNG）

* **行为序列与强迫交互**：
  1. **DNS TXT 隐匿解析（CrocoRat 变体）**：受害者粘贴到 PowerShell 中执行的初始命令本身并不直接包含后续载荷的下载 URL，而是向攻击者控制的 DNS 服务器发起 DNS TXT 记录查询；DNS 服务器返回的 TXT 记录中携带了下一条 PowerShell 指令，从而引导系统启动后续下载链。此举将真实指令从剪贴板首段命令中剥离，延后并削弱早期取证与检测上下文。
  2. **浏览器缓存伪 PNG 本地加载（缓存预取变体）**：当受害者随后被诱骗执行恶意命令时，先前伪装为 PNG 预取的恶意脚本已经驻留于本机浏览器缓存内；命令直接读取并加载缓存中的内容执行，既隐藏了载荷脚本正文，又绕过了 Windows 运行对话框（Run dialog）的字符长度限制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：环境识别差异化投递、持久化控制与凭据窃密

* **行为序列与强迫交互**：
  1. 缓存脚本或 DNS TXT 引导的后续 PowerShell 指令从外部拉取并执行下一阶段载荷，在内存中激活 CrocoRat 等远控与窃密木马。
  2. Flare 在 CrocoRat 恶意软件包的静态分析中还发现了一个未执行的 Python 启动器，显示攻击者正在测试根据受害主机环境进行差异化载荷投递的策略：对识别为企业环境（corporate）的系统仅选择部署安静、持久化的远程访问权限以降低告警风险；对识别为个人设备（personal）的系统则同时部署 RAT 以及凭据与加密货币窃密木马。
  3. 攻击者随后通过进程注入、键盘记录与浏览器密码库读取等手段，窃取企业凭据、Web 浏览器保存的口令以及加密货币钱包资产。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Dark Reading: ClickFix Attacks Evolve with CrocoRat DNS TXT & Browser Cache PNG](https://www.darkreading.com/cyberattacks-data-breaches/clickfix-attacks-evolve-better-hide-malicious-payloads)
  * [Aviatrix Threat Research: ClickFix Payload Hiding Techniques 2026](https://aviatrix.ai/threat-research-center/clickfix-attacks-evolve-hide-malicious-payloads-2026)
