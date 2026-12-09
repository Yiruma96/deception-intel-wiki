# [sample] macOS_FakeSafari652_2024Dec_10MBBrowserUpdateDMG_748581bf（2024-12-17 仿苹果原生Safari浏览器更新Safari_6.52.dmg：10.7MB无公证DMG违背Safari仅随系统更新铁律）

* **攻击类型**：macOS 侧载安装绕过（Gatekeeper 社工绕过）与仿冒苹果原生应用更新（Fake `Safari` Update DMG · Wails/WKWebView 全屏伪装外壳）
* **活跃时间与地区**：2024-12-17 首次捕获 · MalwareBazaar 捕获（具体地域与感染量未披露）；原始 DMG 体积 `10,695,965` 字节（10.70 MB），解包文件系统体积 `24,851,456` 字节（含 3 个 Mach-O，部分解包记录见 `32,806,912` 字节，含 x86_64 与 arm64 双架构）
* **涉事软件与样本**：伪装更新包 `Safari_6.52.dmg`（仿冒苹果 `Safari` 浏览器更新；苹果官方仅随 macOS 系统更新分发 Safari，从未提供独立 `.dmg` 更新包，且 2024 年底 Safari 已迭代至 v18 而非 `6.52`）；恶意家族 `FakeSafari-DMG`（MalwareBazaar 标签 `dmg`）；内层组件为基于 Wails（Go + `WKWebView`）构建的双架构未签名 Mach-O（`code_sig.signed=false`，`signing_id`、证书链与 `entitlements` 均为空），包含 ObjC 类 `WailsAlert`，链接 `AppKit`、`Cocoa`、`Foundation`、`WebKit`、`Security`、`CoreGraphics`、`UniformTypeIdentifiers`；样本 SHA-256 `748581bf2586b76e9cbe550678dcbebde4ec56d1d9fa6bb8c3877878bc8a8fc2`；归档包 SHA-256 `149a344e3004c1d36f5031d95de32ae06034b0769832800eb085641cd02b2b27`；本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/FakeSafari-DMG_748581bf2586_748581bf2586b76e9cbe550678dcbebde4ec56d1d9fa6bb8c3877878bc8a8fc2.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/FakeSafari-DMG_748581bf2586b76e.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪造 Safari 独立更新镜像投递与挂载诱导

* **行为序列与强迫交互**：
  1. 2024-12-17 捕获的 `Safari_6.52.dmg` 以 `10,695,965` 字节的逼真体量冒充苹果 Safari 浏览器更新程序，利用部分 Mac 用户不熟悉「Safari 仅随系统软件更新推送、无官方独立 DMG 安装器」的机制盲区实施诱骗。
  2. 受害者挂载该镜像后，DMG 窗口显示高仿苹果官方宣传视觉风格的自定义背景图，展示 Safari 性能与续航对比宣传语，并在画面左右两侧以图标箭头明确给出两步右键打开指引。
* **真实诱骗原话 / 界面文案**：

> **【本样本 DMG 内嵌诱导背景图原话】**
> * `"Safari — Blazing fast. Incredibly private."`（Safari——疾速流畅，极致隐私。）
> * `"STEP 1 Right Click"`（步骤 1 右键点击）
> * `"STEP 2 Click “Open”"`（步骤 2 点击“打开”）
> * 底部宣传对比文案：`"Up to 4 hours more streaming videos compared with Chrome³"`（与 Chrome 相比流媒体视频播放续航最多多出 4 小时³）、`"Up to 18 hours of video streaming³"`（流媒体视频播放续航最长可达 18 小时³）
>
> **【原文转述话术】**
> * 假 Safari 更新 DMG 家族常在下载页及后续界面配合「Safari 更新可用」「正在下载 Safari 6.52…」等更新诱导话术与「更新/安装」按钮。

![阶段 1 实景（本机实拍/样本实提）：提取自本样本（SHA-256 前缀 `748581bf2586`）的 DMG 背景图，高仿苹果 Safari 宣传样式并标注 STEP 1 Right Click 与 STEP 2 Click “Open”](../../assets/samples/macos/748581bf2586_dmg_background.png)

#### 阶段 2：Gatekeeper 拦截与「仍要打开」防线拆解

* **行为序列与强迫交互**：
  1. 镜像内双架构 Mach-O 可执行文件完全无签名与公证信息（`code_sig.signed=false`、`certs=[]`），首次双击运行会触发 macOS Gatekeeper「无法验证开发者」拦截。
  2. 用户按背景图指示右键点击应用并选择「Open」，或前往「系统设置 → 隐私与安全性」点击「仍要打开（Open Anyway）」，人工拆解 Gatekeeper 侧载防线。
* **真实诱骗原话 / 界面文案**：原文未在本阶段新增其他诱骗文本。

![阶段 2 实景（同行为序列实拍参考）：macOS 系统设置「隐私与安全性」面板，展示应用被阻止提示及用于人工绕过放行的「Open Anyway（仍要打开）」按钮](../../assets/samples/macos/ref_official_apple_privacy_security_pane.png)

#### 阶段 3：Wails/WKWebView 全屏伪装外壳启动与权限/密码框诱导

* **行为序列与强迫交互**：
  1. 人工放行后，载荷运行内置的 Wails（Go + `WKWebView`）外壳程序。从 ObjC 方法表证实，该外壳具备调用 `WKWebView` 渲染仿 Safari 更新/下载页，并借助 `startFullscreen`、`HideApplication`、`HideMouse` 全屏覆盖伪装与隐藏宿主应用的能力，同时可通过 `WailsAlert` 与 `MessageDialog` 弹出原生模态对话框。
  2. 在同序列诱导链中，伪装更新程序会进一步弹出系统变更授权框或仿原生系统密码框，以完成更新配置或组件安装为由诱导用户输入系统密码。
* **真实诱骗原话 / 界面文案**：原文未从该二进制明文字符串中提取到运行期具体弹窗逐字文本（弹窗与全屏隐藏能力由 ObjC 方法表静态证实）。

![阶段 3 实景（同行为序列实拍参考）：macOS 系统授权弹窗，伪装为 `com.apple.*` 系统组件请求更改并要求用户输入密码允许此操作](../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

#### 阶段 4：钥匙串与浏览器敏感数据窃取（同族动态行为参考）

* **行为序列与强迫交互**：
  1. 静态导入框架显示该二进制链接了 `Security.framework`（涉及钥匙串与安全接口）与 `WebKit.framework`，但明文字符串中未提取到具体 C2 URL 或窃密指令串。
  2. 结合 `FakeSafari` 假更新 DMG 家族常见在野行为，此类载荷最终常用于投递 AMOS（Atomic macOS Stealer）类窃密木马，读取真实 Safari 的 `Cookies.binarycookies`、浏览历史、系统钥匙串与加密钱包文件并回传远端服务器。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **DMG 容器解包特征**：
  * 磁盘原始镜像大小 `10,695,965` 字节（以 zlib 流魔数 `78da` 起头，解包块类型包括 `0x2`/`0x80000005`/`0xffffffff`），包含自定义背景图（`has_bg_image=true`）及 3 个 Mach-O 文件，`plists`、`scripts`、`urls` 与 `certs` 均为空数组。
* **双架构 Mach-O 签名与框架导入**：
  * x86_64 与 arm64 双架构均无代码签名（`code_sig.signed=false`，`signing_id`、证书链与 `entitlements` 均为空）。
  * arm64 Mach-O 链接系统框架包括：`AppKit`、`Cocoa`、`Foundation`、`WebKit`、`Security`（含 `/System/Library/Frameworks/Security[.]framework/Versions/A/Security` 引用）、`CoreGraphics` 与 `UniformTypeIdentifiers`。
* **Wails/WKWebView ObjC 对抗类与方法（arm64 实测）**：
  * ObjC 类：`WailsAlert`
  * 核心方法：`MessageDialog:::::::::::`、`OpenFileDialog:::::::::::`、`SaveFileDialog:::::::`、`startFullscreen`、`HideApplication`、`HideMouse`、`setHideOnClose:`、`singleInstanceLockEnabled`（实现原生模态弹窗、文件选择、全屏伪装遮蔽、隐藏宿主与单实例驻留）。
  * 符号表规模：x86_64 与 arm64 符号数分别为 `401` 与 `402`，镜像内字符串主要为 Go 运行时类型元数据片段。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无外部独立网页报告链接（本篇为基于本地 MalwareBazaar 实样静态取证与同族情报关联的单包独立分析档案）。
* **真实下载样本**：
  * MalwareBazaar 归档样本（标签 `dmg`，原始交付文件名 `Safari_6.52.dmg`）：SHA-256 `748581bf2586b76e9cbe550678dcbebde4ec56d1d9fa6bb8c3877878bc8a8fc2`（归档包 SHA-256 `149a344e3004c1d36f5031d95de32ae06034b0769832800eb085641cd02b2b27`）
  * 本地 `样本总库_All_Samples` 路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/FakeSafari-DMG_748581bf2586_748581bf2586b76e9cbe550678dcbebde4ec56d1d9fa6bb8c3877878bc8a8fc2.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/FakeSafari-DMG_748581bf2586b76e.dmg`
  * 原本地解包及加密归档路径：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\748581bf2586b76e\748581bf2586b76e9cbe550678dcbebde4ec56d1d9fa6bb8c3877878bc8a8fc2.dmg`、`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\748581bf2586b76e9cbe550678dcbebde4ec56d1d9fa6bb8c3877878bc8a8fc2.zip`
