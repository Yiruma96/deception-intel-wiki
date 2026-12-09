# [事件] 恶意广告仿冒Advanced IP Scanner与Angry IP Scanner官网诱导运维安装远控案

* **攻击类型**：高危权限诱导 · 恶意搜索广告（Malvertising）与 SEO 投毒仿冒运维工具官网投递木马化安装器
* **活跃时间与地区**：2023 年 7 月至 11 月底（Malwarebytes 于 2023 年 7 月 13 日至 8 月 8 日持续追踪 DarkGate 支线；ConnectWise CRU 于 2023 年 11 月底观测到多起 Parcel RAT 入侵并于 12 月 13 日披露） · 面向全球企业 IT 管理员与运维人员
* **涉事软件与样本**：
  * **仿冒运维工具**：`Advanced IP Scanner`、`Angry IP Scanner`。
  * **Parcel RAT（SMOKEDHAM）支线**：归因于前 DarkSide 勒索软件附属团伙 `UNC2465`；仿冒域名 `advenced-ip-scanner[.]com`；木马化 NSIS 安装包 `advanced_ip_scanner_2.5.4594.1.exe`（签名主体 `LLC DIAPROM`）；C2 滥用 Cloudflare Workers（如 `cdn-adv.systems-scanner.workers[.]dev` 等 6 个 `*.workers[.]dev` 域名）；代表性安装包 SHA-256 包括 `797b0fb46ab0dd1f9ff3d9fbfda15b332d7f697258da72d6d112e193c9c0e081`、`5cc1db2d8bdbd7cdb5c07eb57bd14b3008a261e6b63220f2bdc467e006050545` 等 7 个样本。
  * **DarkGate（MehCrypter）支线**：地下论坛开发者 `RastaFarEye` 于 2023 年 6 月以 10 万美元/年、限量 10 名客户对外招租新版；仿冒与跳转域名涵盖 `top[.]advscan[.]com`、`advanced-ips-scanne[.]com`、`a4scan[.]com`、`advanced-ip-scanne[.]com`、`advancedscanner[.]link`、`ipadvancedscanner[.]com`、`ipangry[.]com`；伪造 MSI 安装包包括 `Advanced_IP_Scanner_2.5.4594.1.msi`、`IPAVSCAN_win_vers_1.1.3.msi`、`angry_win_0.47_installer.msi`；C2 IP 为 `80.66.88[.]145`、`107.181.161[.]200`；样本 SHA-256 为 `e5ca3a8732a4645de632d0a6edfaf064bdd34a4824102fbc2b328a974350db8f`、`206042ec2b6bc377296c8b7901ce1a00c393df89e7c4cbbb1b8da1a86a153b67`、`9a7db0204847d26515ed249f9ed577220326f63a724a2e0fb6bb1d8cd33508a3`。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：搜索广告与 SEO 投毒劫持运维检索流量

* **行为序列与强迫交互**：
  1. **DarkGate 支线（2023 年 7–8 月）**：攻击者在 Google 与 Bing 投放指向仿冒 `Advanced IP Scanner` 站点的搜索广告，并同步通过 SEO 投毒使恶意域名（如 `advancedscanner[.]link` 及仿冒 `Angry IP Scanner` 的 `ipangry[.]com`）进入自然搜索结果前列。
  2. **Parcel RAT 支线（2023 年 11 月底）**：前 DarkSide 附属团伙 `UNC2465` 通过恶意搜索广告将检索局域网扫描工具的 IT 运维人员引流至拼写近似的仿冒官网 `advenced-ip-scanner[.]com`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体广告文字（原报告以页面截图呈现）。

#### 阶段 2：环境指纹筛选与伪造官网诱导下载

* **行为序列与强迫交互**：
  1. 多个新注册仿冒站点部署了访客指纹识别与反虚拟机（Anti-VM）过滤逻辑，拦截自动化沙箱与安全分析环境。
  2. 真实运维人员访问仿冒下载站后，点击页面下载按钮获取与正版版本号高度一致的木马化安装程序（NSIS `.exe` 或 `.msi`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面文案。

#### 阶段 3：前台运行正版扫描工具掩护与后台静默检测

* **行为序列与强迫交互**：
  1. 运维人员双击运行安装程序后，程序隐藏恶意安装逻辑并在前台正常启动正版 `Advanced IP Scanner` 或 `Angry IP Scanner` 供用户使用，降低暴露风险。
  2. 后台按支线执行环境核验与解包：Parcel RAT 支线检查互斥文件并验证主机是否已加入企业域（domain-joined），仅在域内主机释放打包组件；DarkGate 支线则在临时目录释放混淆封装的 AutoIt 脚本载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：代理执行、持久化驻留与企业内网远控接管

* **行为序列与强迫交互**：
  1. **Parcel RAT 支线**：安装包利用微软签名的开发工具组件代理执行本地脚本，并在内存中解码加载精简版 .NET 远控木马；其同时部署两套分别指向不同 Cloudflare Workers C2 的即时执行与持久化驻留通道，接受远程信息收集与命令执行，并篡改 MSDTC 服务配置预留潜在的 DLL 劫持能力。
  2. **DarkGate 支线**：通过混淆 AutoIt 运行时启动多用途远控与凭据窃取框架，与远程 C2 建立稳定控制通道以支撑后续横向移动与勒索攻击。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **核心攻击阶段抽象**：本案跨支线集中体现为**初始访问**（恶意广告与 SEO 投毒）、**防御规避**（正版程序前台掩护、可信签名开发工具代理执行与内存解密加载）及**命令与控制**（借助合法云代理或直连 C2 执行远程指令）。
* **Parcel RAT（UNC2465）对抗特征**：木马化 NSIS 包内嵌正版安装器与压缩载荷，仅对域内主机释放；通过滥用 Visual Studio 附带的微软签名组件 `Microsoft.NodejsTools.PressAnyKey.exe` 作为进程启动代理绕过常规父子进程检测，并采用双通道分工设计（一次性初始侦察通道与注册表自启持久化通道连接不同 C2），且精简了旧版的截屏与按键记录调用，聚焦远程指令执行；此外对 MSDTC 服务配置进行修改，疑似为后续 DLL 劫持预留执行面。
* **DarkGate 对抗特征**：采用 MSI 安装器封装加密混淆的 AutoIt 脚本，结合站点侧高级指纹与反虚拟机检查降低落地暴露面。
* **企业防御要点**：严禁在生产及域内终端经由公网搜索引擎下载运维工具，统一收口至企业内部签名软件库；监控安装程序触发的异常可信工具代理进程链与内存脚本加载行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Former DarkSide ransomware affiliate distributing trojanized installers via malvertising - ConnectWise](https://www.connectwise.com/blog/former-darkside-ransomware-affiliate-distributing-trojanized-installers-via-malvertising)
  * [DarkGate reloaded via malvertising and SEO poisoning campaigns - Malwarebytes](https://www.malwarebytes.com/blog/threat-intel/2023/08/darkgate-reloaded-via-malvertising-campaigns)
