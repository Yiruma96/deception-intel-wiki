# [事件] Interlock 勒索团伙借 FileFix 与假更新弹窗入侵企业

* **攻击类型**：ClickFix / FileFix 命令诱导与假更新投递 × 双重勒索软件
* **活跃时间与地区**：2024 年 9 月起持续活跃（2025 年 1–2 月观测到使用 ClickFix，FBI 调查延续至 2025 年 6 月，CISA 于 2025-07-22 发布联合通告；Huntress 统计 2025 年上半年 ClickFix 事件激增 631%） · 北美与欧洲多行业商业机构及关键基础设施 · 截至 2025 年 3 月泄露站点共公开 24 家受害机构（含 2025 年新增 6 家；示例受害数据包括 Milano 697 GB / 369,763 文件、The Siegel Group 11,160 GB / 567,708 文件、McCormick & Priore 3,150 GB / 2,342,500 文件、City of Noblesville 4,140 GB / 3,533,026 文件）。
* **涉事软件与样本**：
  * **威胁团伙与泄露站点**：Interlock 勒索团伙（数据泄露站点 `Worldwide Secrets Blog`，Tor 域名 `http://ebhmkoohccl45qesdbvrjqtyro2hmhkmh6vkyfyjjzfllm3ix72aqaid[.]onion`）。
  * **伪装载体与诱骗域名**：早期伪装 Google Chrome、Microsoft Edge 安装包（`apple-online[.]shop/ChromeSetup.exe`、`MSTeamsSetup.exe`、`MicrosoftEdgeSetup.exe`）；2025 年 1 月起改伪装安全与会议软件（`FortiClient.exe`、`Ivanti-Secure-Access-Client.exe`、`GlobalProtect.exe`、`Webex.exe`、`AnyConnectVPN.exe`、`Cisco-Secure-Client.exe`、`zyzoom_antimalware.exe`）；ClickFix 仿冒站点含 `microsoft-msteams[.]com/additional-check.html`、`microstteams[.]com/additional-check.html`、`ecologilives[.]com/additional-check.html`、`advanceipscaner[.]com/additional-check.html`；被黑及载荷分发源含 `topsportracing[.]com/wp-25`、`airbluefootgear[.]com/wp-includes/images/xits.php`、`64.95.10[.]95:8080/misteams` 及多组 `*.trycloudflare[.]com` 临时隧道（FileFix 变体亦见 `swedrent.com/stat.php` 与 `blake-wright-andorra-learners.trycloudflare.com`）。
  * **恶意载荷与工具链**：PowerShell 后门（v1–v11）、滥用合法 Node.js 运行时（`node-v22.11.0-win-x64.zip`）、Interlock RAT、NodeSnake RAT、SystemBC、Cobalt Strike、窃密木马（`cht.exe`、LummaStealer、BerserkStealer）、键盘记录器（`klg.dll`，记录至 `conhost.txt`）、Windows/Linux/FreeBSD 加密器（常伪装 `conhost.exe`，自删组件 `tmp41.wasd`），以及滥用合法工具（AnyDesk、PuTTY、ScreenConnect、PSExec、WinSCP、Azure Storage Explorer、AzCopy）。
  * **代表性 SHA-256**：假更新器 `576d07cc8919c68914bf08663e0afd00d9f9fbf5263b5cccbded5d373905a296`、`f962e15c6efebb3c29fe399bb168066042b616affddd83f72570c979184ec55c`；ClickFix 加载器 `5c697162527a468a52c9e7b7dc3257dae4ae5142db62257753969d47f1db533e`、`fba4883bf4f73aa48a957d894051d78e0085ecc3170b1ff50e61ccec6aeee2cd`（`1.ps1`）；Interlock RAT `1105a3050e6c842fb9411d4f21fd6fdb119861c15f7743e244180a4e64b19b83`；`cht.exe` `C20BABA26EBB596DE14B403B9F78DDC3C13CE9870EEA332476AC2C1DD582AA07`；`klg.dll` `A4F0B68052E8DA9A80B70407A92400C6A5DEF19717E0240AC608612476E1137E`；Windows 加密器 `4a97599ff5823166112d9221d0e824af7896f6ca40cd3948ec129533787a3ea9`；Linux 加密器 `28c3c50d115d2b8ffc7ba0a8de9572fbe307907aaae3a486aabd8c0266e9426f`。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：被黑站点引流与假更新 / 假人机验证触发

* **行为序列与强迫交互**：
  1. 攻击者通过入侵合法网站实施路过式投递（CISA 指出该手法在勒索团伙中颇为少见），或搭建仿冒 Microsoft Teams、Advanced IP Scanner 等域名承接搜索与访问流量。
  2. 2024 年底主要向访客弹窗推送假冒 Chrome/Edge 浏览器更新（PyInstaller 封装文件，执行同时触发真实官方安装程序掩护）；2025 年 1 月起改以安全/VPN 客户端更新及仿冒 Cloudflare CAPTCHA 页面诱导交互。
* **真实诱骗原话 / 界面文案**：

> **【假验证弹窗与按钮文案】**
> * `"Fix it"`（“修复”，Fake Cloudflare CAPTCHA 页面核心操作按钮）
>
> **【原文转述话术】**
> * 仿冒验证页面声称须完成人机身份验证或修复组件方能访问目标站点，并提示用户按弹窗指引使用键盘快捷键完成后续步骤。

#### 阶段 2：剪贴板静默投毒与命令执行引导（ClickFix / FileFix）

* **行为序列与强迫交互**：
  1. 用户点击 `"Fix it"` 或 FileFix 伪装的上传控件（`<input type="file">` 显示为 `"Choose File"` / `"Browse..."`）后，页面 JavaScript 将恶意加载指令静默写入剪贴板。
  2. **ClickFix 模式**：引导用户按 `Win + R` 打开运行框、`Ctrl + V` 粘贴并按 `Enter` 回车；**FileFix 演化模式**（2025 年 6 月公开并迅速见于在野）：借由文件浏览按钮直接拉起本地资源管理器，诱导用户将内容粘贴至地址栏回车执行，规避对运行框的传统监控。
  3. 回车后分为两条落地支路：仿冒 Advanced IP Scanner 页下载 36 MB 假安装器并自动打开真实官网掩人耳目；仿冒 Teams 等页面则通过混淆加载器下载合法 Node.js 运行时并解码执行双层 Base64 后门，同时跳转微软官网降低警觉。
* **真实诱骗原话 / 界面文案**：

> **【操作指引与剪贴板尾部伪装验证注释】**
> * `"Windows + R"` / `"CTRL + V"` / `"Enter"`（Sekoia 记录的假验证弹窗键盘操作提示）
> * `"By pressing the enter button you confirm you are not a bot"`（“按下回车键即确认您非机器人”，Huntress 记录的在野 ClickFix 剪贴板尾部伪装注释）
> * `"# Capcha Verify"`（“# 验证码校验”，Huntress 记录的在野 FileFix 剪贴板尾部注释）

#### 阶段 3：端内持久化、反沙箱检测与隐蔽远控驻留

* **行为序列与强迫交互**：
  1. 初始 PowerShell 后门（迭代至 v11）以隐藏子进程脱离当前窗口运行，采集宿主权限、系统配置、服务、磁盘及 ARP 缓存，并在 2025 年 2 月版本中新增沙箱护栏（排查 QEMU 虚拟化厂商、低于 4 GB 内存或 1.5 GB 已用内存环境，以及默认桌面命名规则）。
  2. 后门将启动项写入 Windows 启动文件夹或注册表 Run 键（如伪装为 `"Chrome Updater"`），随后经由多组 `.trycloudflare.com` 临时隧道与多 ASN 分散托管的备用 IP 集群（如 BLNWX、Hetzner、Hostkey）轮询指令。
  3. 远控层按需下发定制加壳的 Interlock RAT（端口 443 原始套接字通信）、NodeSnake RAT、SystemBC 或 Cobalt Strike 接管终端。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向用户的界面话术（全程无窗口后台执行并伪装合法更新项名称）。

#### 阶段 4：窃密横向移动、数据外传与双重勒索收割

* **行为序列与强迫交互**：
  1. 部署 `cht.exe`、LummaStealer、BerserkStealer 与 `klg.dll`（按键记录写为 `conhost.txt`）窃取浏览器及在线账号凭据，结合 Kerberoasting 探测及 RDP、AnyDesk、PuTTY、ScreenConnect 横向渗透至域控制器并锁定虚拟机目标。
  2. 利用 Azure Storage Explorer、AzCopy 与 WinSCP 外传敏感档案并上传至新增 Tor 节点。
  3. 通过组策略对象（GPO）批量投递伪装 `conhost.exe` 的跨平台加密器（Windows / Linux / FreeBSD），采用 AES+RSA 加密后附加 `.interlock` / `.!NT3R10CK` / `.1nt3rlock` 扩展名并调用自删除组件擦除自身痕迹。
  4. 释放勒索信并在 `Worldwide Secrets Blog` 公布受害者文件样本与下载入口，以 72–96 小时内泄露数据及招致隐私法规罚则施压索要比特币赎金。
* **真实诱骗原话 / 界面文案**：

> **【勒索信威胁原话（2024-10 `!__README__!.txt` 与 2025-02 `FIRST_READ_ME.txt`）】**
> * `"INTERLOCK - CRITICAL SECURITY ALERT ... In 96 hours, we will release or sell your sensitive data."`（“INTERLOCK 严重安全警报……96 小时内我们将公开或出售您的敏感数据。”）
> * `"If you fail to act within 72 hours, we will begin publishing your data on our leak platforms. The consequences will include: Violations of laws such as GDPR, HIPAA, CCPA, GLBA, and NYDFS Cybersecurity Regulation."`（“若未在 72 小时内响应，我们将在泄露平台发布数据，后果包括违反 GDPR、HIPAA、CCPA、GLBA 及 NYDFS 网络安全法规。”）
> * `"Avoid engaging third-party negotiators or law enforcement; this will void any possibility of resolution."`（“切勿联系第三方谈判人员或执法部门，否则将彻底取消解决可能。”）

![阶段 4 实景（报告原图）：Interlock 数据泄露站点 Worldwide Secrets Blog 首页与谈判入口界面](../assets/report_screenshots/p4_cf/www-sekoia-com-671842a0ad_698ae583.png)

![阶段 4 实景（报告原图）：Interlock DATA LEAKS 页面公开的多家受害企业目录与泄密样本预览](../assets/report_screenshots/p4_cf/www-sekoia-com-671842a0ad_d82da176.png)

---

### 真实样本静态逆向与代码对抗特征

* **执行表面切换与取证漂移**：ClickFix 依托运行框引导，在 `RunMRU` 留下指令痕迹；FileFix 改由网页文件上传交互唤起资源管理器地址栏执行，使执行链父进程特征与取证位置迁移至浏览器子进程及 `TypedPaths`，同时借 Node.js 合法可执行文件执行隐藏日志式脚本负载以规避纯 PowerShell 策略拦截。
* **共享加壳器与协议隐蔽设计**：Interlock 家族二进制普遍采用共享自研加壳器，解壳逻辑置于 TLS（线程局部存储）回调阶段；后门通信采用 XOR 与 Gzip 压缩负载，支持 `"ooff"` 远程停机并借 Cloudflare 临时隧道与多自治域备用 IP 增强抗封锁能力；RAT 与加密器均内置微型自删除 DLL 实现执行后痕清理。
* **高维行为映射与端侧防护要点**：核心攻击阶段归属于**初始访问**（被黑网站投毒与用户交互执行）、**防御规避**（合法运行时代理、沙箱护栏与自删除）与**影响**（加密停机与数据泄密勒索）；终端侧应重点限制浏览器及资源管理器拉起脚本解释器，并阻断异常 Cloudflare Tunnel 外联与加密批量写入行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Interlock Ransomware: Evolving Under the Radar with ClickFix - Sekoia](https://www.sekoia.com/blog/interlock-ransomware-evolving-under-the-radar)
  * [#StopRansomware: Interlock (AA25-203A) - CISA](https://www.cisa.gov/news-events/cybersecurity-advisories/aa25-203a)
  * [ClickFix Attack: Variants, Detection & How It Works - Huntress](https://www.huntress.com/blog/dont-sweat-clickfix-techniques)
