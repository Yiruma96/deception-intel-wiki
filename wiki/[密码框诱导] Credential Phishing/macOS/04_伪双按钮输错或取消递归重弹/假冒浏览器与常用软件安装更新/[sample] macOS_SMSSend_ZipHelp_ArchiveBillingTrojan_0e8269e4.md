# [sample] macOS_SMSSend_ZipHelp_ArchiveBillingTrojan_0e8269e4（OSX.SMSSend 假加密压缩包解压向导与短信扣费欺诈样本）

* **攻击类型**：macOS 密码框诱导与短信订阅扣费欺诈（Credential Phishing / SMS Billing Trojan）· 假冒加密压缩包自解压向导循环索密 + 诱导输入手机号与短信验证码实施高额代扣
* **活跃时间与地区**：归档自 Objective-See 本地恶意样本库（`2026-12-07` 核验） · 面向俄语区（含 `google[.]ru` 连通性探测）及常规 macOS 桌面用户（原文未披露具体感染量与涉案金额）
* **涉事软件与样本**：载荷文件名 `SMSSend`（归档内路径 `SMSSend/SMSSend`，体积 `13,208,680` 字节，3 架构 Universal Fat Mach-O：`i386` / `ppc` / `x86_64`；构建工程 `ArchSMSv2`，产物名 `AutoExtract`）；无代码签名、无证书与 Entitlements；恶意家族 `OSX.SMSSend`（关联主事件：`[事件] MacStealer借DMG载体弹出假System Preferences密码框窃取钥匙串回传Telegram`）；计费回连域名 `hxxp://zip-help[.]com/?archive=`、辅助探测地址 `hxxp://www[.]winimage[.]com/zLibDll` 与 `hxxp://google[.]ru`；样本 SHA-256 `0e8269e425123e3b9a8c7adc94fa5ba5e60f934db3eb61f43eeebeb40ad21654`（归档包 SHA-256 `10f66ea5cd8f963b55a3168d03b22c406ae11eb6d8a3784f5f3db2024a99c063`）；本地样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/OSX.SMSSend_0e8269e42512_SMSSend.zip` 与 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/OSX.SMSSend_0e8269e425123e3b.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装「加密压缩包自解压向导」诱骗执行

* **行为序列与强迫交互**：
  1. 攻击者将木马包装为“压缩包自动解压工具”（工程产物 `AutoExtract` / 品牌 `zip-help`），通过带图标的自解压可执行文件外观诱导受害者下载。
  2. 载荷无代码签名且不申请 TCC 或辅助功能隐私权限，纯粹依靠界面工程欺骗诱使用户主动双击或通过右键“仍要打开”放行运行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：同步模态密码框「输入错误—循环重弹」逼迫解锁

* **行为序列与强迫交互**：
  1. 程序启动后，通过 `NSAlert(SynchronousSheet)` 类别将原生同步模态 Sheet 窗口挂载到主窗口，并结合 `ZipArchive` 接口伪装成受密码保护的压缩包解锁向导。
  2. 弹窗先以保留取消/确认双按钮的输入对话框要求填写解压密码；当用户尝试提交密码时触发“密码错误”报错并循环重弹，迫使用户妥协并进入下一步验证流程。
* **真实诱骗原话 / 界面文案**：

> **【同序列参照界面文案 · 归档密码解锁与重弹提示】**
> * `"The archive is password protected. Please enter the password to extract the files."`（“该压缩包受密码保护。请输入密码以解压文件。”）
> * `"Incorrect password. Please try again. (4/10)"`（“密码不正确。请再试一次。(4/10)”）

![阶段 2 实景（同序列参照 · 初态）：保留 Cancel / OK 按钮的原生风格模态密码框](../../../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

![阶段 2 实景（同序列参照 · 报错重弹态）：密码校验失败后触发错误提示并循环重弹](../../../../assets/samples/macos/ref_lab_datadog_syspref_pwd_retry_step2.png)

#### 阶段 3：诱导输入手机号与短信验证码

* **行为序列与强迫交互**：
  1. 依据 `OSX.SMSSend` 家族欺诈流程，向导将解锁条件升级为“手机号验证 + 短信验证码校验”，向受害者制造“必须验证手机才能获取解压密码”的紧迫感。
  2. 受害者依次填入手机号与 4–6 位短信验证码并点击确认，但程序后台不执行任何真实归档解压操作。
* **真实诱骗原话 / 界面文案**：

> **【同族参照界面文案 · 手机号与短信验证码索取】**
> * `"To continue, please verify your phone number to receive the SMS code."`（“要继续，请验证您的手机号以接收短信验证码。”）
> * `"Enter the verification code sent to your phone."`（“输入发送到您手机的验证码。”）

#### 阶段 4：内嵌 WebView 回连 `zip-help[.]com` 触发高额短信订阅扣费

* **行为序列与强迫交互**：
  1. 程序先以 `hxxp://google[.]ru` 等探测外网连通性，随后通过内嵌 `WebKit` WebView（`webView:windowScriptObjectAvailable:` JS 桥）连接硬编码计费后端 `hxxp://zip-help[.]com/?archive=`。
  2. 将归档参数及用户提交的手机号、验证码提交至远程订阅页，把受害者手机号注册为高额增值短信订阅服务实施运营商代扣牟利（该样本不窃取系统钥匙串，亦不写入持久化启动项）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **二进制格式与工程痕迹**：实测体积 `13,208,680` 字节，Fat Mach-O 头部魔数 `cafebabe00000003` 指示包含 `i386`、`ppc`、`x86_64` 三个架构切片，无代码签名与 Entitlements；符号与调试路径直接暴露构建目录 `/Users/user/Documents/ArchSMSv2/NSAlert+SynchronousSheet.m` 及 `AutoExtract.build/Release` 下三架构目标文件路径。
* **ObjC 类方法与内嵌组件**：
  * 同步模态弹窗：`-[NSAlert(SynchronousSheet) BE_beginSheetModalForWindow:]`、`-[NSAlert(SynchronousSheet) runModalSheetForWindow:]`、`-[NSAlert(SynchronousSheet) runModalSheet]`。
  * 压缩解压组件：`-[ZipArchive UnzipOpenFile:Password:]`、`_zipOpen`、`_zipOpenNewFileInZip3` 及 `zip/unzip 1[.]01`（Gilles Vollant）内嵌字符串。
  * WebView 桥接与进程控制：链接 `WebKit` 框架，含 `webView:windowScriptObjectAvailable:`、`windowScriptObject`，以及 `_OBJC_CLASS_$_NSTask`、`_OBJC_CLASS_$_NSWorkspace`。
* **网络 IOC 与证据边界**：二进制明文实测包含 `hxxp://zip-help[.]com/?archive=`、`hxxp://www[.]winimage[.]com/zLibDll` 与 `hxxp://google[.]ru`；但向导面板及手机号/短信验证码提示的逐字文案未在二进制明文字符串表中直出，相关对话文案与扣费交互依据 `OSX.SMSSend` 家族动态行为特征还原。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无外部网页报告（本篇基于 ObjectiveSee_Local 单包实样逆向与档案归档整理）
* **真实下载样本**：
  * 来源池：`ObjectiveSee_Local` · 样本 SHA-256：`0e8269e425123e3b9a8c7adc94fa5ba5e60f934db3eb61f43eeebeb40ad21654`（归档 SHA-256：`10f66ea5cd8f963b55a3168d03b22c406ae11eb6d8a3784f5f3db2024a99c063`）
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/OSX.SMSSend_0e8269e42512_SMSSend.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/OSX.SMSSend_0e8269e425123e3b.bin`
