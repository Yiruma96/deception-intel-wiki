# [sample] OSX.ColdRoot 伪装 `com.apple.audio.driver` 无图标后台驻留并诱骗授权篡改 TCC 样本（`f8cf1ae8`）

* **攻击类型**：高危权限诱导 / 密码框与系统身份仿冒诱导（macOS 伪装系统音频驱动 `com.apple.audio.driver`、通过 `LSUIElement=true` 隐藏 Dock 图标后弹出系统管理员密码授权框并提权篡改 `TCC.db` 获取辅助功能控制权）
* **活跃时间与地区**：Objective-See 公开披露并收录的经典跨平台 RAT macOS 样本（`blog_0x2A` / `M5-01`）· 具体活跃年份、地域分布与感染量未在样本档案中披露
* **涉事软件与样本**：
  * **伪装应用束与主载荷**：`Coldroot/com.apple.audio.driver2.app/Contents/MacOS/com.apple.audio.driver`（`983,040` 字节，32 位 `i386` Mach-O，主载荷 SHA-256 `d7cd18d3e6929dd1e5c12613f9a937fd45f75aa6e0ecee70908d2638f6b3ce7c`）
  * **伪装系统包名与配置**：`CFBundleIdentifier = "com.apple.audio.driver"`、`CFBundleExecutable = "com.apple.audio.driver"`、`CFBundleName = ""`、`CFBundleDisplayName = ""`、`LSUIElement = true`
  * **签名状态**：`unsigned`（无开发者证书、无 Entitlements，经过 UPX 打包）
  * **配套文件**：`Coldroot/readme.txt`、`Contents/Resources/macicon.icns`（`449` KB）、`Contents/MacOS/conx.wol`（`146` 字节）、`PkgInfo`
  * **恶意家族**：`ColdRoot`（`OSX.ColdRoot`）
  * **归档 SHA-256 哈希**：`f8cf1ae877bc1b70b35325b5e255a03df789cd09805ad6d394441a8b8e553de3`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/ColdRoot_f8cf1ae877bc1b70.zip`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：系统驱动伪装投递与 `LSUIElement` 隐身驻留

* **行为序列与强迫交互**：
  1. 攻击者将木马打包为 `ColdRoot.zip`，内含 `readme.txt` 与应用束 `com.apple.audio.driver2.app`（携带 `macicon.icns` 图标），以音频驱动或文档形式诱导受害者在 macOS 上双击运行。
  2. 由于其 `Info.plist` 刻意将 `CFBundleName` 与 `CFBundleDisplayName` 置空，同时将 `LSUIElement` 设为 `true`，应用启动后不会在 Dock 栏或应用切换器中出现任何可见图标，且进程身份伪装成 Apple 系统音频驱动 `com.apple.audio.driver` 在后台静默驻留。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体诱骗话术，应用束通过命名 `com.apple.audio.driver2.app` 与 `Info.plist` 中的 `com.apple.audio.driver` 身份实施伪装。

#### 阶段 2：后台延迟弹出高仿系统授权密码框

* **行为序列与强迫交互**：
  1. 根据 Objective-See 对 ColdRoot 的动态分析实录，后台潜伏的进程随后在用户无防备时弹出系统级管理员授权对话框，索取当前用户的登录开机密码。
  2. 弹窗提示框的请求主体显示为高仿 Apple 系统组件名「`com.apple.audio.driver2`」，配以锁头与文档图标，利用「系统组件请求进行更改」的逼真界面迫使受害者输入密码并点击 `OK`。
* **真实诱骗原话 / 界面文案**：

> **【macOS 系统授权弹窗文案（Objective-See 实拍截图原文）】**
> * 弹窗主标题：`"com.apple.audio.driver2 wants to make changes."`（`com.apple.audio.driver2` 想要进行更改。）
> * 提示语：`"Enter your password to allow this."`（输入您的密码以允许此操作。）
> * 输入字段与按钮：`"User Name:"`（预填当前用户名）、`"Password:"`、`"Cancel"` / `"OK"`

![阶段 2 实景（报告原图）：Objective-See 公开披露的 `ColdRoot` 运行期系统授权弹窗，显示未签名的 `com.apple.audio.driver2` 请求进行更改并诱导用户输入密码授权](../../../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

#### 阶段 3：提权篡改 `TCC.db` 获取辅助功能权并长期监控

* **行为序列与强迫交互**：
  1. 骗取管理员口令后，ColdRoot 无需诱导用户手动打开系统设置勾选复选框，直接借管理员权限写入系统 `TCC.db` 数据库，将自身 `com.apple.audio.driver` 写入 `kTCCServiceAccessibility` 白名单（在「Security & Privacy → Privacy → Accessibility」列表中呈现已勾选状态）。
  2. 同时安装 `LaunchAgent` / `LaunchDaemon` 建立开机自启持久化，并在后台静默执行全局键盘记录、远程桌面截屏及远控指令接收。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段进一步界面话术；系统隐私面板中仅可见伪装后的 `com.apple.audio.driver` 已获得电脑控制权。

![阶段 3 实景（报告原图）：Objective-See 公开披露的 macOS「Security & Privacy → Privacy → Accessibility」设置界面，显示 `com.apple.audio.driver` 已被勾选加入允许控制电脑的应用列表](../../../../assets/samples/macos/ref_lab_objsee_coldroot_tcc_accessibility.png)

---

### 真实样本静态逆向与代码对抗特征

* **本地归档字节与 `Info.plist` 实测**：
  * ZIP 解包共 6 个成员，主可执行文件为 `Coldroot/com.apple.audio.driver2.app/Contents/MacOS/com.apple.audio.driver`（`983,040` 字节，Mach-O 魔数 `cefaedfe`，32 位 `i386` 架构）。
  * 代码签名完全缺失（`signed=false`，无证书与 Entitlements）。
  * `Info.plist` 实测字段：`CFBundleIdentifier = "com.apple.audio.driver"`、`CFBundleExecutable = "com.apple.audio.driver"`、`CFBundleName = ""`、`CFBundleDisplayName = ""`、`LSUIElement = true`。
* **UPX 加壳与符号剥离对抗**：主载荷经过 UPX 加壳打包（`sym_count=0`），静态明文字符串仅检出 UPX 打包器标记 URL `http://upx.sf.net`；因此密码框调用、键盘记录、`TCC.db` 篡改与 C2 通信等行为均在解壳后的运行期触发，无法在未脱壳的静态字节节选中直接读出。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇主要依据 Objective-See 公开披露的 `OSX.ColdRoot` 分析档案（`blog_0x2A` / `M5-01`）及本地实样静态检验整理，原档案未附带原始网页 URL。
* **真实下载样本**：
  * SHA-256：`f8cf1ae877bc1b70b35325b5e255a03df789cd09805ad6d394441a8b8e553de3`（本地 Objective-See 归档）
  * 本地归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/ColdRoot_f8cf1ae877bc1b70.zip`
