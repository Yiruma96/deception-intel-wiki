# [sample] macOS OSX.Mughthesec 假 Flash 更新与钥匙串窃密样本（939bba32）

* **攻击类型**：密码框诱导 · 假软件更新（Adobe Flash Player）引流、前置系统认证假密码框与钥匙串/持久化窃密
* **活跃时间与地区**：活跃时间与地理分布未披露（来源于 Objective-See 本地恶意样本归档库）
* **涉事软件与样本**：恶意家族 `OSX.Mughthesec` · 伪装形态为 `Adobe Flash Player` 更新安装器（早期档案另记录 `Installer.app` / `CFBundleIdentifier=com.FlashPlayer` / `FlashPlayerInstaller`，但本地磁盘实测二进制未检出该 Bundle ID 字符串）· 持久化伪装路径 `Library/LaunchDaemons/com[.]eset[.]esets_daemon[.]plist`（实际字节含 `daeomon` 拼写及 `esets` 复数化，冒充 ESET 安全守护进程）· C2 端点 `hxxp://api[.]mughthesec[.]com/ai`、`hxxp://api[.]mughthesec[.]com/l`（早期档案另提及 `api[.]simplyeapps[.]com`，本地实测未验证）· 主载荷 `Mughthesec`（`2,700,424` 字节，未签名 `x86_64` Mach-O）· SHA-256 `939bba329de7b21b04704bd6832951f94ef98116cb46c72dbf6d2053d892d6ba`（原加密归档 `Mughthesec.zip` SHA-256 记录为 `e845b3e63dde6d47b37dd0c91fd1ad67f7b01e4e08956ee5759d7fbdbc97055a`）· 样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/OSX.Mughthesec_939bba329de7_Mughthesec.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/OSX.Mughthesec_939bba329de7b21b.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假 Flash Player 安全更新引流

* **行为序列与强迫交互**：
  1. 依据同族行为参考，攻击者在恶意网页弹出伪造的 `Adobe Flash Player` 安全更新提示窗，声称当前插件缺少最新安全更新且已无法继续播放或使用。
  2. 诱导受害者点击 `Update` 或 `Download Flash...` 按钮下载并运行未签名的 `Mughthesec` 伪装安装器。
* **真实诱骗原话 / 界面文案**：

> **【同行为序列参考界面文案】**
> * `"“Adobe Flash Player” is out-of-date"`（“‘Adobe Flash Player’已过期”）
> * `"The version of this plug-in on your computer doesn't include the latest security updates. Flash cannot be used until you download an update from Adobe."`（“您计算机上的此插件版本不包含最新的安全更新。在从 Adobe 下载更新之前，无法使用 Flash。”）
> * `"Flash Player Update — Install latest version of Adobe Flash Player in order to continue watching."`（“Flash Player 更新——请安装最新版本的 Adobe Flash Player 以继续观看。”）

![阶段 1 实景（同序列真实诱导网页参照）：浏览器访问钓鱼域名的页面弹出伪造 Adobe Flash Player 过期更新提示窗，含红色 Flash 图标及 Update / Download Flash... 按钮，右下角叠加 REQUIRED 更新横幅。](../../../../assets/samples/macos/ref_lab_objsee_flash_dmg_lure.png)

#### 阶段 2：安装前置假系统管理员认证密码框

* **行为序列与强迫交互**：
  1. 依据同族行为参考，伪装安装器启动后弹出仿 macOS 原生系统锁形认证框（含锁图标、密码输入框及按钮），以“安装 Flash Player 需要授权更改”为名索取管理员/登录密码。
  2. 无论受害者输入的密码正确与否，安装流程均继续推进并在后台转入钥匙串读取与二次载荷释放。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 同族参考界面以「Adobe Flash Player 安装器想要进行更改。输入密码以允许此操作。」索取系统登录/管理员密码（本地二进制静态字符串未直出逐字弹窗句）。
>
> **【同行为序列参考界面文案】**
> * `"System Preferences wants to make changes. Type your password to allow this."`（“系统偏好设置想要进行更改。输入您的密码以允许此操作。”）

![阶段 2 实景（同序列前置密码框参照）：灰色系统模态弹窗，橙色挂锁图标，提示 System Preferences wants to make changes. Type your password to allow this.，下方为 Password 输入框与 OK 按钮。](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 3：后台窃密时的假兼容性报错掩护

* **行为序列与强迫交互**：
  1. 依据同族行为参考，后台实施信息采集与数据打包外传期间，前台故意弹出「兼容性问题 / 缺少组件或扩展」提示页，制造安装包在当前系统无法打开的假象，打消受害者疑虑。
* **真实诱骗原话 / 界面文案**：

> **【同行为序列参考界面文案】**
> * `"Please click the ▶ button on the top bar to continue."`（“请点击顶部栏中的 ▶ 按钮以继续。”）
> * `"The file couldn't be opened due to a compatibility issue. This usually happens when required components or extensions are missing."`（“由于兼容性问题，无法打开该文件。这通常发生在缺少所需组件或扩展时。”）
> * `"Launching the "Compatibility Wizard" with ▶ (or ⌘+R) will resolve the issue. It will automatically install the latest components and required extensions."`（“使用 ▶（或 ⌘+R）启动‘兼容性向导’将解决此问题。它将自动安装最新组件和所需扩展。”）

![阶段 3 实景（同序列退场掩护界面参照）：以 # 号边框排版的伪装提示页，提示点击顶部 ▶ 按钮或按 ⌘+R 启动 Compatibility Wizard 以解决组件缺失导致的兼容性报错。](../../../../assets/samples/macos/ref_lab_darktrace_fake_compat_error.png)

#### 阶段 4：钥匙串遍历、伪装持久化与二次载荷回连

* **行为序列与强迫交互**：
  1. 本地二进制实测确认，样本调用 `Security.framework` 中的 `_SecItemCopyMatching` 遍历读取钥匙串条目，并结合 `_getxattr`、`_sysctl`、IOKit 与 CoreServices 采集主机环境。
  2. 写入 `Library/LaunchDaemons/com[.]eset[.]esets_daemon[.]plist`（实际字节含拼写变异）冒充 ESET 安全厂商守护进程建立开机持久化驻留。
  3. 回连 `hxxp://api[.]mughthesec[.]com/ai` 上报主机与采集数据，并经 `hxxp://api[.]mughthesec[.]com/l` 端点配合内嵌 `unzip 1.01` 解包组件拉取、释放后续载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 身份与签名实测**：
  * 本地解包文件 `Mughthesec` 为 `2,700,424` 字节的 64 位 `x86_64` Mach-O（magic `cffaedfe07000001`）。
  * 完全未签名无公证：`signed=false`、`adhoc=false`、`entitlements=[]`、`certs=[]`。
* **关键导入符号、框架与字符串锚点**：
  ```text
  # 系统框架与符号导入
  /System/Library/Frameworks/Security[.]framework/Versions/A/Security
  _SecItemCopyMatching
  _getxattr
  _sysctl

  # 持久化路径与内嵌解包组件
  Library/LaunchDaemons/com[.]eset[.]esets_daeomon[.]plist  （注：实测字节含 esets 与 daeomon 变体拼写）
  unzip 1[.]01

  # 实测网络回连端点
  hxxp://api[.]mughthesec[.]com/ai
  hxxp://api[.]mughthesec[.]com/l
  ```
* **静态取证边界说明**：上述钥匙串 API、LaunchDaemon 伪装路径、未签名状态、内嵌 `unzip` 组件与 `api[.]mughthesec[.]com` 端点均由本地二进制字节直接证实；假 Flash 安装界面、假密码框逐字文案、`osascript` 弹窗及 `api[.]simplyeapps[.]com` / `com.FlashPlayer` 等表述属于早期档案或同族参考信息，未在本地二进制明文字符串中直接复现。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本地单包实测独立剖析档案（关联专题：`wiki/[密码框诱导] Credential Phishing/[密码框诱导] Credential Phishing.md`，无外部独立网页报告 URL）
* **真实下载样本**：
  * Objective-See 本地归档样本，主载荷完整 SHA-256：`939bba329de7b21b04704bd6832951f94ef98116cb46c72dbf6d2053d892d6ba`
  * 样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/OSX.Mughthesec_939bba329de7_Mughthesec.zip`
  * 样本总库路径（解包载荷）：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/OSX.Mughthesec_939bba329de7b21b.bin`
  * 本地解包路径：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\939bba329de7b21b\Mughthesec`
