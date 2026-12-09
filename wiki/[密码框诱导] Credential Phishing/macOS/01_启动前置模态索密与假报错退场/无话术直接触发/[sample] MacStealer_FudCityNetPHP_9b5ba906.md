# [sample] MacStealer_FudCityNetPHP_9b5ba906（36 KB 极简 macOS 双域 PHP 回传窃密加载器实样剖析）

* **攻击类型**：密码框诱导（Credential Phishing） · macOS 一阶段极简双域 PHP 静默加载器与同族二阶段假系统授权密码框窃密链
* **活跃时间与地区**：2025–2026 年（MalwareBazaar 在野捕获归档） · macOS 桌面平台（未限定特定国家或地区；单包实样档案未披露具体感染规模与涉案金额）
* **涉事软件与样本**：
  * **恶意家族**：`MacStealer-FudCity`（归属 `MacStealer` 窃密家族链）
  * **载荷形态与签名**：`Mach-O x86_64` 裸二进制（`36,072` 字节，无签名、非 Ad-Hoc，`signed=false`、`adhoc=false`、`entitlements=[]`、无签名证书链）
  * **C2 回连与下发端点**：主用端点 `hxxps://fudcitydelivers[.]com/net.php`（含地下免杀暗语 `fud`）、故障切换备用端点 `hxxps://sctemarkets[.]com/net.php`
  * **伪装网络指纹**：内置跨平台浏览器 `User-Agent` 字符串 `Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 ... Chrome/83.0.4103.61`
  * **核心载荷 SHA-256**：`9b5ba906608c74877edb7937e0a32bb09b22689d66700a64bf0237a26249a695`（原归档声明 SHA-256：`aa9f6aa322c0b565885f1c7ffb84a68079e2f13aee89c9799d9f45936de475de`）
  * **本地样本总库路径**：
    * 原始归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/MacStealer-FudCity_9b5ba906608c_9b5ba906608c74877edb7937e0a32bb09b22689d66700a64bf0237a26249a695.zip`
    * 脱壳载荷：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/MacStealer-FudCity_9b5ba906608c7487.macho`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装下载投递与一阶段极简载荷落地

* **行为序列与强迫交互**：
  1. 攻击者通常借助虚假软件下载站或破解工具诱导用户下载落盘，本实样本体为仅 `36,072` 字节（约 36 KB）的 64 位 `x86_64` Mach-O 裸二进制，极简体积用以降低一阶段载荷的静态扫描暴露面。
  2. 该样本无 Apple 开发者签名及公证信息（`signed=false`、`adhoc=false`），首次运行需依赖用户绕过 Gatekeeper 拦截（如右键「打开」或清除隔离属性）后启动。
* **真实诱骗原话 / 界面文案**：本 36 KB 一阶段静默加载器静态字节中未包含界面诱导文字。

#### 阶段 2：静默双域 PHP 轮询与下一阶段载荷拉取执行

* **行为序列与强迫交互**：
  1. 加载器启动后不展示任何可见窗口，直接通过链接的 `libcurl.4` 接口（`_curl_easy_init` → `_curl_easy_setopt` → `_curl_easy_perform`）向硬编码的 PHP 控制端发起请求，并以伪造的 Windows Chrome 83 `User-Agent` 掩盖真实 macOS 客户端指纹。
  2. 主用端点 `hxxps://fudcitydelivers[.]com/net.php` 不可达时，程序自动故障切换至备用端点 `hxxps://sctemarkets[.]com/net.php`；拉取到远端下发的后续脚本或可执行载荷后，立即经 `_system()` 交由 shell 执行下一阶段窃密任务。
* **真实诱骗原话 / 界面文案**：本阶段为后台静默网络拉取与命令执行，无前台界面交互文字。

#### 阶段 3：同族二阶段假系统授权密码框交互序列（同序列动态行为参考）

* **行为序列与强迫交互**：
  1. 本 36 KB 文件静态阶段无任何 UI 框架链接（`objc_classes=[]`、`objc_methods=[]`）；依据 `MacStealer` 家族已证实的二阶段动态行为链，其后续拉取的主载荷会在受害者桌面弹出高仿 macOS `SecurityAgent` / 系统偏好设置认证窗口，索取本机开机登录密码。
  2. 对话框初态刻意保留「Cancel」与「OK」双按钮以降低用户戒心，但点击取消会被循环拦截重弹；若用户留空或输入虚假口令，后台经本地验密失败后将界面切换为递进报错态（如提示密码错误与尝试次数上限），持续迫使受害者交出真实管理员密码。
* **真实诱骗原话 / 界面文案**：

> **【同族同序列参考界面文案（提取自同行为序列实景参照图）】**
> * 初态授权弹窗：`"com.apple.audio.driver2 wants to make changes."`（com.apple.audio.driver2 想要进行更改。） / `"Enter your password to allow this."`（输入您的密码以允许此操作。）
> * 递进报错弹窗：`"Incorrect password. Please try again. (4/10)"`（密码不正确。请重试。(4/10)）

![阶段 3 实景（同序列参考 · 初态）：保留 Cancel 与 OK 伪双按钮的高仿 macOS 系统授权弹窗（画面实景：锁图标旁显示“com.apple.audio.driver2 wants to make changes.”与“Enter your password to allow this.”，用户名已填 user，密码框为空，底部有 Cancel 与 OK 按钮）](../../../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

![阶段 3 实景（同序列参考 · 递进报错态）：本地验密失败后的 System Preferences 风格重输提示框（画面实景：灰色标题栏显示 System Preferences，橙色挂锁图标旁提示“Incorrect password. Please try again. (4/10)”，下方为蓝色边框密码输入框与蓝色 Continue 按钮）](../../../../assets/samples/macos/ref_lab_datadog_syspref_pwd_retry_step2.png)

#### 阶段 4：窃密数据经同一双域 PHP 端点外传

* **行为序列与强迫交互**：
  1. 后续阶段在获取系统口令后提取本机钥匙串、浏览器凭据及加密钱包等敏感资产（持久化与具体窃密清单由二阶段载荷承担，超出本 36 KB 一阶段二进制的静态可见边界）。
  2. 收集结果同样通过 `net.php` 对应的双域故障切换通道 POST 回传至攻击者控制端。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **极简 Mach-O 结构与无签名边界**：
  * 本地解包核验的内层文件 `9b5ba906608c74877edb7937e0a32bb09b22689d66700a64bf0237a26249a695.macho` 体积精确为 `36,072` 字节，魔数为 `cffaedfe07000001`（64 位小端 `x86_64` Mach-O），共 `17 ncmds`、`46` 个符号，无签名、无 Ad-Hoc 标识且无签名证书链。
  * `objc_classes`、`objc_methods` 及 AppKit/Cocoa UI 框架依赖均为空，证实其作为纯粹的一阶段下载执行加载器，将界面诱骗与窃密逻辑解耦至远端下发的下一阶段载荷。
* **导入符号与网络回连特征**：
  * 链接动态库 `libcurl.4`，直接导入以下符号构成经典「下载—执行」加载链：
    ```text
    _curl_easy_init -> _curl_easy_setopt -> _curl_easy_perform -> _curl_easy_cleanup -> _system
    ```
  * 二进制明文段内嵌双备选 PHP 控制端与跨平台伪造 User-Agent：
    ```text
    hxxps://fudcitydelivers[.]com/net.php
    hxxps://sctemarkets[.]com/net.php
    Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 ... Chrome/83.0.4103.61
    ```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：暂无新增独立外部网页报告（本篇为在野单包实样逆向剖析，关联母事件归档：`wiki/[密码框诱导] Credential Phishing/[密码框诱导] Credential Phishing.md`）。
* **真实下载样本**：
  * 来源池：`MalwareBazaar`
  * 完整 SHA-256：`9b5ba906608c74877edb7937e0a32bb09b22689d66700a64bf0237a26249a695`
  * 本地样本总库路径：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/MacStealer-FudCity_9b5ba906608c_9b5ba906608c74877edb7937e0a32bb09b22689d66700a64bf0237a26249a695.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/MacStealer-FudCity_9b5ba906608c7487.macho`
