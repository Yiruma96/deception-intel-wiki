# [事件] VenomRAT假货运SVG附件与ScrubCrypt隐蔽HVNC桌面劫持

* **攻击类型**：高危权限诱导 · 伪造货运发票 SVG 附件（HTML 走私）与多阶段混淆远控窃密插件链
* **活跃时间与地区**：2020 年起出现，Proofpoint 自 2022 年观测入邮件攻击链，2024 年中至 2025 年夏进入高发期（2024 年 12 月峰值达 17 起活动、2025 年 4 月达 14 起；FortiGuard 于 2024 年 4 月 8 日深度剖析 ScrubCrypt 投递链；2025 年 11 月 13 日国际执法行动 Operation Endgame 宣布查封其基础设施并在希腊逮捕主要嫌疑人） · 拉丁美洲、西欧及北美（TA558 贡献 2022 年以来 58% 的邮件观测占比，重点面向葡语/西语及酒店接待业；TA2541 面向北美与欧洲航空相关企业；单波邮件规模通常不超过 1,000 封）
* **涉事软件与样本**：远控家族 `VenomRAT`（基于开源 `Quasar RAT` 改造，含 v6.0.3 键盘记录与抓取功能）、混淆加壳/加载器 `BatCloak` 与 `ScrubCrypt`（含 `ScrubBypass`）、插件分发模块 `SendFile.dll` 及多款后续插件（`NanoCore`、`XWorm`、`Remcos`、加密货币与通信软件窃密模块）；伪造附件与中间载体 `INV0ICE_#TBSBVS0Y3BDSMMX.svg`、`INV0ICE_#TBSBVS0Y3BDSMMX.zip`、`pointer.cmd`、`strt.cmd`、`xwrm3.1.vbs`、`remcos.vbs`；已被查封的售卖与授权域名 `remotesystem[.]in`、`venomlicense[.]com`；C2 与载荷托管基础设施 `hjkdnd[.]duckdns[.]org`、`mup830634[.]duckdns[.]org`、`markjohnhvncpure[.]duckdns[.]org`、`homoney177[.]duckdns[.]org`、`febvenom8[.]duckdns[.]org`、`rachesxwdavid[.]duckdns[.]org`、`nanoshield[.]pro`、`nanoshd[.]pro`、`kisanbethak[.]com`；FortiGuard 披露关联样本 SHA-256（30 枚）：`06779e1015bd7dd2012ad03f7bb3f34e8d99d6ca41106f89cb9fb1ec46fe034e`、`0b5631041336a58ab859d273d76c571dd372220dfa1583b597a2fe5339ad4bf7`、`0f1d6aab547ceca6e71ac2e5a54afdaea597318fe7b6ca337f5b92fdff596168`、`2373840bc455d601551304ec46c281b218e90a91dce3823709c213814636e899`、`258578c03ca314ac3a636a91e8b3245230eae974cf50799d89b3f931e637014c`、`411ad772af94a042413af482a2ef356d3217bcc5123353e3c574347cb93e3d5a`、`4a4b5c22c877437c359ef2acaeeb059881da43b11798581cf2f31c2c83fc3418`、`4cda23993d793ef070be7b9066f31a45b10c1e72d809f4a43726da977a0069d8`、`51ecf11a64e934409bfada2b6f0c4d89c3420ca95640bc88f928906e6f0b4832`、`53a522051e0319176dece493b7e2543135ed41c402adbfeda32a5f6be7d68175`、`546a85e384ced3d4535bad16a877ecd36a79849c379c5daa357689116f042c1b`、`5c5caa3182d6b121c1445d6ca81134ec262cd5ea4f9ef1944f993b63d1987647`、`5f1746b4bd8d94d4d3feb1e2d4a829b6c3bab9341e272341f4b3a1da01d20745`、`6aaff578555cb82159a9c16a159f0437c39b673744e0c537c4b7f0f67f56c5d9`、`6ac5c7284aaa0c195723df7a78ae610a7ee096b3b5bc19f6838451acd438116e`、`71a22bed7ab5a26158fc1cf1b7bb87146254672483aad72736817ff16e656c7b`、`7d7a710e3c0e5da830213f9b72f44a72d721adcf17abc838f28286dde8a1e8d9`、`7d9c8d44554ee10310805920afb51249a1e8cd3e32b430e8c9638fec316913d3`、`85790dad1a0af5febd7d90e0ec9ce680ec87dcc31a94a25bfb454bb121164bfd`、`8e97019f8c4712f1fc9728c4706112a5ef85a05aa809985709faef951925e094`、`94b2e06e45407f193cfe58e18f5c250bbd1b8e857a754f1c366913129b9dada7`、`bee35a9d30d6f69cd6d173c6a6a93110cac59ab3710e32eced6f266581e88b87`、`cd1364d8c7f6f0246ed91cd294e2e506e7c94ba2f9a33c373c6fcfe04bbe17e7`、`d04bf1a9f6014bf4bcdb3ac4eb6d85bcc4159ae25a7f00c4493cbcb8e892e159`、`d05ad3dc62e1dc45fd31dc2382c1ea5e5f26f4f7692cb2ef8fd1c6e74b69fa16`、`dc2c1694d363d78cdfed0574cf51413b9b48d932e076033bb76cf69a4470b7e9`、`dceea68a037376b323d2a934f9fdc59bfbd2c2c0ed66014bdf059f403f4dc6f2`、`e190d172b7d3c7f1055052f0ed3da5d5979a8a2b622ca2fbcea90774a5bf6008`、`f02c04bc428694a11917375f41ecb7c7aa326cf242b4c56ed1e7b3ae14d5dd68`、`f4164be3d357682754559aa32ea74c284eee64140d3f56a63a225d5de10d051c`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪造货运送达、客户投诉与包机主题钓鱼邮件投递

* **行为序列与强迫交互**：
  1. 在 FortiGuard 追踪的投递链中，攻击者向企业员工发送假冒货运送达通知与随附发票的钓鱼邮件，附件采用传统邮件网关不易拦截的矢量图文件 `INV0ICE_#TBSBVS0Y3BDSMMX.svg`。
  2. 在 Proofpoint 长期观测中，多个威胁团伙亦频繁借主题邮件分发 VenomRAT：以 `TA558` 为主（2025 年 8 月仿冒投诉网站发送葡语/西语/英语诱饵链接），以及 `TA2541`（2025 年 4 月仿冒航空包机企业向欧美航空业发送指向恶意 JavaScript 的下载链接）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 声称一批货物已送达并附带对应发票附件（`INV0ICE_#TBSBVS0Y3BDSMMX.svg`），或仿冒客户投诉平台与航空包机公司发送业务邮件诱导收件人打开附件或点击外链。

![阶段 1 实景（报告原图）：Proofpoint 统计的 2022 年 10 月至 2025 年 9 月 VenomRAT 邮件钓鱼活动月度波动趋势](../../assets/report_screenshots/p1_perm/www-proofpoint-com-72d572e53e_1fe22ed8.png)

#### 阶段 2：浏览器内打开 SVG 触发走私释放加密压缩包

* **行为序列与强迫交互**：
  1. 受害者双击打开 `.svg` 发票附件后，文件默认由本地浏览器渲染；其中内嵌的 ECMAScript 脚本自动解码隐藏的 Base64 数据并构造 Blob 对象，借 `window.URL.createObjectURL` 在本地静默触发下载同名压缩包 `INV0ICE_#TBSBVS0Y3BDSMMX.zip`。
  2. 在 TA558/TA2541 的链接变体中，点击邮件 URL 则直接下载 JavaScript 脚本文件，执行后派生 PowerShell 拉取并运行远控载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：BatCloak 与 ScrubCrypt 多层混淆加载及终端防线绕过

* **行为序列与强迫交互**：
  1. 解压压缩包后运行内含的 `BatCloak` 混淆批处理脚本；脚本复制并隐藏调用 PowerShell 解释器将伪装于证书段落中的载荷解码落地为 `ScrubCrypt` 脚本（`pointer.cmd`），随即清理中间落地文件掩盖痕迹。
  2. `ScrubCrypt` 在内存中解密并反射加载两套 .NET 组件：其一在规避调试器后依据当前账户权限建立持久化（管理员权限注册登录触发的计划任务 `OneNote 83701`，普通用户写入启动目录 `strt.cmd`），并从嵌入式资源加载 `VenomRAT` 主体；其二（`ScrubBypass`）在内存层面实施 AMSI 与 ETW 绕过以屏蔽终端脚本检测与日志遥测。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：加密 C2 回连、模块化多家族插件下发与资产窃取

* **行为序列与强迫交互**：
  1. `VenomRAT` 采集主机硬件配置、账户名、操作系统、摄像头状态、前台活动窗口标题及终端安全软件名称，借配置证书建立加密 C2 通道并维持保活心跳。
  2. 收到 C2 指令后，主程序将核心插件解析模块 `SendFile.dll` 写入注册表持久化，进而按需下发并执行多套远控与窃密载荷：包括内置键盘记录的 `VenomRAT v6.0.3`、借图片隐写与合法组件代理执行的 `NanoCore`、经 `GuLoader` 与进程镂空注入的 `XWorm` 与 `Remcos`，以及定时巡检多款加密货币钱包（Atomic、Electrum、Ethereum、Exodus、Jaxx、Zcash、Bitcoin-Qt、Dash-Qt、Litecoin-Qt）、`Foxmail` 与 `Telegram Desktop` 并将数据外传至 `markjohnhvncpure[.]duckdns[.]org` 的专项窃密插件。
  3. 2025 年 11 月 13 日，跨国执法行动 Operation Endgame 查封其官方分销域名 `remotesystem[.]in` 与授权域名 `venomlicense[.]com` 并逮捕主嫌，致使 VenomRAT 自 2025 年 9 月后在邮件威胁数据中显著消退。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（报告原图）：2025 年 11 月 Operation Endgame 跨国执法行动查封 VenomRAT 官方分发域名 remotesystem.in 页面](../../assets/report_screenshots/p1_perm/www-proofpoint-com-72d572e53e_26615413.png)

---

### 真实样本静态逆向与代码对抗特征

* **矢量图走私与双层批处理混淆**：利用 `.svg` 容器内嵌脚本与浏览器对象 URL 机制在端侧动态合成 `.zip` 载荷，规避邮件网关附件扫描；后续串联 `BatCloak`（隐藏于 `X509 CRL` 伪装块）与 `ScrubCrypt`（垃圾字符填充、AES-CBC 与 GZIP 双重封装及 `[System.Reflection.Assembly]::Load` 内存加载）实现无落地执行。
* **防线规避与多载具持久化架构**：通过 `ScrubBypass` 修补系统反恶意软件扫描与事件追踪接口；依据权限自适应选择计划任务或启动目录驻留；主后门借注册表缓存 `SendFile.dll`，叠加图片隐写（JPG 标记内嵌编码数据）、`RegAsm` 代理、SmartAssembly 混淆及进程镂空等手法，将单一初始入侵扩展为多远控与加密货币窃密平台。
* **端侧防御要点**：邮件网关应启用内容无害化重构（CDR）并阻断或隔离外部 `.svg` 与脚本附件；终端需限制浏览器自动下载执行压缩包脚本，并通过 EDR 重点监控隐身参数 PowerShell、异常计划任务创建及内存反射加载行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Proofpoint: Security Brief — VenomRAT Is Defanged in Operation Endgame (2025-11)](https://www.proofpoint.com/us/blog/threat-insight/security-brief-venomrat-defanged)
  * [FortiGuard Labs: ScrubCrypt Deploys VenomRAT with an Arsenal of Plugins](https://www.fortinet.com/fr/blog/threat-research/scrubcrypt-deploys-venomrat-with-arsenal-of-plugins)
