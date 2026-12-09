# [sample] macOS_RealTimeSpy_FakeExodusUpdate_26a2711c（木马化 Exodus 钱包更新包捆绑商业监控 RealTimeSpy 窃密截屏样本）

* **攻击类型**：macOS 密码框诱导与商业监控木马（Credential Phishing / Trojanized Stalkerware）· 伪装加密钱包更新包 + AppleScript 提权索密 + 全局截屏与凭据外传
* **活跃时间与地区**：归档自 Objective-See 本地恶意样本库（`2026-12-07` 核验） · 针对使用 Exodus 加密钱包的 macOS 桌面用户（原文未披露具体感染规模与涉案金额）
* **涉事软件与样本**：伪装应用包 `Exodus-MacOS-1.64.1-update.app`（内含主载荷 `RealTimeSpy/Exodus-MacOS-1.64.1-update.app/Contents/MacOS/rtcfg`，体积 `186,772` 字节，无代码签名 Mach-O x86_64）；恶意家族 `RealTimeSpy`（关联主事件：`[事件] macOS假CleanMyMac与钱包替换后弹出假Ledger Live三步恢复向导窃助记词`）；控制域名与 PHP 端点 `hxxp://www[.]realtime-spy-mac[.]com/`（含 `add_rt_log[.]php`、`upload_ss[.]php`、`stopss[.]php`、`get_ss_comp[.]php`、`add_activity_log[.]php`、`checkadmin[.]php`、`addcomputer[.]php`）与 `hxxp://www[.]realtime-spy[.]com/locrts7[.]php`；关键权限与系统 API 包括 `NSAppleScript`（`with administrator privileges`）、`AuthorizationCreate`、`CGEventTapCreate` / `CGEventTapEnable`、`CGWindowListCreateImage`、`LSSharedFileListInsertItemURL`；样本 SHA-256 `26a2711c45674e3a3e6b14c6680809e9620bea57b6b83f40d70485aa4df8a5a6`（归档包 SHA-256 `11ce12eaa7740581c7ea8cfde45fd84c4255dbb201a5aafb4085bfcc3ea66aab`）；本地样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/RealTimeSpy_26a2711c4567_RealTimeSpy.zip` 与 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/RealTimeSpy_26a2711c45674e3a.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：木马化钱包更新包投递与运行

* **行为序列与强迫交互**：
  1. 攻击者将商业监控软件 `RealTimeSpy` 核心载荷 `rtcfg` 重打包为 `Exodus-MacOS-1.64.1-update.app`，伪装成加密货币钱包 Exodus 的版本更新程序。
  2. 该载荷无任何代码签名与 Entitlements，借助用户对钱包升级的信任引导其手动解压并双击打开，以此绕过未签名拦截。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：前置模态管理员密码框诱导提权

* **行为序列与强迫交互**：
  1. 程序启动后，通过 `_OBJC_CLASS_$_NSAppleScript` 执行内嵌提权脚本片段（包含 `"AccessibilityAPIEnabled"`、`password "pwd"` 与 `"with administrator privileges"`），唤起 macOS 原生管理员授权对话框。
  2. 弹窗以“完成更新”或“启用辅助功能权限”为借口要求受害者输入本机管理员密码，随后调用 `_AuthorizationCreate`（及情报记录关联的 `AuthorizationExecuteWithPrivileges`）完成提权。
* **真实诱骗原话 / 界面文案**：

> **【同序列参照界面文案 · 原生管理员授权弹窗】**
> * `"System Preferences wants to make changes. Type your password to allow this."`（“系统偏好设置想要进行更改。输入您的密码以允许此操作。”）

![阶段 2 实景（同序列参照）：借更新或辅助功能启用名义触发模态系统密码框](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 3：全局登录项持久化与截屏/活动采集

* **行为序列与强迫交互**：
  1. 载荷调用 `_LSSharedFileListCreate`、`_LSSharedFileListInsertItemURL` 及 `_kLSSharedFileListGlobalLoginItems` 将自身写入系统全局登录项，实现开机自启与防卸载（内部包含 `checkUninstall:` 与 `checkAdmin:` 控制方法）。
  2. 后台调用 `_CGEventTapCreate` / `_CGEventTapEnable` 与 `_CGWindowListCreateImage`（由 `ScreenshotLogger` 类调用 `archiveRootObject:toFile:` 归档）持续捕获屏幕画面、活动窗口标题及应用信息。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：明文凭据与截屏日志外传及退场掩护

* **行为序列与强迫交互**：
  1. 载荷通过 `Uploader` 类的 `postAddComputer:username:password:acctid:compUser:compName:` 与 `postWindowRequest:username:password:acctid:compUser:compName:window_title:appname:capture_timestamp:` 方法，将收集到的用户名、密码、主机名、窗口截屏及活动日志经 HTTP POST/GET 外传至 `hxxp://www[.]realtime-spy-mac[.]com/` 下多个 PHP 端点（如 `addcomputer[.]php`、`add_rt_log[.]php`、`upload_ss[.]php`、`add_activity_log[.]php`、`checkadmin[.]php`）。
  2. 按同族退场掩护序列，前台弹出假「版本不兼容/缺少组件」报错页面消除受害者怀疑，同时后台保持监控回传闭环。
* **真实诱骗原话 / 界面文案**：

> **【同序列参照界面文案 · 退场掩护兼容性报错页】**
> * `"Please click the ▶️ button on the top bar to continue."`（“请点击顶部栏的 ▶️ 按钮以继续。”）
> * `"The file couldn't be opened due to a compatibility issue. This usually happens when required components or extensions are missing. Launching the \"Compatibility Wizard\" with ▶️ (or ⌘+R) will resolve the issue. It will automatically install the latest components and required extensions."`（“由于兼容性问题，无法打开该文件。这通常在缺少必需组件或扩展时发生。使用 ▶️（或 ⌘+R）启动‘兼容性向导’将解决此问题，它会自动安装最新组件和所需扩展。”）

![阶段 4 实景（同序列参照）：后台外传截屏与凭据后弹出假兼容性报错页掩护退场](../../../../assets/samples/macos/ref_lab_darktrace_fake_compat_error.png)

---

### 真实样本静态逆向与代码对抗特征

* **二进制格式与签名特征**：实测体积 `186,772` 字节，Magic `cffaedfe07000001`（Mach-O x86_64），无代码签名且无 Entitlements；链接 `AppKit`、`Carbon`、`ApplicationServices` 与 `/System/Library/Frameworks/Security[.]framework`。
* **关键导入符号与 ObjC 类方法**：
  * 系统 API 导入：`_CGEventTapCreate`、`_CGEventTapEnable`、`_CGWindowListCreateImage`、`_AuthorizationCreate`、`_LSSharedFileListCreate`、`_LSSharedFileListInsertItemURL`、`_kLSSharedFileListGlobalLoginItems`、`_OBJC_CLASS_$_NSAppleScript`。
  * ObjC 类与方法：`ScreenshotLogger`（`archiveRootObject:toFile:`）、`Uploader`（`postAddComputer:username:password:acctid:compUser:compName:`、`postWindowRequest:username:password:acctid:compUser:compName:window_title:appname:capture_timestamp:`、`checkUninstall:`、`checkAdmin:`、`postCheckAdmin`、`postCheckSettings`）。
* **实测字符串与证据边界**：高敏字符串表含 `"AccessibilityAPIEnabled\" password \"pwd\" with administrator privileges"`；明文 URL 与参数模板包含 `hxxp://www[.]realtime-spy-mac[.]com/add_rt_log[.]php`、`upload_ss[.]php`、`stopss[.]php`、`get_ss_comp[.]php`、`add_activity_log[.]php`、`checkadmin[.]php`、`addcomputer[.]php?username=%@&password=%@&id=%@&comp=%@&user=%@` 及 `hxxp://www[.]realtime-spy[.]com/locrts7[.]php`（注：`Exodus-MacOS-1.64.1-update.app` 为外层应用包命名，单文件 `rtcfg` 字符串表中未直接出现 `exodus` 字样，弹窗完整正文亦未明文直出）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无外部网页报告（本篇基于 ObjectiveSee_Local 单包实样逆向与档案归档整理）
* **真实下载样本**：
  * 来源池：`ObjectiveSee_Local` · 样本 SHA-256：`26a2711c45674e3a3e6b14c6680809e9620bea57b6b83f40d70485aa4df8a5a6`（归档 SHA-256：`11ce12eaa7740581c7ea8cfde45fd84c4255dbb201a5aafb4085bfcc3ea66aab`）
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/RealTimeSpy_26a2711c4567_RealTimeSpy.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/RealTimeSpy_26a2711c45674e3a.bin`
