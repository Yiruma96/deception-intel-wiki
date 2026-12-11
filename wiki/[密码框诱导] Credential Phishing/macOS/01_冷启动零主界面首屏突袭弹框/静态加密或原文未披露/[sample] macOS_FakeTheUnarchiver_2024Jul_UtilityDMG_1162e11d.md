# [sample] 2024年7月仿冒解压工具 TheUnarchiver.dmg 双身份伪装窃密样本分析（SHA-256: 1162e11d）

* **攻击类型**：凭据钓鱼与密码框诱导（macOS 仿冒装机工具 DMG + `Info.plist` 双身份错位伪装 + `SwiftUI SecureField` / `OpenDirectory` 验密框 + 二阶段载荷下载）
* **活跃时间与地区**：首次捕获时间 `2024-07-29` · 针对新装机 Mac 用户搜索高频解压软件刚需场景（原始样本归档未披露具体国家地区、发案数或涉案金额）
* **涉事软件与样本**：
  * 伪装应用与原始交付文件名：`The Unarchiver` / `TheUnarchiver.dmg`（`906,244` 字节 / 906.2 KB，解包后 `1,148,416` 字节；正版由 `MacPaw Inc.` 公证且体积逾 20 MB）
  * 包内双身份错位标识：`CFBundleIdentifier=Team-Apps.TheUnarchiver`、`CFBundleDisplayName=The Unarchiver`，而真实 `CFBundleName` 与 `CFBundleExecutable` 均为 `CryptoTrade`（版本 `1.0`，最低系统要求 macOS `14.3`）
  * 恶意家族：`FakeUtility-DMG`
  * 签名与公证状态：外层 DMG 无证书、无脚本（`certs=[]`、`scripts=[]`）；内层 `x86_64+arm64` Swift Mach-O 为 Ad-Hoc 临时签名（`signed=true`、`adhoc=true`、`signing_id=Team-Apps.TheUnarchiver`、`certs=[]`、`entitlements=[]`）
  * 关联二阶段下载 URL：`hxxps://cryptomac[.]dev/download/grabber[.]zip`
  * 高危 API 与框架：`SwiftUI`（`SecureField` / `NSHostingView`）、`OpenDirectory`（`recordWithRecordType:name:attributes:error:`、`verifyPassword:error:`）、`NSTask`（`launchAndReturnError:`）、`URLSession`（`initWithSession:type:error:`）
  * 主载荷 SHA-256：`1162e11df8106c6fffee7ec883a137d1e982fbf4bd8b34a5fa90cd6a44c4850b`
  * 归档包 SHA-256：`472ef7c6529a682d867c7715e40e231a9f5a96a3b3ab82ffc51523f3a0ec6762`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/FakeUtility-DMG_1162e11df810_1162e11df8106c6fffee7ec883a137d1e982fbf4bd8b34a5fa90cd6a44c4850b.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/FakeUtility-DMG_1162e11df8106c6f.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（装机刚需工具搜索投毒）

* **行为序列与强迫交互**：
  1. 攻击者瞄准 Mac 用户装机后高频下载 RAR/7z 解压工具的刚需，通过搜索引擎竞价广告或伪装下载站投放仅 `906.2 KB` 的 `TheUnarchiver.dmg`，仿冒 `MacPaw Inc.` 出品的经典工具 `The Unarchiver`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段下载引导页的具体话术。

#### 阶段 2：诱导挂载与双身份伪装启动

* **行为序列与强迫交互**：
  1. 受害者挂载 `TheUnarchiver.dmg` 后，Finder 展示带有背景图（`has_bg_image=true`）的拖拽安装界面，引导用户将图标拖入 `Applications` 文件夹完成常规安装外观。
  2. 包内 `Info.plist` 将显示名 `CFBundleDisplayName` 设为 `The Unarchiver`、将 `CFBundleIdentifier` 设为 `Team-Apps.TheUnarchiver` 以冒充合法工具，而内部实际 `CFBundleName` 与可执行文件 `CFBundleExecutable` 均为 `CryptoTrade`。
  3. 因内层 Swift 二进制仅具备无证书的 Ad-Hoc 临时签名（`adhoc=true`、`certs=[]`、`entitlements=[]`），依赖用户通过右键“打开”或“仍要打开”绕过 Gatekeeper 启动。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：端内前置模态索密与本地账户验密

* **行为序列与强迫交互**：
  1. 应用启动后加载 `SwiftUI` + `AppKit`（`NSHostingView`）界面，并在内层构建了包含 `text` 与 `onCommit` 回调的 `SwiftUI SecureField` 密码输入控件。
  2. 在展示正常应用主功能之前，程序以类似 `System Preferences` 授权的模态框样式先行索取管理员/登录密码。
  3. 当用户提交密码后，程序调用 `OpenDirectory` 框架接口（`recordWithRecordType:name:attributes:error:` 与 `verifyPassword:error:`）在本地核验账户密码真伪，确保获取到真实有效的登录口令。
* **真实诱骗原话 / 界面文案**：本地静态解包未提取到 Swift 编译期硬编码弹窗文案原文；据同序列真实界面参照，该类前置索密模态框通常采用仿系统授权提示文案（非本包静态明文直出）：

> **【同序列参照弹窗界面文案（非本包静态明文直出）】**
> * `"System Preferences wants to make changes. Type your password to allow this."`（系统偏好设置想要进行更改。输入您的密码以允许此操作。）

![阶段 3 实景（同序列真实权限/密码界面参照）：启动或安装首屏即弹仿 System Preferences 模态密码框，借系统组件授权名义套取开机密码（画面实景：灰色系统弹窗，橙色挂锁图标，提示 System Preferences wants to make changes. Type your password to allow this.，下方为密码输入框与 OK 按钮）](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 4：二阶段窃密载荷拉取与假损坏报错退场掩护

* **行为序列与强迫交互**：
  1. 样本静态内嵌外链 `hxxps://cryptomac[.]dev/download/grabber[.]zip`，并链接 `Foundation`、`URLSession`（`initWithSession:type:error:`）及 `_OBJC_CLASS_$_NSTask`（`launchAndReturnError:`），具备向远端下载二阶段 `grabber.zip` 窃密载荷及执行系统命令的能力。
  2. 在同序列 macOS 窃密攻击的退场环节，恶意载荷在后台完成收割后常主动弹出伪造的「应用已损坏且无法打开，建议推出磁盘映像」系统警告框，诱导受害者自行推出 DMG 镜像以掩盖已发生的静默窃密行为。
* **真实诱骗原话 / 界面文案**：

> **【同序列退场掩护参照弹窗文案（非本包静态明文直出）】**
> * `"“TinkaOTP” is damaged and can’t be opened. You should eject the disk image."`（“TinkaOTP”已损坏且无法打开。您应该推出磁盘映像。）

![阶段 4 实景（同序列真实权限/密码界面参照）：凭据收割完毕后弹出伪造损坏警告，诱导用户自行推出 DMG 镜像以掩盖后台窃密事实（画面实景：深色系统警告弹窗，黄色三角图标，文案称 TinkaOTP 已损坏且无法打开、建议推出磁盘映像，含 Eject Disk Image 与 Cancel 按钮）](../../../../assets/samples/macos/ref_lab_objsee_fake_damaged_alert.png)

---

### 真实样本静态逆向与代码对抗特征

* **二进制与签名特征**：
  * 外层 DMG 体积 `906,244` 字节，解包后 `1,148,416` 字节，内含 `3` 个 Mach-O 文件；`dmg.has_bg_image=true`、`certs=[]`、`scripts=[]`。
  * `Info.plist` 身份错位：`CFBundleIdentifier=Team-Apps.TheUnarchiver`、`CFBundleDisplayName=The Unarchiver`，而 `CFBundleName=CryptoTrade`、`CFBundleExecutable=CryptoTrade`（版本 `1.0`，最低系统版本 `14.3`）。
  * 内层 Mach-O 为 `x86_64+arm64` 双架构 Swift 程序，CodeDirectory 显示 `signed=true`、`adhoc=true`、`signing_id=Team-Apps.TheUnarchiver`、`certs=[]`、`entitlements=[]`。
* **关键导入符号与 ObjC / Swift 方法锚点**：
  * 链接框架：`SwiftUI`、`AppKit`、`QuartzCore`、`OpenDirectory`、`Foundation`。
  * 自绘密码界面控件：解包字符串命中 `SwiftUI SecureField`（含 `text` / `onCommit` 构造）与 `NSHostingView`。
  * 账户密码本地校验：`OpenDirectory` 框架方法 `recordWithRecordType:name:attributes:error:` 与 `verifyPassword:error:`。
  * 命令执行与网络下载：`_OBJC_CLASS_$_NSTask`（`launchAndReturnError:`、`setStandardError:`）与 `URLSession`（`initWithSession:type:error:`）。
  * 唯一内嵌外链：`hxxps://cryptomac[.]dev/download/grabber[.]zip`。
* **静态分析边界说明**：本地静态字节直接证实了 `Info.plist` 双身份冒充、`SwiftUI SecureField` 控件、`OpenDirectory` 本地验密链、`NSTask` 命令执行能力与 `grabber.zip` 下载地址；由于 Swift 二进制未将弹窗逐字提示语及远端交互协议以明文保留，运行期具体弹窗文字与二阶段窃密外传链路尚未经动态执行实测验证。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无外部独立网页报告链接（本篇为基于本地持久化实样与逆向元数据重构的样本档案，样本元数据源自 MalwareBazaar）。
* **真实下载样本**：
  * 样本家族 / 平台：`FakeUtility-DMG` / `macOS DMG`
  * 主载荷 SHA-256：`1162e11df8106c6fffee7ec883a137d1e982fbf4bd8b34a5fa90cd6a44c4850b`
  * 原始归档 SHA-256：`472ef7c6529a682d867c7715e40e231a9f5a96a3b3ab82ffc51523f3a0ec6762`
  * 本地样本总库路径：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/FakeUtility-DMG_1162e11df810_1162e11df8106c6fffee7ec883a137d1e982fbf4bd8b34a5fa90cd6a44c4850b.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/FakeUtility-DMG_1162e11df8106c6f.dmg`
