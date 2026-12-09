# [事件] macOS RustyPages恶意软件窃取剪贴板与目标应用窗口数据（Iru）

* **攻击类型**：多阶段恶意软件投递、安全工具对抗与剪贴板/窗口数据窃取
* **活跃时间与地区**：2025-08-13 由 Iru（原 Kandji）研究人员在 VirusTotal 捕获首个可疑样本并关联 6 个 Mach-O 文件，2025-08-19 公开第一阶段报告 · 面向 macOS 终端 · 定量指标：报告撰写时所分析释放器在 VirusTotal 检出率为 0，多数关联加载器亦未检出，二阶段下载域在发现时已失效
* **涉事软件与样本**：恶意家族 `RustyPages`（Rust 编译 Ad-hoc 签名释放器与二阶段加载器）；释放器标识 `dropper-6e82280a9b4b5544`（`nvh82ks.pyd`），二阶段隐藏路径 `/Users/Shared/.updeventsd`，仿冒持久化项 `~/Library/LaunchAgents/com.apple.updevents.plist`（Label `com.apple.updeventsd`）；SHA-256 哈希：释放器 `e98756472404aeef70ba4d403339962989d9ed733fa0f6a23bdf4c2900d7e877` 与 `7ab47b7b14f4d6848b9f4d410d1315ccc68e9a6714d94a2e870b6ba77d28e828`，关联加载器（`1.0.5`/`1.0.4`/`1.0.2`）`5cee6368c6a9922a81a03831979947db8e5365986b4ad725c552ab6018a083b3`、`204bae0402d68b89e729144fd92950f8c832d029320b50b030eacb81c0b8b3ea`、`d2c48f4fa4b0285889ef6c7667e12a1c0eda1393632ef2eac67b32777bf096f7`、`f4c41111960771e0d7558ec2453b76ba9c422fcb9408e09a8de1fd611c272846`；网络指标：`hxxps://p92nd.pages.dev/lsjnc8t.avif2`（已停用）、`hxxp://103.245.231.111:44974/`、`hxxp://93.115.172.151:45259/`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：一阶段释放器落地与启动

* **行为序列与强迫交互**：
  1. 受害 macOS 主机运行 Ad-hoc 签名的 Rust 编译释放器二进制文件。
  2. 样本在公开初期于主流多引擎检出率为零，降低了传统静态查杀的拦截概率。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术及初始诱饵渠道。

#### 阶段 2：规避终端安全监控工具

* **行为序列与强迫交互**：
  1. 释放器在内部例程中排查目标主机是否运行知名 macOS 开源安全监控工具（Objective-See 出品的 LuLu、KnockKnock 与 BlockBlock）。
  2. 若检测到上述防护进程处于活动状态，样本尝试终止对应进程以规避网络外连与持久化监控。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：静默部署二阶段载荷与抑制系统通知

* **行为序列与强迫交互**：
  1. 释放器从远端 Pages 托管地址拉取伪装为图像文件后缀的二阶段载荷，并以隐藏文件形式写入公共共享目录（`/Users/Shared/.updeventsd`），随后清除扩展属性并调整执行权限。
  2. 样本部署仿冒系统服务命名的用户级 LaunchAgent 持久化项，并在安装持久化前后尝试挂起系统通知守护进程（`NotificationCenter` 与 `usernotificationsd`），借此屏蔽 macOS 关于新增后台登录项的系统弹窗提醒。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：剪贴板窃取、目标窗口定位与链上通信

* **行为序列与强迫交互**：
  1. 根据 Iru 第一阶段报告披露的后续载荷特征，二阶段加载器 `updeventsd` 运行后重点执行剪贴板（Pasteboard）内容读取与解析，并结合目标应用窗口定向识别机制收割敏感交互数据。
  2. 二阶段组件具备与 Solana 区块链交互的能力以支撑其通信架构。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Rust 编译与签名特征**：一阶段释放器为 Rust 编写的 Ad-hoc 签名 Mach-O 文件，其二进制标识符保留 `dropper` 字样；静态字符串采用非空字符结尾布局，需结合代码交叉引用定位核心行为逻辑。
* **防御规避与通知静音手法**：核心逻辑（`sub_1000029f0` 及关联函数）集中实现安全工具检测干扰与通知服务挂起两类对抗技术，在落地隐藏载荷和注册 LaunchAgent 期间压制用户侧可见提示。
* **伪装持久化与排查线索**：持久化配置采用仿冒苹果命名规范（服务标签 `com.apple.updeventsd`，但 plist 文件名 `com.apple.updevents.plist` 省略末尾字母 `d`）；防御侧可通过监控共享目录隐藏可执行文件、非公证 Rust 二进制操作通知服务以及异常 LaunchAgent 创建进行检测阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Iru (2025-08-19) — Threat Detected: RustyPages Malware (Part I)](https://www.iru.com/blog/rustypages-malware-part-i)
* 本地真实样本总库归档（SHA-256 `d2c48f4fa4b0285889ef6c7667e12a1c0eda1393632ef2eac67b32777bf096f7`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/RustyPages_d2c48f4fa4b0285889ef6c7667e12a1c0eda1393632ef2eac67b32777bf096f7.zip`；静态特征：gatekeeper_xattr_strip
* 本地真实样本总库归档（SHA-256 `e98756472404aeef70ba4d403339962989d9ed733fa0f6a23bdf4c2900d7e877`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/RustyPages_e98756472404aeef70ba4d403339962989d9ed733fa0f6a23bdf4c2900d7e877.zip`；静态特征：gatekeeper_xattr_strip
* 本地真实样本总库归档（SHA-256 `f4c41111960771e0d7558ec2453b76ba9c422fcb9408e09a8de1fd611c272846`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/RustyPages_f4c41111960771e0d7558ec2453b76ba9c422fcb9408e09a8de1fd611c272846.zip`；静态特征：gatekeeper_xattr_strip
