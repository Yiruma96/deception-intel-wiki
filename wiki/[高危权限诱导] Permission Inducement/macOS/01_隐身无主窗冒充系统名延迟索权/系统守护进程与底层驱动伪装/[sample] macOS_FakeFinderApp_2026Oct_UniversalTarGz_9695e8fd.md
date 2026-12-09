# [sample] macOS_FakeFinderApp_2026Oct_UniversalTarGz_9695e8fd（2026-10-27 仿冒访达Finder.app双架构归档实样sample.tar.gz：1.26MB跨架构伪装系统核心文件管理器）

* **攻击类型**：macOS 系统核心组件身份仿冒（Fake `Finder.app` System Masquerade · `.tar.gz` 非 DMG 归档规避投递 · 隐身潜伏与高敏 TCC 权限突袭）
* **活跃时间与地区**：2026-10-27 首次捕获 · MalwareBazaar 捕获（具体地域与感染总量未披露）；归档体积 `1,260,617` 字节（1.26 MB）
* **涉事软件与样本**：伪装目标 `Finder.app`（苹果 macOS 原生核心文件管理器，正版仅驻留于受 SIP 保护的 `/System/Library/CoreServices/Finder.app`）；交付文件名 `sample.tar.gz`（内含 AppleDouble 文件 `._sample.bin` 与主载荷 `sample.bin`）；恶意家族 `FakeFinder-macOS`（MalwareBazaar 标签 `Finder.app, gz, macOS, Universal`）；样本 SHA-256 `9695e8fdcbdc1b308d7f47d223144c706dfdf69186d617168f497f8fec11bf8f`；归档包 SHA-256 `a0ed3f0a9d8de68dc526a95bafb89b37d9577214ec122b27c6c1a299a4108dff`；本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/FakeFinder-macOS_9695e8fdcbdc_9695e8fdcbdc1b308d7f47d223144c706dfdf69186d617168f497f8fec11bf8f.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/FakeFinder-macOS_9695e8fdcbdc1b30.gz`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：`.tar.gz` 归档投递与核心系统文件管理器仿冒

* **行为序列与强迫交互**：
  1. 2026-10-27 捕获的样本刻意避开安全规则重点监控的 `.dmg` 与 `.pkg` 容器格式，改用 `.tar.gz` 压缩归档（`sample.tar.gz`，1,260,617 字节）投递伪装为 `Finder.app` 的 Universal 双架构载荷。
  2. 压缩归档内封装了 AppleDouble 资源派生文件 `._sample.bin` 与主载荷 `sample.bin`，用于在 macOS 解压后保留伪造的「访达（Finder）」应用扩展属性与笑脸系统图标外观，诱导受害者误认为是系统核心文件管理器或更新修复组件而双击运行。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 借「Finder 系统组件更新/修复」等名义投放归档，以访达标志性「笑脸」图标与 `Finder` 命名混充苹果原生文件管理器（本压缩样本静态未直出明文 UI 文案，具体界面提示依赖运行期动态确认）。

#### 阶段 2：无窗口潜伏与冒充系统服务弹出管理员授权框

* **行为序列与强迫交互**：
  1. 载荷解压部署后，试图在应用程序列表、Dock 栏及系统权限提示框中冒充原生访达进程。
  2. 参照同序列「系统马甲/隐身延迟突袭」攻击模式，此类载荷常以隐藏主窗口和 Dock 图标的方式静默潜伏，待用户操作或延迟触发时机成熟后，冒充 `com.apple.*` 等系统服务名弹出系统变更授权框，诱骗用户输入管理员密码。
* **真实诱骗原话 / 界面文案**：原文未从 `.gz` 静态容器内提取到逐字弹窗文本。

![阶段 2 实景（同行为序列实拍参考）：macOS 系统授权弹窗，冒充 `com.apple.audio.driver2` 等系统服务请求更改并诱骗用户输入管理员密码](../../../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

#### 阶段 3：混充系统身份骗取辅助功能及磁盘访问权限

* **行为序列与强迫交互**：
  1. 在获取到执行或管理员授权后，伪造的 `Finder` 进程利用其极具迷惑性的系统核心应用名称，企图诱导用户在「系统设置 → 隐私与安全性」中授予辅助功能（`Accessibility`）控制电脑权限或完全磁盘访问权限，以便合法化其对用户目录的监听与跨应用操控能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 3 实景（同行为序列实拍参考）：macOS 系统设置 Security & Privacy 的 Privacy 页 Accessibility 列表，展示仿系统命名进程获勾选允许控制电脑](../../../../assets/samples/macos/ref_lab_objsee_coldroot_tcc_accessibility.png)

#### 阶段 4：长期驻留与用户排查规避（同族行为特征）

* **行为序列与强迫交互**：
  1. 参照系统马甲类恶意样本的动态运行模式，伪 `Finder` 组件在完成高敏 TCC 权限获取后常结合持久化机制后台驻留，借助系统进程名掩护规避用户在活动监视器与隐私权限列表中的人工排查（具体窃密与网络外传细节受限于当前压缩容器静态黑盒边界，需动态沙箱进一步捕获）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **非 DMG 容器与 AppleDouble 元数据结构**：
  * 本地落盘文件为 `1,260,617` 字节 gzip 压缩流（文件头魔数 `1f 8b 08 00`），避免直接暴露 `.dmg` 挂载特征。
  * tar 归档解包成员仅包含 `._sample.bin` 与 `sample.bin` 两个条目，利用 AppleDouble 伴生文件携带 macOS 扩展属性（如自定义系统图标/Finder 标识）。
* **静态可见性边界与核心系统路径矛盾**：
  * 本地静态解析止步于 gzip/tar 容器元数据，未在静态流中直接产出可读 `Info.plist`、Mach-O 符号表、签名证书或明文 URL（属静态编译/打包黑盒边界）。
  * 从架构规则层面，macOS 原生 `Finder.app` 受系统完整性保护（SIP）严格绑定于 `/System/Library/CoreServices/Finder.app` 且持有 Apple 原生系统签名，任何经外部压缩包投递并解压于下载或用户目录的 `Finder.app` 均构成明确的身份仿冒特征。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无外部独立网页报告链接（本篇为基于本地 MalwareBazaar 实样归档取证的单包独立分析档案）。
* **真实下载样本**：
  * MalwareBazaar 归档样本（标签 `Finder.app, gz, macOS, Universal`，原始交付文件名 `sample.tar.gz`）：SHA-256 `9695e8fdcbdc1b308d7f47d223144c706dfdf69186d617168f497f8fec11bf8f`（归档包 SHA-256 `a0ed3f0a9d8de68dc526a95bafb89b37d9577214ec122b27c6c1a299a4108dff`）
  * 本地 `样本总库_All_Samples` 路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/FakeFinder-macOS_9695e8fdcbdc_9695e8fdcbdc1b308d7f47d223144c706dfdf69186d617168f497f8fec11bf8f.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/FakeFinder-macOS_9695e8fdcbdc1b30.gz`
  * 原本地解包及加密归档路径：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9695e8fdcbdc1b30\9695e8fdcbdc1b308d7f47d223144c706dfdf69186d617168f497f8fec11bf8f.gz`、`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\9695e8fdcbdc1b308d7f47d223144c706dfdf69186d617168f497f8fec11bf8f.zip`
