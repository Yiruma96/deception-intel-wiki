# [sample] macOS_AMOS_ClearFake_CompromisedSiteUpdateDMG_a40d6530（ClearFake 水坑分流 AMOS 假浏览器更新镜像 Update.dmg 诱骗窃密实样）

* **攻击类型**：密码框诱导 · 被黑网站水坑分流与假浏览器更新 DMG 挂载 + `osascript` 假冒系统设置密码框索密与全量凭据窃取
* **活跃时间与地区**：首次捕获日期 2023-11-17 · 地区未披露 · 单包实样体积 `1,911,309` 字节（1.91 MB），DMG 解包后 `3,248,640` 字节，内含 3 个 Mach-O 二进制切片
* **涉事软件与样本**：伪装载体 `Update.dmg`（假冒浏览器/根证书紧急更新）；恶意家族 `AMOS-ClearFake` / `AMOS (AtomicStealer)`；签名状态：无代码签名 / 未公证镜像；C2 回传端点：`hxxp://194[.]169[.]175[.]117/sendlog`；样本 SHA-256：`a40d65307e67af3f18246669957114fa5f5e8de3bd7e2178b86e6a78f644dcf3`；归档 ZIP SHA-256：`a99fa8daa520d1bfba729653a99b2fcf0d83ad0f7e8b2474448e13d88ed487e0`；本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AMOS-ClearFake_a40d65307e67_a40d65307e67af3f18246669957114fa5f5e8de3bd7e2178b86e6a78f644dcf3.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AMOS-ClearFake_a40d65307e67af3f.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：水坑劫持与跨平台精准分流

* **行为序列与强迫交互**：
  1. 当用户访问被注入恶意脚本的正常网站时，网站劫持框架 `ClearFake` 检测访客浏览器 User-Agent。
  2. 针对 Windows 访客，同一水坑页面推送剪贴板命令执行诱饵；针对 macOS 访客，页面自动切换并弹出伪造的“浏览器/根证书紧急更新”遮罩浮层，诱导用户下载名为 `Update.dmg`（1,911,309 字节、无代码签名且未公证）的磁盘映像。（注：水坑页面按 UA 分流与更新浮层属于投递侧情报，不包含在本 DMG 载荷字节内。）
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 网页端以“浏览器/根证书紧急更新”遮罩浮层名义，诱导 macOS 访客下载 `Update.dmg`。

#### 阶段 2：DMG 挂载引导与 Gatekeeper 绕过

* **行为序列与强迫交互**：
  1. 受害者双击挂载 `Update.dmg`（解压后 `3,248,640` 字节，含自定义背景图与空白拖放区）。
  2. 由于内层 Swift + AppKit 应用未经过 Apple 签名与公证，直接双击运行会被 macOS Gatekeeper 拦截；恶意镜像背景图通过两步图文提示，指导用户右键点击载荷并选择「Open（打开）」，以此手动绕过首次运行拦截。
* **真实诱骗原话 / 界面文案**：

> **【DMG 挂载背景图引导文案】**
> * `"1 STEP RIGHT CLICK"`（第一步：右键点击）
> * `"2 STEP CLICK \"OPEN\""`（第二步：点击「打开」）

![阶段 2 实景（本机实拍 · 本样本实提 DMG 背景）：紫蓝渐变彩色 DMG 背景中的半透明引导卡片，标示 "1 STEP RIGHT CLICK" 与 "2 STEP CLICK 'OPEN'" 及鼠标点击图标，下方留有空白拖放框](../../../../assets/samples/macos/a40d65307e67_bundle_ui.png)

#### 阶段 3：前置假冒系统设置模态密码框索密

* **行为序列与强迫交互**：
  1. 恶意程序启动后不展示任何真实的浏览器更新或应用主界面，而是前置调用原生 `osascript display dialog` 弹出模态密码框。
  2. 弹窗标题伪装为 `"System Preferences"`，图标直接引用 macOS 系统核心图标 `ToolbarAdvanced.icns`，同时设置 `default answer ""`、`hidden answer`（密文输入）及 `giving up after 30`（30 秒超时机制），并利用 `%s` 动态注入应用名称，借“访问系统设置”为由套取开机登录密码。
* **真实诱骗原话 / 界面文案**：

> **【`osascript` 假冒系统设置密码弹窗原话（样本字节直出）】**
> * 窗口标题：`"System Preferences"`（系统偏好设置）
> * 弹窗正文：`"macOS needs to access System settings             %s             \n\nPlease enter your password."`（macOS 需要访问系统设置 %s。请输入您的密码。）

![阶段 3 实景（本机实拍 · 同序列真实界面参照）：灰色系统风格模态弹窗，顶部为橙色挂锁图标，提示 "System Preferences wants to make changes. Type your password to allow this."，下方设密码输入框与确认按钮](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 4：验密窃密、裸 IP 回传与假兼容性报错退场掩护

* **行为序列与强迫交互**：
  1. 载荷通过 `dscl /Local/Default -authonly` 校验所获口令，并导入 `_OBJC_CLASS_$_NSTask` 拉起子进程与 `std::filesystem::recursive_directory_iterator` 递归遍历用户目录。
  2. 收集目标覆盖 `/Library/Keychains/login.keychain-db`（结合 `SecKeychainSearch`）、`Chrome` 浏览器数据、`Telegram`（`TelegramH9`）以及加密货币钱包（`MetaMask`、`Exodus`）。
  3. 调用 `/usr/lib/libcurl.4.dylib` 将窃密数据回传至原始 IP 接口 `hxxp://194[.]169[.]175[.]117/sendlog`。
  4. 后台窃密完成后，前台故意弹出伪造的“兼容性问题/缺少所需组件或扩展”错误页面，假装软件在当前系统下无法启动并诱导按快捷键运行所谓“兼容性向导”，消除受害者疑虑。
* **真实诱骗原话 / 界面文案**：

> **【同序列退场掩护假兼容性报错页面原话】**
> * `"Please click the [▶] button on the top bar to continue."`（请点击顶部栏的播放按钮继续。）
> * `"The file couldn't be opened due to a compatibility issue. This usually happens when required components or extensions are missing."`（由于兼容性问题，无法打开该文件。这通常发生在缺少所需组件或扩展时。）
> * `"Launching the \"Compatibility Wizard\" with [▶] (or ⌘+R) will resolve the issue. It will automatically install the latest components and required extensions."`（使用播放按钮或 ⌘+R 启动「兼容性向导」将解决此问题。它将自动安装最新组件和所需扩展。）

![阶段 4 实景（本机实拍 · 同序列退场掩护报错页）：白底假兼容性错误提示页，顶部提示点击顶栏按钮继续，正文称缺少所需组件或扩展并诱导使用 ⌘+R 启动 "Compatibility Wizard"](../../../../assets/samples/macos/ref_lab_darktrace_fake_compat_error.png)

---

### 真实样本静态逆向与代码对抗特征

* **DMG 与 Mach-O 结构**：原始样本 `1,911,309` 字节，解包后 `3,248,640` 字节，含自定义背景图（`has_bg_image=true`），无代码签名且未经公证；内层包含 3 个 Mach-O（`x86_64`，`ncmds=38`，`sym_count=1022`），基于 `Swift` 运行时并链接 `AppKit` 与 `Foundation` 框架。
* **假密码框 `osascript` 脚本原文字节**：

```applescript
display dialog "macOS needs to access System settings             %s             

Please enter your password." default answer "" with title "System Preferences" with icon file "System:Library:CoreServices:CoreTypes.bundle:Contents:Resources:ToolbarAdvanced.icns" with hidden answer giving up after 30
```

* **关键导入符号与行为字符串锚点**：
  * 命令执行、文件遍历与网络回传符号：`_OBJC_CLASS_$_NSTask`、`/usr/lib/libcurl.4.dylib`、`__ZNSt3__14__fs10filesystem28recursive_directory_iteratorC1ERKNS1_4pathENS1_17directory_optionsEPNS_10error_codeE`
  * 验密与窃密目标字符串：`dscl /Local/Default -authonly`、`/Library/Keychains/login.keychain-db`、`SecKeychainSearch`、`TelegramH9`、`MetaMaskH`、`Exodus WH`、`Chrome`
  * 外联 C2 地址：`hxxp://194[.]169[.]175[.]117/sendlog`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇为基于本地实样静态逆向与情报归档的单包案例分析，未附外部网页报告链接）
* **真实下载样本**：
  * 样本来源池：MalwareBazaar
  * 完整 SHA-256：`a40d65307e67af3f18246669957114fa5f5e8de3bd7e2178b86e6a78f644dcf3`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AMOS-ClearFake_a40d65307e67_a40d65307e67af3f18246669957114fa5f5e8de3bd7e2178b86e6a78f644dcf3.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AMOS-ClearFake_a40d65307e67af3f.dmg`
