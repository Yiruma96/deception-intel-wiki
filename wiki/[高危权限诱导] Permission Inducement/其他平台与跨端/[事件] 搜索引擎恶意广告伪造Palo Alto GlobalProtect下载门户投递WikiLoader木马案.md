# [事件] 搜索引擎恶意广告伪造Palo Alto GlobalProtect下载门户投递WikiLoader木马案

* **攻击类型**：恶意搜索广告与搜索引擎投毒（Malvertising / SEO Poisoning）· 伪造企业 VPN 客户端下载门户并借双层白加黑侧加载投递木马加载器（初始访问、防御规避与持久化）
* **活跃时间与地区**：WikiLoader（又称 WailingCrab）租赁型加载器自 2022 年底起活跃；2024 年 6 月活跃、2024 年 9 月由 Palo Alto Networks Unit 42 披露的 GlobalProtect 仿冒波次主要波及美国高等教育与交通运输行业。
* **涉事软件与样本**：伪装目标为 Palo Alto Networks GlobalProtect VPN 客户端（`GlobalProtect64.zip`、`GlobalProtect64.exe`）；代表性仿冒与托管设施包括拼写仿冒域名 `globalprojectvpn[.]com`、`globalprotect[.]securedownload[.]today` 及云端 Git 仓库（Bitbucket）；恶意家族为 WikiLoader（WailingCrab）；样本滥用合法签名股票交易软件（`Thinkorswim.exe`）与微软 Sysinternals 工具（`ADInsight.exe`，伪装为 `license_us_EN.html`）实施双层 DLL 侧加载（`i4jinst.dll`、`version.dll`），并以被入侵 WordPress 站点与公共 MQTT 消息代理（如 `broker.emqx.io`）作为 C2 通道。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：面向企业 VPN 下载需求的搜索赞助广告与 SEO 投毒

* **行为序列与强迫交互**：
  1. 企业员工在 Google 搜索 `"global protect download"` 获取远程办公 VPN 客户端时，命中攻击者通过竞价广告与 SEO 投毒推至前排的仿冒站点条目（如 `globalprojectvpn[.]com`）。
  2. 广告文案混合官方产品名称与企业 IT/网络安全支持术语，诱导受害者点击跳转。
* **真实诱骗原话 / 界面文案**：

> **【Google 恶意赞助搜索广告文案】**
> * `"Global Protect Desktop | It Support Service"`（Global Protect 桌面版 | IT 支持服务）
> * `"Cutting-Edge Cybersecurity Services Now Available. Navigate the Digital Frontier with Confidence. View Services. Read Blog. Request A Quote."`（前沿网络安全服务现已上线。从容驾驭数字前沿。查看服务、阅读博客、获取报价。）

![阶段 1 实景（报告原图）：Google 搜索 global protect download 命中拼写仿冒域名 globalprojectvpn.com 的恶意赞助广告](../../assets/report_screenshots/p1_perm/unit42-paloaltonetworks--a470b224f3_8b9685fe.png)

#### 阶段 2：克隆企业站与高仿 GlobalProtect 门户诱导下载压缩包

* **行为序列与强迫交互**：
  1. 受害者落地至被克隆改造的企业站点或高仿 GlobalProtect 下载门户，页面展示官方软件图标、“免费/企业版”标识及醒目的 Windows 安装按钮。
  2. 点击下载按钮后，页面通过站内跳转从托管在 Bitbucket 或仿冒下载域名上的存储库拉取恶意压缩包 `GlobalProtect64.zip`。
* **真实诱骗原话 / 界面文案**：

> **【仿冒 GlobalProtect 下载页界面文案】**
> * `"GlobalProtect — FREE | Business | Palo Alto Networks"`（GlobalProtect — 免费 | 企业版 | Palo Alto Networks）
> * `"GlobalProtect for Windows Unified Platform connects to a GlobalProtect gateway on a Palo Alto Networks next-generation firewall allowing mobile users to benefit from the protection..."`（Windows 统一平台版 GlobalProtect 可连接至 Palo Alto Networks 下一代防火墙上的 GlobalProtect 网关，为移动用户提供安全防护……）
> * `"Install on Windows"`（在 Windows 上安装）

![阶段 2 实景（报告原图）：仿冒 GlobalProtect 下载落地页，诱导点击 Install on Windows 拉取托管于 Bitbucket 的恶意压缩包](../../assets/report_screenshots/p1_perm/unit42-paloaltonetworks--a470b224f3_b5fe4950.png)

#### 阶段 3：隐藏文件压缩包诱导双击与伪造缺失 DLL 报错掩护

* **行为序列与强迫交互**：
  1. 受害者解压 `GlobalProtect64.zip` 后，目录内超过 400 个配套文件与载荷均被设置为隐藏属性，文件管理器默认仅显示唯一可见的 `GlobalProtect64.exe`，引导用户直接双击运行。
  2. 由于伪装程序并非真正的 VPN 安装包，在后台完成初始注入感染后，样本主动向桌面弹出伪造的系统组件缺失错误框，令受害者误以为安装环境缺失运行库而放弃深究。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（伪造桌面报错弹窗）】**
> * 感染完成后弹出假系统错误提示，声称程序无法启动，原因是系统缺失 `"msvcr140.dll"` 文件，并建议用户重新安装以解决问题。

#### 阶段 4：双层白加黑侧加载、进程注入与 MQTT 隐蔽 C2 驻留

* **行为序列与强迫交互**：
  1. 双击 `GlobalProtect64.exe`（实为重命名的合法签名交易软件）后，程序静默侧加载隐藏目录中的 `i4jinst.dll`，读取并解密伪装为证书文件（`certificate.pem`）的多阶段载荷，进而篡改已加载系统动态库内存并将代码注入 `explorer.exe`。
  2. 注入至 `explorer.exe` 的载荷联系被入侵的合法 WordPress 站点获取 WikiLoader 后门组件及解密信息。
  3. 后门在 `ProgramData` 下创建随机命名的驻留目录，将隐藏在包内的合法签名工具 `ADInsight.exe`（原伪装为 `license_us_EN.html`）重命名落盘，并配合后门 DLL（`version.dll`）、加密 `.pem` 载荷及计划任务建立持久化，最终通过公共 MQTT 物联网消息代理接收远程控制指令。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（报告原图）：Unit 42 绘制的 GlobalProtect 仿冒诱饵至 WikiLoader 双层侧加载与 MQTT C2 完整攻击流程图](../../assets/report_screenshots/p1_perm/unit42-paloaltonetworks--a470b224f3_949afc44.png)

---

### 真实样本静态逆向与代码对抗特征

* **多层文件伪装与双阶段 DLL 侧加载**：初始载体滥用安全软件名称以规避基于文件名的白名单策略，并将 400 余个辅助文件设为隐藏；两阶段执行先后借用合法签名第三方客户端与微软 Sysinternals 工具完成侧加载，其中二阶段可执行文件在释放前伪装为 `.html` 许可文档。
* **环境绑定解密与反分析校验**：驻留阶段的加密后门借助 Windows `CryptUnprotectData` 接口并将所在随机目录名作为解密密钥，防止样本脱离原路径独立分析；同时采用类似早期 Emotet 风格的 32 位哈希算法比对本机运行进程，检出虚拟化或分析环境即主动退出。
* **隐蔽多协议基础设施**：混合利用云端 Git 托管分发、被入侵 WordPress 插件站点下发密钥，以及基于公共 MQTT 事件队列协议承载核心 C2 通信，有效混入常规网络流量。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Spoofed GlobalProtect Used to Deliver Unique WikiLoader Variant - Unit 42](https://unit42.paloaltonetworks.com/global-protect-vpn-spoof-distributes-wikiloader)
