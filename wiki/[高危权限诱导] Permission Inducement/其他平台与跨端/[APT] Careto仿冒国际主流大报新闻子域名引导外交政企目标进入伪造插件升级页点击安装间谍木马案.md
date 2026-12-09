# [APT] Careto仿冒国际主流大报新闻子域名引导外交政企目标进入伪造插件升级页点击安装间谍木马案

* **攻击类型**：高危权限诱导（伪造浏览器插件与 `JavaUpdate.jar` 运行安装诱导）、鱼叉式网络钓鱼（Spear-phishing）与浏览器零日/已知沙箱逃逸漏洞定向投递（Targeted Exploit Delivery），属国家级高隐蔽性网络间谍行动（APT）。
* **活跃时间与地区**：部分样本编译时间戳最早可追溯至 2007 年（多数核心模块编译于 2012 年），持续活跃至 2014 年 1 月，2014 年 2 月卡巴斯基公布研究后约 4 小时内攻击者关停全部 C2 服务器（已隐蔽运行至少 5 年以上） · 覆盖全球 31 个国家和地区（西班牙语系为主，同时波及多国政企与外交目标：阿尔及利亚、阿根廷、比利时、玻利维亚、巴西、中国、哥伦比亚、哥斯达黎加、古巴、埃及、法国、德国、直布罗陀、危地马拉、伊朗、伊拉克、利比亚、马来西亚、墨西哥、摩洛哥、挪威、巴基斯坦、波兰、南非、西班牙、瑞士、突尼斯、土耳其、英国、美国、委内瑞拉） · 在部分 C2 与沉洞（Sinkhole）服务器观测到超过 1,000 个受害 IP 地址、380 余名独立受害者（其中摩洛哥 384、巴西 137、英国 109、法国 53、西班牙 51、瑞士 33、利比亚 26、美国 22、伊朗 13 等；因统计仅覆盖部分 C2，实际受害规模可能更高）；卡巴斯基累计沉洞接管约 90 个 C2 域名。
* **涉事软件与样本**：
  * 恶意家族与代号：`Careto` / `"The Mask"`（源自部分模块代码中的西班牙语俚语 `"Careto"`，意为“面具”或“丑脸”；含内部工具标识 `Careto - GetSystemReport v1.0`）
  * 诱骗载体与伪装安装包：高仿西班牙主流大报子版块以及《卫报》（The Guardian）、《华盛顿邮报》（The Washington Post）的新闻子域名；社会工程诱导下载运行的伪装升级包 `JavaUpdate.jar` 及伪造 Chrome 浏览器插件（Chrome browser plugin）
  * 漏洞利用与卡巴斯基检测名：Adobe Flash Player 漏洞 `CVE-2012-0773`（针对 Flash Player 10.3 及 11.2 以前版本，原为 VUPEN 在 2012 年 CanSecWest Pwn2Own 竞赛中首个突破 Chrome 沙箱的漏洞）；针对旧版卡巴斯基安全产品的定制化隐藏漏洞利用；检测名称：`Trojan.Win32/Win64.Careto.*`、`Trojan.OSX.Careto`
  * 跨平台架构与移动端迹象：已实锤 Windows（32/64 位）与 Mac OS X 木马（含 Rootkit 与 Bootkit），攻击服务器路径中发现面向 Linux 的感染模块；C2 调试日志中出现阿根廷受害者 iPad User-Agent（`Mozilla/5.0 (iPad; CPU OS 6_1_3 like Mac OS X) AppleWebKit/536.26 (KHTML, like Gecko) Mobile/10B329`）以及通过 3G 移动网络通信的独特版本标识 `AND1.0.0.0`（摩洛哥亦观测到通过 3G 网络与 C2 通信的设备），提示可能存在 iOS 与 Android 移动端后门。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒国际主流大报新闻子域名发送定向鱼叉邮件

* **行为序列与强迫交互**：
  1. 攻击者筛选政府机构、外交使团与大使馆、能源与油气公司、研究机构、私募股权机构及社会活动人士作为高价值目标，向其投递带有热点新闻或视频链接的鱼叉式钓鱼邮件。
  2. 恶意载荷与漏洞页面并非部署在网站公开索引目录中，而是隐藏于攻击服务器特定子文件夹下，外部仅能通过鱼叉邮件中的直链访问。
  3. 为打消受过安全培训的外交及政企人员的戒心，攻击者在漏洞服务器上专门配置高度仿真的子域名，模拟西班牙各大主流报纸以及《卫报》（The Guardian）、《华盛顿邮报》（The Washington Post）等国际权威媒体的新闻子版块。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者向目标投递内含直链的鱼叉邮件，邮件所指恶意网站使用高度模仿西班牙主流大报以及《卫报》（The Guardian）、《华盛顿邮报》（The Washington Post）子版块的子域名，并将目标引向看似正常的 YouTube 视频或新闻门户主题（`"These sub-domains simulate sub-sections of the main newspapers in Spain plus some international ones like the Guardian and the Washington Post."`）。

#### 阶段 2：系统配置探测、漏洞触发与正常新闻页重定向掩护

* **行为序列与强迫交互**：
  1. 受害者点击鱼叉邮件中的新闻直链后，浏览器进入攻击者控制的定向分流网页。
  2. 恶意站点自动探测访客操作系统与浏览器插件配置，依据目标环境投递多平台漏洞利用载荷（包括针对 Chrome 沙箱与 Flash Player 10.3/11.2 以前版本的 `CVE-2012-0773` 漏洞，以及针对 Mac OS X、Linux 等系统的其他漏洞利用）。
  3. 一旦系统静默感染完成，恶意站点立即将受害者浏览器重定向至鱼叉邮件所引用的真实合法网页（如原本提及的 YouTube 视频或官方新闻门户），使受害者完全察觉不到后台已发生入侵。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：伪造组件升级与浏览器插件安装诱导（漏洞未命中时切换）

* **行为序列与强迫交互**：
  1. 当目标终端配置未命中页面预置的静默漏洞利用（或通过定向社工投递分支）时，网页跳转或弹出组件升级与插件安装引导界面。
  2. 页面诱导目标下载并手动执行名为 `JavaUpdate.jar` 的运行文件，或诱使目标点击确认安装伪造的 Chrome 浏览器插件（Chrome browser plugin），从而绕过自动化防御并手动放行间谍木马执行。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 当采用社会工程向量时，网页界面要求受害者下载并运行名为 `JavaUpdate.jar` 的更新文件，或提示安装指定的 Chrome 浏览器插件（`"Other vectors used include social engineering, asking the user to download and execute a JavaUpdate.jar file or to install a Chrome browser plugin."`）。

#### 阶段 4：Rootkit/Bootkit 深度隐身、全通道监听与高敏文件收割

* **行为序列与强迫交互**：
  1. 植入成功后，Careto 凭借其复杂的 Rootkit、Bootkit 与系统库注入技术实现深度持久化，甚至利用旧版卡巴斯基产品已修补但部分未更新终端仍存留的漏洞实现在杀软监控下的“隐身”。
  2. 木马实时拦截受感染主机的全部 TCP 与 UDP 网络通信，支持按需动态上传插件与配置文件执行任意间谍任务，所有 C2 回传流量均经过加密处理。
  3. 模块按预设扩展名清单系统性窃取受害机构最核心的办公文档、邮件、加密私钥、VPN 配置、SSH 密钥与远程桌面配置（共覆盖 49 种扩展名，含多个疑似对应军方/政府定制加密工具的未知后缀）。在行动暴露并经卡巴斯基公布预览后约 4 小时内，运营方迅速清理日志文件（采用彻底擦除 wiping 而非普通删除）并关闭全网 C2 节点撤离。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（报告原图）：Careto 全球受害分布统计图（覆盖 31 国、1000+ 受害 IP，模块编译横跨 2007–2013 年）](../../assets/report_screenshots/p1_perm/securelist-com-4fa2b94d55_45d60122.png)

---

### 真实样本静态逆向与代码对抗特征

* **Windows 后门逆向字符串与配置机制**：
  * 从卡巴斯基公开的二进制字符串转储截图可见，组件包含标识 `"Careto - GetSystemReport v1.0"`，引用 COM 注册表类标识 `CLSID\{ECD4FC4D-521C-11D0-B792-00A0C90312E1}\InprocServer32`，输出系统探测与配置日志文件 `SystemReport.txt` 与 `SetCfgLog.txt`，并支持区分当前用户与全部用户更新主备 C2 配置字段（`New URL_MAIN=%s`、`New URL_AUX=%s`、`MIN_ATTEMPS_URL_AUX=%d`、`URL_AUX_WAIT=%d days`）及探测 IE 代理状态。
* **漏洞利用链与 Shellcode 隐蔽通信**：
  * `CVE-2012-0773` 漏洞被用于突破 Chrome 浏览器沙箱并完成提权；此外，不同漏洞利用 Shellcode 模块之间采用**基于 HTTP Cookie 的数据传递机制**进行跨模块通信，手法极为罕见。
* **重点窃取的高敏文件扩展名清单（共 49 种）**：
  * `*.AKF`、`*.ASC`、`*.AXX`、`*.CFD`、`*.CFE`、`*.CRT`、`*.DOC`、`*.DOCX`、`*.EML`、`*.ENC`、`*.GMG`、`*.GPG`、`*.HSE`、`*.KEY`、`*.M15`、`*.M2F`、`*.M2O`、`*.M2R`、`*.MLS`、`*.OCFS`、`*.OCU`、`*.ODS`、`*.ODT`、`*.OVPN`、`*.P7C`、`*.P7M`、`*.P7Z`、`*.PAB`、`*.PDF`、`*.PGP`、`*.PKR`、`*.PPK`、`*.PSW`、`*.PXL`、`*.RDP`、`*.RTF`、`*.SDC`、`*.SDW`、`*.SKR`、`*.SSH`、`*.SXC`、`*.SXW`、`*.VSD`、`*.WAB`、`*.WPD`、`*.WPS`、`*.WRD`、`*.XLS`、`*.XLSX`。
* **反检测与高标准运营安全（OPSEC）特征**：
  * 通过向系统动态库注入代码及利用旧版卡巴斯基产品漏洞隐藏自身进程与文件；利用访问控制规则限制非目标 IP 探测攻击路径；运维侧严密监控约 90 个以上 C2 域名，日志清理采用不可恢复的擦除（wiping）而非系统删除。

![逆向实景（报告原图）：Careto 二进制字符串转储，显示 Careto - GetSystemReport v1.0、CLSID 注册表路径及主/备 C2 配置字段](../../assets/report_screenshots/p1_perm/securelist-com-4fa2b94d55_b9ae9cf9.png)

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [The Careto/Mask APT: Frequently Asked Questions - Kaspersky Securelist](https://securelist.com/the-caretomask-apt-frequently-asked-questions/58254)
  * [The Mask: unveiling the world's most sophisticated APT campaign - Kaspersky Official Blog](https://www.kaspersky.com/blog/the-mask-unveiling-the-worlds-most-sophisticated-apt-campaign/3723)
