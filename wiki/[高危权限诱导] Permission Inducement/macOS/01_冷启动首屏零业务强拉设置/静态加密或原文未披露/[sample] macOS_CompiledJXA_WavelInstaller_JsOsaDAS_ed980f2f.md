# [sample] macOS_CompiledJXA_WavelInstaller_JsOsaDAS_ed980f2f（编译态 JXA 伪装 Wavel 应用安装器：JsOsaDAS 二进制脚本封装逃逸扫描与辅助功能级联扩权）

* **攻击类型**：高危权限诱导 · 编译态 JXA（JavaScript for Automation）假安装器投递、辅助功能权限诱导及级联防撤权
* **活跃时间与地区**：原文未披露具体活跃时间线、地理分布及感染/损失定量指标（样本收录于 MalwareBazaar 公开 macOS 样本库）
* **涉事软件与样本**：
  * **伪装应用名称**：`"Wavel"`（伪装为 macOS 应用程序安装器，原始档案名记为 `jxa_ed980f2fa064.scpt`）
  * **恶意家族**：`JXA-Wavel-Dropper`
  * **载荷形态与封装**：编译态 AppleScript / JXA 脚本容器（`.scpt`，`56,380` 字节，文件头魔数 `4a734f7361444153` 即 `JsOsaDAS`，非 Mach-O、无 DMG/XAR 外层容器）
  * **代码签名与运行时**：无代码签名（`N/A`），由 macOS 系统合法 `osascript` / 脚本编辑器解释执行
  * **高危权限与对抗机制**：诱导授予辅助功能（Accessibility / 设备控制）权限，利用系统自动化接口跨窗操控与继承宿主（终端/脚本编辑器）已授 TCC 权限，并释放持久化任务
  * **SHA-256 哈希**：
    * 主载荷（`.scpt`）：`ed980f2fa0642b1a5ba0bca65f5b3baee8a7b3f5d149bf295aa4ac7a70b92cec`
    * 原始加密归档包（`.zip`）：`1abe987eac9bd060de83ecd774b121cb51ce9d8c0e2979ad2ddc3d5df7fb9c70`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/JXA-Wavel-Dropper_ed980f2fa064_ed980f2fa0642b1a5ba0bca65f5b3baee8a7b3f5d149bf295aa4ac7a70b92cec.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/JXA-Wavel-Dropper_ed980f2fa0642b1a.scpt`（另存解包实体：`诱骗类调研wiki/corpus/samples/unpacked/ed980f2fa0642b1a/ed980f2fa0642b1a5ba0bca65f5b3baee8a7b3f5d149bf295aa4ac7a70b92cec.scpt`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：脚本容器投递与安全扫描规避

* **行为序列与强迫交互**：
  1. 攻击者将恶意安装引导逻辑通过 `osacompile` 编译为 56,380 字节的 `.scpt` 二进制脚本容器（文件头为 `JsOsaDAS`，外层不打包为 Mach-O 可执行文件，也无 DMG/XAR 容器），以 `"Wavel"` macOS 应用安装器名义投放。
  2. 同族 JXA Dropper 常见投递入口为：诱骗用户在终端粘贴 `osascript` 命令执行，或诱导用户双击 `.scpt` 文件调起系统自带「脚本编辑器（Script Editor）」运行。
* **真实诱骗原话 / 界面文案**：本地实样因编译态封装未在自动化字符串提取中输出明文弹窗文案；原旧版档案记录其内部含有 UTF-16 注释标记 `// "Wavel" // Application installer for macOS`（自动化反编译未还原该文本）。

#### 阶段 2：借系统合法运行时免杀与宿主权限继承

* **行为序列与强迫交互**：
  1. 由于载荷为非 Mach-O 的编译态 JXA 容器且采用二进制 `bplist00` 与宽字节存储，面向传统 Mach-O 二进制规则与 ASCII 明文脚本的静态查杀特征被同时规避。
  2. 脚本经系统自带合法程序 `osascript` 或「脚本编辑器」解释执行，借合法宿主身份降低用户戒备，并在执行过程中可继承宿主（终端或脚本编辑器）已获授的 TCC 系统权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：诱导开启辅助功能权限与跨窗防撤权

* **行为序列与强迫交互**：
  1. （同族 JXA Dropper 典型行为链）以完成 `"Wavel"` 安装配置为由，弹出授权引导或跳转至系统偏好设置面板（`x-apple.systempreferences:com.apple.preference.security`），诱导用户在「Security & Privacy → Privacy → Accessibility（辅助功能）」中解锁并勾选允许控制电脑。
  2. 获授辅助功能控制权后，同族脚本利用 `Application('System Events')` 等系统自动化接口实现跨窗口界面操控，并可通过循环重开或遮挡设置面板阻碍用户撤销权限（防撤权），同时可高仿 `com.apple.*` 系统服务命名触发管理员授权弹窗。
* **真实诱骗原话 / 界面文案**：样本内未提取到逐字弹窗原文（`decrypted` 与对话提取结果为空），原档案仅给出同族界面逻辑描述，未记录实际在野弹窗原话。

![阶段 3 实景（同序列真实界面参照）：冒充 `com.apple.audio.driver2` 系统服务弹出管理员密码授权框（`com.apple.audio.driver2 wants to make changes. Enter your password to allow this.`）](../../../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

![阶段 3 实景（同序列真实界面参照）：macOS「Security & Privacy → Privacy → Accessibility」列表中勾选允许高仿系统服务控制电脑（`Allow the apps below to control your computer.`）](../../../../assets/samples/macos/ref_lab_objsee_coldroot_tcc_accessibility.png)

#### 阶段 4：命令执行、二阶段拉取与延迟持久化

* **行为序列与强迫交互**：
  1. （同族行为参考）通过 JXA 的 `doShellScript` 或 `osascript` 调用 shell 下载并释放二阶段恶意载荷。
  2. 写入 `LaunchAgent` / `LaunchDaemon` 实现开机自启与长期驻留，随后在延迟窗口期开展后台窃密或系统控制活动。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **文件格式与魔数实测**：
  * 磁盘实样 `ed980f2fa0642b1a5ba0bca65f5b3baee8a7b3f5d149bf295aa4ac7a70b92cec.scpt` 体积为 `56,380` 字节。
  * 文件头魔数为十六进制 `4a734f7361444153`（ASCII 字符串 `"JsOsaDAS"`，旧档案完整记录为 `JsOsaDAS1.001.00bplist00`），确证为 macOS 编译态 AppleScript / JXA 脚本容器。
  * 容器结构检验显示无 Mach-O 头、无 DMG 及 XAR 外层封装，无代码签名。
* **对抗与静态边界特征**：
  * **编译封装对抗**：脚本经 `osacompile` 编译为二进制 `JsOsaDAS` + `bplist00` 结构（旧档案指出内嵌 UTF-16 宽字节源码与注释 `// "Wavel" // Application installer for macOS`），导致直接面向明文 `.sh` / `.scpt` ASCII 关键字的扫描规则及纯 Mach-O 解析器双双失明。
  * **静态不可见边界**：自动化静态提取未生成可读反编译脚本源码与明文 URL/弹窗字符串，上述阶段 3–4 的 `Application('System Events')`、`doShellScript` 及 `LaunchAgent` 落地链条均标注为同族 JXA Dropper 行为参考，而非从本 `.scpt` 字节流直接反编译所得。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原档案未附外部网页 URL（样本源自 MalwareBazaar 公开 macOS 样本库，归档记录为 `jxa_ed980f2fa064.scpt`）。
* **真实下载样本**：
  * **样本池来源**：MalwareBazaar（`ed980f2fa0642b1a5ba0bca65f5b3baee8a7b3f5d149bf295aa4ac7a70b92cec.zip`，归档密码 `infected`）
  * **主载荷 SHA-256**：`ed980f2fa0642b1a5ba0bca65f5b3baee8a7b3f5d149bf295aa4ac7a70b92cec`
  * **归档包 SHA-256**：`1abe987eac9bd060de83ecd774b121cb51ce9d8c0e2979ad2ddc3d5df7fb9c70`
  * **本地样本总库路径**：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/JXA-Wavel-Dropper_ed980f2fa064_ed980f2fa0642b1a5ba0bca65f5b3baee8a7b3f5d149bf295aa4ac7a70b92cec.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/JXA-Wavel-Dropper_ed980f2fa0642b1a.scpt`
