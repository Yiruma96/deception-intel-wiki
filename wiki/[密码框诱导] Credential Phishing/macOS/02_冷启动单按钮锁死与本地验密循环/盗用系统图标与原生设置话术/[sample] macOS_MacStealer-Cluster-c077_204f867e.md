# [sample] macOS MacStealer-Cluster-c077 伪装 UNetbootin 循环调用 osascript 假密码框窃密样本（204f867e）

* **攻击类型**：密码框诱导（Credential Phishing）· 前台正常工具界面掩护 + 后台循环调用 `osascript` 假密码框
* **活跃时间与地区**：原文及样本归档未披露具体活跃时间与地理分布（来自 MalwareBazaar 公开恶意样本库）
* **涉事软件与样本**：
  * **恶意家族**：`MacStealer-Cluster-c077`
  * **伪装应用与内层样本**：伪装 `UNetbootin`（Universal Netboot Installer）；内层载荷 `204f867e9b2604a5ba8818b7d7f4be83d08fa0c3eb0c22e51c39fc5526bd1aed.dmg`（文件大小 `8,554,389` 字节）
  * **SHA-256**：`204f867e9b2604a5ba8818b7d7f4be83d08fa0c3eb0c22e51c39fc5526bd1aed`
  * **攻击面与触发组件**：macOS 桌面端 DMG 安装映像、原生 Cocoa 掩护窗口（`UNetbootin`）、后台循环调用 `osascript` 弹出模态密码框
  * **样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/MacStealer-Cluster-c077_204f867e9b26_204f867e9b2604a5ba8818b7d7f4be83d08fa0c3eb0c22e51c39fc5526bd1aed.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/MacStealer-Cluster-c077_204f867e9b2604a5.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与投递

* **行为序列与强迫交互**：
  1. 攻击者将窃密载荷与开源装机工具 `UNetbootin` 捆绑封装为 `.dmg` 镜像（`204f867e9b2604a5ba8818b7d7f4be83d08fa0c3eb0c22e51c39fc5526bd1aed.dmg`），面向寻找系统启动盘制作工具或更新包的 macOS 用户投递。
  2. 受害者下载镜像文件并在本机挂载运行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导启动与前台正常软件掩护

* **行为序列与强迫交互**：
  1. 受害者双击运行挂载后的镜像内应用，界面立即弹出正常的原生 Cocoa `UNetbootin` 图形窗口及其提示弹窗，制造“工具已正常启动”的假象以降低受害者戒心。
  2. 在 `macOS Sequoia 15.4.1` 虚拟机实跑取证中可见，前台显示 `UNetbootin` 主窗口（Diskimage 栏可见 `.../Contents/MacOS/unetbootin &` 启动命令行痕迹）及常规 USB 检测提示框；与此同时，后台线程持续循环执行 `osascript` 调用命令（终端侧不断记录连续的 `osascript` 调用回显），试图连续拉起伪造密码框。
* **真实诱骗原话 / 界面文案**：

> **【前台掩护应用界面文案（源自本样本虚拟机实跑截图）】**
> * 窗口标题：`"UNetbootin"`
> * 主界面文本：`"Welcome to UNetbootin, the Universal Netboot Installer. Usage:"`（欢迎使用通用网络启动安装器 UNetbootin。用法：）
> * 提示弹窗文本：`"No USB flash drives were found. If you have already inserted a USB drive, try reformatting it as FAT32."`（未检测到 USB 闪存盘。如果您已插入 USB 驱动器，请尝试将其重新格式化为 FAT32。）
> * 按钮：`"OK"`（好）

![阶段 2 实景（本机实拍 · macOS Sequoia 15.4.1 虚拟机实跑取证，SHA-256 前缀 204f867e9b26）：挂载运行样本 DMG 后弹出原生 Cocoa UNetbootin 图形窗口与提示框，左侧终端实时显示后台连续循环调用 osascript 索密](../../../../assets/samples/macos/204f867e9b26_live_macos_vm.png)

#### 阶段 3：端内强迫交互与假密码框凭据诱导

* **行为序列与强迫交互**：
  1. 后台循环调用的脚本或宿主进程向用户桌面抛出高仿 `System Preferences` 或应用更新助手的模态密码输入框（控件树文本完整可读，但宿主并非系统认证组件）。
  2. 弹窗通过单按钮无退路设计（仅保留单一 `OK` / `Continue` 按钮，无 `Cancel` 按钮）阻断取消路径，并结合循环重弹机制在超时或输入错误口令时原位重新弹出，持续施压直至受害者输入真实登录密码。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 弹窗标题冒充 `System Preferences` / 应用更新助手，提示用户输入 macOS 登录密码以继续。
>
> **【同序列参考弹窗界面文案（源自本机实测参照截图）】**
> * 提示语：`"System Preferences wants to make changes."` / `"Type your password to allow this."`（系统偏好设置想要进行更改。键入您的密码以允许此操作。）
> * 输入框占位符与按钮：`"Password"` / `"OK"`（密码 / 好，无取消按钮）

![阶段 3 实景（本机实拍 · 同行为序列真实参照）：无取消退路的单按钮 System Preferences 假密码框，显示橙色挂锁图标、System Preferences wants to make changes. Type your password to allow this. 提示语与单一 OK 按钮](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 4：口令校验与凭据收割

* **行为序列与强迫交互**：
  1. 受害者将弹窗误认为系统或 `UNetbootin` 所需的正常提权验证，在单按钮模态框中输入本机登录口令并点击确认。
  2. 恶意载荷捕获用户口令并完成后续钥匙串及敏感数据访问。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **动态行为与双层掩护特征**：在 `macOS Sequoia 15.4.1` 虚拟机实测中，样本启动后会拉起真实/仿制的 `UNetbootin` 原生 Cocoa 界面（含 `...pp/Contents/MacOS/unetbootin &` 参数特征）作为前台视觉掩护，并在后台高频循环触发 `sh` 调用 `osascript`（在测试环境中表现为终端连续输出 `sh: osascript: command not found` 死循环），印证其通过后台无退路循环调用系统脚本引擎弹窗索密的对抗机制。
* **容器与静态对抗特征**：内层 `.dmg` 载荷大小 `8,554,389` 字节，弹窗字符串经编译期加密或封装于 UDIF 压缩块内，静态扫描未直接暴露明文弹窗句子，须依赖运行期行为监控与控件树解析检出。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇为本地 MalwareBazaar 实样独立分析档案）。
* **真实下载样本**：
  * 家族归类：`MacStealer-Cluster-c077`（MalwareBazaar 来源样本）
  * 完整 SHA-256：`204f867e9b2604a5ba8818b7d7f4be83d08fa0c3eb0c22e51c39fc5526bd1aed`
  * 样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/MacStealer-Cluster-c077_204f867e9b26_204f867e9b2604a5ba8818b7d7f4be83d08fa0c3eb0c22e51c39fc5526bd1aed.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/MacStealer-Cluster-c077_204f867e9b2604a5.dmg`
  * 本地核验落盘路径：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\extra_204f867e9b2604a5\204f867e9b2604a5ba8818b7d7f4be83d08fa0c3eb0c22e51c39fc5526bd1aed.dmg`（归档 `c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\204f867e9b2604a5ba8818b7d7f4be83d08fa0c3eb0c22e51c39fc5526bd1aed.zip`）
* （本篇为本地归档 MalwareBazaar 单包实样分析，原旧档案未附带外部权威网页报告 URL）
* 样本归档来源：MalwareBazaar（本地已核验原始归档与内层载荷）
