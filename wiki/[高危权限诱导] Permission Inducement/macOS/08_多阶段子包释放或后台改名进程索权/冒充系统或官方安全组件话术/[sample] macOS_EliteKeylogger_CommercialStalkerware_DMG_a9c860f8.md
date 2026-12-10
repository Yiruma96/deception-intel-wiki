# [sample] macOS_EliteKeylogger_CommercialStalkerware_DMG_a9c860f8（Elite Keylogger商业键录监控DMG实样：2.59MB安装镜像诱导管理员授权部署全量击键与剪贴板密码窃听）

* **攻击类型**：macOS 商业监控软件滥用与高危权限诱导（Commercial Stalkerware · `LSUIElement=true` 仿系统组件隐身驻留 · 管理员授权与全局输入监听 `Input Monitoring` 诱导）
* **活跃时间与地区**：Objective-See 历史归档样本（原档案未披露具体捕获日期、地域与感染总量）；镜像体积 `2,594,772` 字节（2.59 MB），解压后文件系统体积 `4,540,416` 字节（含 6 个 Mach-O）
* **涉事软件与样本**：交付镜像 `Elite Keylogger.dmg`（内含 `Install Elite Keylogger` 版本 `1.2.019.1`、`bundle_id=Install_Elite_Keylogger`，以及 `Elite Keylogger.app`）；恶意/监控家族 `EliteKeylogger`；伪装后台组件 `com-apple-fonts`（`bundle_name=com.apple.fonts`、`LSUIElement=true`，路径涉及 `Contents/Resources/com[.]apple[.]fonts[.]app`）；持久化路径 `/Library/LaunchAgents/%@.plist`；内嵌框架 `org.vafer.FeedbackReporter`（`FRSystemProfile`）；厂商回连接口 `hxxp://a[.]widestep[.]com/activator/`、`hxxp://a[.]widestep[.]com/changehid/`、`hxxp://a[.]widestep[.]com/recover/`；样本 SHA-256 `a9c860f8d98c19e4d3af774478407f9b65a2f6cf6ab1ab8beadee1374e4b8025`；归档包 SHA-256 `7b27e31834d93d2d99b479ab10c3fa578310706ddf5ec5f4717dcb556209de00`；本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/EliteKeylogger_a9c860f8d98c_Elite Keylogger.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/EliteKeylogger_a9c860f8d98c19e4.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：商业监控安装镜像投递与伪装组件释放

* **行为序列与强迫交互**：
  1. 镜像 `Elite Keylogger.dmg`（2,594,772 字节，静态证实含卷窗口背景图）被下载并挂载后，用户双击启动 `Install Elite Keylogger` 安装器（版本 `1.2.019.1`）。
  2. 安装器内置 `org.vafer.FeedbackReporter`（`FRSystemProfile`）探测宿主机的 CPU、内存与 macOS 系统版本等设备画像，并释放 `com-apple-fonts` 组件（`bundle_name=com.apple.fonts`，配置 `LSUIElement=true`），借苹果系统字体组件名义掩护并隐藏 Dock 栏图标。
* **真实诱骗原话 / 界面文案**：原文未提取到 DMG 卷背景图内的逐字文本。

#### 阶段 2：管理员授权模态框诱导提权

* **行为序列与强迫交互**：
  1. 安装器通过原生 `NSAlert` 模态弹窗能力（`alertWithMessageText:defaultButton:alternateButton:otherButton:informativeTextWithFormat:`）发起授权交互，以部署系统组件或键盘监控组件为由，触发 macOS 管理员授权框诱导用户输入系统账户密码并确认。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 安装器以「需管理员权限安装键盘监控组件」为由请求用户输入系统密码完成确认，界面主按钮引导「安装/继续」并默认勾选「随系统启动」与「隐藏 Dock 图标」（具体提示文案属安装器运行期自定义或同族参考，静态层仅证实 `NSAlert` 模态能力）。

![阶段 2 实景（同行为序列实拍参考）：macOS 系统授权弹窗，以 `com.apple.*` 类系统组件名义请求系统更改并诱导用户输入管理员密码](../../../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

#### 阶段 3：LaunchAgent 持久化与输入监听权限放行

* **行为序列与强迫交互**：
  1. 授权通过后，安装器调用 `NSTask` 执行提权部署，向 `/Library/LaunchAgents/%@.plist` 写入持久化启动项，并将 `Contents/Resources/com[.]apple[.]fonts[.]app` 部署于后台隐身驻留。
  2. 在 macOS 全局键录监控权限序列中，攻击者或安装向导进一步引导用户在「系统设置 → 隐私与安全性 → 输入监听（Input Monitoring）」或辅助功能面板勾选放行目标组件，从而获准跨进程监听全系统键盘输入。
* **真实诱骗原话 / 界面文案**：原文未从二进制静态字符串中提取到引导输入监听授权的逐字文本。

![阶段 3 实景（同行为序列实拍参考）：macOS 系统设置「隐私与安全性 → 输入监听（Input Monitoring）」界面，以红框与箭头引导用户打开下方应用的键盘监听开关](../../../../assets/samples/macos/ref_tcc_macos_settings_input_monitoring.png)

#### 阶段 4：全局击键与剪贴板窃听及厂商接口通信

* **行为序列与强迫交互**：
  1. 基于 `Elite Keylogger` 商业 Stalkerware 同族动态行为特征，获授高敏监听权限并转入无窗口隐身模式后，程序可持续捕获所有应用窗口的键盘击键、密码框输入、剪贴板内容与屏幕快照并本地加密存储。
  2. 样本字符串中包含访问厂商域名 `hxxp://a[.]widestep[.]com/activator/`、`changehid/`、`recover/` 的网络路径，用于激活校验与功能配置交互（注：上述持续击键记录与回传流程为同族商业监控软件已知动态特征，本地镜像静态提取直接证实的为安装器元数据、`com.apple.fonts` 仿冒路径、`LaunchAgents` 模板及厂商 URL）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **DMG 解包与 `Info.plist` 系统马甲配置**：
  * 解压后文件系统共 `4,540,416` 字节，含 6 个 Mach-O 二进制与卷背景图（`has_bg_image=true`）。
  * 安装器与伪装组件 plist 元数据实证：
    * 安装器实体：`bundle_id=Install_Elite_Keylogger`、`bundle_name=Install Elite Keylogger`、`executable=Install Elite Keylogger`（`1.2.019.1`）。
    * 后台马甲：`bundle_id=com-apple-fonts`、`bundle_name=com.apple.fonts`、`LSUIElement=true`（冒充苹果系统字体组件并在图形界面中隐身）。
* **Mach-O 符号表与 ObjC 方法锚点**：
  * 系统画像探测符号：`+[FRSystemProfile discover]`、`_sysctlbyname`。
  * 模态弹窗与子进程执行符号：`_OBJC_CLASS_$_NSAlert`、`alertWithMessageText:defaultButton:alternateButton:otherButton:informativeTextWithFormat:`、`_OBJC_CLASS_$_NSTask`。
* **持久化路径、沙箱探测与网络字符串**：
  * 持久化与伪装路径：`/Library/LaunchAgents/%@.plist`、`Contents/Resources/com[.]apple[.]fonts[.]app`、`com[.]apple[.]fonts`；字符串同时涵盖 base64 编解码与沙箱 entitlement 探测逻辑。
  * 厂商接口 URL：`hxxp://a[.]widestep[.]com/activator/`、`hxxp://a[.]widestep[.]com/changehid/`、`hxxp://a[.]widestep[.]com/recover/`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无外部独立网页报告链接（本篇为基于本地 Objective-See 实样静态提取与同族行为核验的单包独立分析档案）。
* **真实下载样本**：
  * Objective-See 归档样本（`Elite Keylogger.zip` / `Elite Keylogger/Elite Keylogger.dmg`）：SHA-256 `a9c860f8d98c19e4d3af774478407f9b65a2f6cf6ab1ab8beadee1374e4b8025`（归档包 SHA-256 `7b27e31834d93d2d99b479ab10c3fa578310706ddf5ec5f4717dcb556209de00`）
  * 本地 `样本总库_All_Samples` 路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/EliteKeylogger_a9c860f8d98c_Elite Keylogger.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/EliteKeylogger_a9c860f8d98c19e4.dmg`
  * 原本地解包及加密归档路径：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a9c860f8d98c19e4\Elite_Keylogger.dmg`、`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Elite Keylogger.zip`
