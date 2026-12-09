# [sample] macOS 平台 `OSX.OpinionSpy` 捆绑免费屏保安装器骗输管理员密码与 root 驻留间谍样本分析

* **攻击类型**：密码框诱导 · 免费屏幕保护程序捆绑 IzPack 安装向导骗取管理员密码 + root 级浏览器流量窃听
* **活跃时间与地区**：2010 年由安全厂商 Intego 首次披露 · 寄生数十款免费 Mac 屏幕保护程序广泛分发；具体发案数与涉案金额原归档未披露
* **涉事软件与样本**：
  * 恶意家族：`OSX.OpinionSpy`（Premier Opinion）
  * 伪装载体与内路径：免费屏幕保护程序 `7art_Crystal_Clock.app`（IzPack Java 安装器），归档内路径 `OpinionSpy (Premier Opinion)/7art_Crystal_Clock.app/Contents/MacOS/JavaApplicationStub`
  * 签名状态：无代码签名（`signed=false`、`adhoc=false`、`certs=[]`、`entitlements=[]`）
  * 载荷形态与体积：`Mach-O Universal Fat`（`i386` + `ppc`），64,532 字节（64.5 KB）
  * 核心 SHA-256：`44822284028559f86555e505bd08dfc4b1ae526a929ac4688feb1528456ddf81`
  * 归档包 SHA-256：`4d2b851ff4888733efbbb5a9c35e1afe04d0bba9617145841fa8bc39773dca08`
  * 样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/OSX.OpinionSpy_448222840285_OpinionSpy (Premier Opinion).zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/OSX.OpinionSpy_44822284028559f8.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：免费屏保诱饵分发与合法 IzPack 安装外壳启动

* **行为序列与强迫交互**：
  1. 攻击者将 `OSX.OpinionSpy` 间谍载荷捆绑进数十款免费 Mac 屏幕保护程序（本样本载体为 `7art_Crystal_Clock.app`）对外分发。
  2. 安装包以开源 `IzPack` Java 安装向导作为正常安装外壳，用户运行后由未签名的 `JavaApplicationStub` 启动安装界面，先展示常规屏保软件说明与 EULA 条款，降低受害者戒心。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段安装向导具体 EULA 或介绍页逐字文本。

#### 阶段 2：安装过程中弹出系统风格管理员密码弹窗

* **行为序列与强迫交互**：
  1. 安装流程推进至权限写入环节时，安装向导在前台弹出贴近 macOS 原生管理员授权风格的模态密码弹窗（挂锁图标 + 密码输入框 + 「好 / 取消」按钮），以完成屏保安装为名要求用户输入管理员密码。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（同族动态行为参照）】**
> * 安装器以系统管理员授权风格弹窗提示“需要管理员密码才能完成安装”，要求用户输入管理员口令（注：抓取单文件 `JavaApplicationStub` 为纯启动桩外壳，不包含完整弹窗文案，该口径依据事件与家族档案记录）。

![阶段 2 实景（同序列界面参照）：安装环节弹出的系统风格管理员密码弹窗，显示橙色挂锁图标及提示 "System Preferences wants to make changes. Type your password to allow this."，下方提供密码框与 OK 按钮](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 3：管理员口令提权、root 常驻与浏览器注入窃听

* **行为序列与强迫交互**：
  1. 受害者输入管理员密码后，安装器凭借特权/sudo 路径将随包捆绑的 `.jar` 与 `installer.xml` 所释放之 `OpinionSpy` 间谍组件写入系统级目录，并以 root 权限持久化驻留（如 `LaunchDaemon`）。
  2. 常驻模块在后台监控用户系统活动，并向 Safari、Firefox、iChat 等客户端注入组件，拦截与回传用户的网页浏览记录及加密登录流量（Premier Opinion 模式）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：安装结束或异常兼容性报错掩护

* **行为序列与强迫交互**：
  1. 若在现代系统或非预期环境下触发异常提示，同序列伪装安装包常利用兼容性错误或缺少组件提示掩饰恶意载荷已在后台释放驻留的事实。
* **真实诱骗原话 / 界面文案**：原文未提取到本样本对应报错文本；同序列兼容性报错掩护页见下方参照截图。

![阶段 4 实景（同序列界面参照）：同序列退场掩护用假兼容性报错页，声称文件因兼容性问题或缺少组件无法打开，提示运行 "Compatibility Wizard" 修复](../../../../assets/samples/macos/ref_lab_darktrace_fake_compat_error.png)

---

### 真实样本静态逆向与代码对抗特征

* **通用 `IzPack` Java 启动桩外壳**：本地抓取的二进制 `JavaApplicationStub` 体积为 64,532 字节，文件头为 `cafebabe00000002`（`fat_header`、`nfat_arch=2`），实测为 `i386` + `ppc` 双架构 Universal Binary（符号表 37 项），链接 `Foundation` 与 `JavaApplicationLauncher` 系统框架。
* **系统通知与版本检测 API**：静态符号表导入原生提示框函数 `_CFUserNotificationDisplayNotice`、系统版本信息函数 `__CFCopySystemVersionDictionary`，以及文件 URL 路径处理函数 `_CFURLCreateWithFileSystemPath`、`_CFURLGetFileSystemRepresentation`。
* **无签名状态与载荷分离对抗**：样本无任何代码签名与证书（`signed=false`、`adhoc=false`、`certs=[]`、`entitlements=[]`），且本地单文件 `JavaApplicationStub` 内不含 AppleEvents 调用、网络 URL、文件路径或注入代码明文；真正的提权安装逻辑、root 驻留与浏览器流量拦截载荷全部置于同包外部的 `.jar` 归档与 `installer.xml` 配置文件中，使单二进制静态扫描难以直接窥见恶意载荷全貌。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原归档未附外部网页报告 URL；关联事件档案：`[事件] OSX.OpinionSpy捆绑数十款免费Mac屏幕保护程序诱导安装输入管理员密码以root驻留注入浏览器案`；来源池：`ObjectiveSee_Local`
* **真实下载样本**：
  * 实样 SHA-256：`44822284028559f86555e505bd08dfc4b1ae526a929ac4688feb1528456ddf81`（归档 `OpinionSpy (Premier Opinion).zip` SHA-256：`4d2b851ff4888733efbbb5a9c35e1afe04d0bba9617145841fa8bc39773dca08`）
  * 样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/OSX.OpinionSpy_448222840285_OpinionSpy (Premier Opinion).zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/OSX.OpinionSpy_44822284028559f8.bin`
  * 本地语料解包路径：`corpus/samples/unpacked/44822284028559f8/JavaApplicationStub`
