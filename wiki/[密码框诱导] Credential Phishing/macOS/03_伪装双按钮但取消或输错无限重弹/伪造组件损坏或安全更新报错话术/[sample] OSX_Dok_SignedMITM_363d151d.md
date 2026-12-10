# [sample] OSX_Dok_SignedMITM_363d151d（有效 Apple 开发者签名穿透 Gatekeeper 后弹原生模态假更新框骗管理员密码并植入受信任根证书案）

* **攻击类型**：密码框诱导 / macOS 原生模态假系统更新密码弹窗提权与中间人根证书劫持
* **活跃时间与地区**：历史在野样本（Objective-See 样本池收录；具体活跃地区与感染总量未在样本档案中披露）
* **涉事软件与样本**：伪装应用 `Dokument.app` / `AppStore`（声称 `CFBundleIdentifier=Trusteer.AppStore`，`LSUIElement=True` 后台隐藏 Dock 图标）；开发者签名 `Developer ID Application: Seven Muller (FUP9692NN6)`（`signing_id=Trusteer.AppStore`）；恶意家族 `OSX.Dok`；外连拉取特征 `https://raw.githubusercontent.com/Homebrew/install/master/install`（同归档 `Dok.A` 检出）；高危系统操作涉及 `NSAlert` 阻塞式模态索密、`NSAppleScript`（`with administrator privileges`）提权、`LaunchAgents` 持久化、`System.keychain` 受信任根证书注入（`security add-trusted-cert`）与 Safari PAC/代理篡改（`com.apple.Safari.pac`、`com.apple.Safari.proxy`）；核心载荷 SHA-256 `363d151d451a9687d5c0863933a15f7968d3d7018b26f6ba8df54dea9e2f635c`（`Dok/Dok.B/Dokument.app/Contents/MacOS/AppStore`，190,432 字节）；归档包 `Dok.zip` SHA-256 `7731de7c9fc9bc153c8849090f65f1d934b6c65d2026290c58c32bb4adfff369`（223,254 字节，含 18 项）；本地样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/OSX.Dok_363d151d451a_Dok.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/OSX.Dok_363d151d451a9687.bin`（已解包本地实样路径 `c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\363d151d451a9687\inner_extracted\363d151d_AppStore`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：携带有效 Apple Developer ID 签名投递并后台隐身驻留

* **行为序列与强迫交互**：
  1. 样本以 `AppStore.app` / `Dokument.app` 形式封装于 `Dok.zip` 归档内分发，诱导受害者双击启动运行。
  2. 载荷携带真实的苹果个人开发者证书 `Developer ID Application: Seven Muller (FUP9692NN6)`（CodeDirectory `signing_id=Trusteer.AppStore`），从而直接通过 macOS Gatekeeper 首次启动校验，免除“未验证开发者”拦截警示。
  3. 程序将名称伪装为系统组件 `AppStore`，并将 `Info.plist` 中的 `LSUIElement` 置为 `True`，启动后彻底隐藏 Dock 图标与菜单栏入口以降低受害者警觉。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 1 实景（同行为序列真实签名核验界面参照）：Objective-See What's Your Sign 核验显示携带有效 Apple Developer ID 签名并通过公证（validly signed & notarized, Signer: Apple Dev-ID），零未签名拦截静默穿透 Gatekeeper](../../../../assets/samples/macos/ref_lab_objsee_valid_apple_devid_signed.png)

#### 阶段 2：启动首屏全屏/阻塞式弹出原生模态假更新密码框

* **行为序列与强迫交互**：
  1. 在展示任何真实应用主界面之前，载荷直接调用 AppKit 原生 `NSAlert`（`setAlertStyle:` 与 `runModal`）构建阻塞式系统级模态窗口。
  2. 弹窗视觉与措辞仿冒 macOS / App Store 安全更新界面，通过高窗口层级遮蔽屏幕阻断正常切换（同族动态行为），谎称需要管理员密码才能继续安装安全更新，迫使受害者输入开机管理员密码；若点击取消则会再次触发，直至输入口令进入 `SelfInstall` 与 `RunWithRoot` 路径。
* **真实诱骗原话 / 界面文案**：

> **【样本关联界面字符串与模态弹窗原话】**
> * `"password and click OK"`（nib/界面字符串检出片段，`ObjectID = "58i-HG-y3j"`）
> * `"administrator privileges"`
>
> **【原文转述话术（同族动态行为参照）】**
> * 弹窗伪装为「macOS / App Store 安全更新」，标题与图标借用苹果系统更新视觉，正文以「需要管理员密码才能继续安装安全更新」为由索取管理员口令，按钮为「安装更新 / 稍后」；弹窗置顶并在用户取消后反复重新弹出直至获取口令（注：因编译期字符串处理，完整逐字弹窗正文未直接落入静态明文表）。

![阶段 2 实景（同行为序列真实权限弹窗参照）：灰色系统弹窗配橙色挂锁图标，提示“System Preferences wants to make changes. Type your password to allow this.”，下方为密码输入框与 OK 按钮](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 3：脚本化提权执行、`LaunchAgent` 持久化与载荷释放

* **行为序列与强迫交互**：
  1. 确认密码或进入 `RunWithRoot` 路径后，样本调用 `NSAppleScript` 的 `executeAndReturnError:` 执行带 `with administrator privileges` 的提权脚本，并经 `NSTask` 派生子进程。
  2. 通过 `copyItemAtPath:toPath:error:` 将恶意载荷复制安装至系统目录、赋权（`chmod +x`），同时写入 `LaunchAgents` 配置建立开机自启持久化驻留。
  3. 解密并执行内嵌 Python 二阶段载荷（导入 `socket`、`subprocess`、`getpass`、`plistlib`、`sqlite3`、`bz2`、`pickle` 等模块），具备系统信息/凭据读取、plist 与 SQLite 解析及网络回传能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：植入流氓根证书与全局代理劫持 HTTPS 流量

* **行为序列与强迫交互**：
  1. 同归档内的 `Dok.A/AppStore` 载荷（50,672 字节）执行 `security add-trusted-cert -d -r trustRoot -k /Library/Keychains/System.keychain %@`，向系统钥匙串强行植入伪造的受信任根证书（同族动态行为中名为 `Trusteer AppStore`）。
  2. 经 `curl` 管道拉取 `https://raw.githubusercontent.com/Homebrew/install/master/install` 部署本地转发代理组件，并篡改 `com.apple.Safari.pac` 与 `com.apple.Safari.proxy` 配置。
  3. 执行 `killall Safari`、`killall firefox`、`killall Google Chrome` 强杀正在运行的浏览器进程，迫使用户重启浏览器后全部网银与邮件 HTTPS 流量经由攻击者本地代理实施透明中间人窃密。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 5：伪造“应用已损坏”警告诱导推盘掩护窃密痕迹

* **行为序列与强迫交互**：
  1. 在后台完成凭据窃密及根证书/代理劫持后，同行为序列样本在前台主动弹出伪造的“应用已损坏且无法打开、建议推出磁盘映像”系统警告窗。
  2. 诱导受害者点击「推出磁盘映像（Eject Disk Image）」自行清理挂载现场，误以为安装包损坏未能运行而放松警惕。
* **真实诱骗原话 / 界面文案**：

> **【同序列参照退场报错弹窗界面文案】**
> * `"“TinkaOTP” is damaged and can’t be opened. You should eject the disk image."`（参考警示框文案：“应用已损坏且无法打开，建议推出磁盘映像”，底部提供 `"Eject Disk Image"` 与 `"Cancel"` 按钮）

![阶段 5 实景（同行为序列真实退场报错弹窗参照）：深色系统警告弹窗配黄色感叹号三角图标，提示应用已损坏且无法打开、建议推出磁盘映像，含 Eject Disk Image 与 Cancel 按钮](../../../../assets/samples/macos/ref_lab_objsee_fake_damaged_alert.png)

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 二进制与签名特征**：
  * 本地实测核心文件 `363d151d_AppStore`（对应归档路径 `Dok/Dok.B/Dokument.app/Contents/MacOS/AppStore`）体积 `190,432` 字节，Magic 为 `cffaedfe`（`x86_64` Mach-O）。
  * CodeDirectory 标识 `signing_id=Trusteer.AppStore`，签名链携带有效苹果证书 `Developer ID Application: Seven Muller (FUP9692NN6)`；属性设置 `LSUIElement=True` 实现后台无 Dock 图标隐身运行。
* **ObjC 弹窗、提权符号与解密载荷**：
  * 导入 `_OBJC_CLASS_$_NSAlert` 并调用 `setAlertStyle:` 与 `runModal`，静态证实原生模态对话框构造与阻塞展示路径。
  * 包含 ObjC 选择器 `SelfInstall` 与 `RunWithRoot`，导入 `_OBJC_CLASS_$_NSAppleScript`（`executeAndReturnError:`）、`_OBJC_CLASS_$_NSTask` 及 `copyItemAtPath:toPath:error:`，实现脚本化管理员提权与文件落盘安装。
  * 静态解密提取出的 Python 载荷头部包含 `import socket, subprocess, getpass, plistlib, sqlite3, bz2, pickle`。
* **同归档多成员取证归属与静态边界说明**：
  * `security add-trusted-cert -d -r trustRoot -k /Library/Keychains/System.keychain %@`、`com.apple.Safari.pac`、`com.apple.Safari.proxy`、`killall Safari/firefox/Google Chrome`、`LaunchAgents`、`chmod +x %@` 以及 `https://raw.githubusercontent.com/Homebrew/install/master/install` 等明文字符串检出于同归档 `Dok.A/AppStore`（50,672 字节）载荷；核心 `Dok.B/AppStore` 因编译期字符串处理，完整弹窗正文与提权 shell 命令原文未能纯静态直出，前述逐字弹窗细节来源于 nib 字符串片段及 `OSX.Dok` 同族动态行为参考。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇为本地样本库单包逆向实证档案，关联专题：`[密码框诱导] Credential Phishing` / `OSX.Dok` 签名前置假更新窃密案）
* **真实下载样本**：
  * 核心载荷 SHA-256：`363d151d451a9687d5c0863933a15f7968d3d7018b26f6ba8df54dea9e2f635c`
  * 原始归档包 SHA-256：`7731de7c9fc9bc153c8849090f65f1d934b6c65d2026290c58c32bb4adfff369`（`Dok.zip`）
  * 样本总库归档路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/OSX.Dok_363d151d451a_Dok.zip`
  * 样本总库载荷路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/OSX.Dok_363d151d451a9687.bin`
  * 本地已解包实样路径：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\363d151d451a9687\inner_extracted\363d151d_AppStore`
