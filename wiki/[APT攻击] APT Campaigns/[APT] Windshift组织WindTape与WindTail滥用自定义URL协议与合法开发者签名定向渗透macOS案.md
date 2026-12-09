# [APT] Windshift组织WindTape与WindTail滥用自定义URL协议与合法开发者签名定向渗透macOS案

* **攻击类型**：国家级 APT macOS 定向间谍渗透（鱼叉网页联动 Safari 自动解压 + 自定义 URL Scheme `CFBundleURLSchemes` 静默唤醒 + 有效 Apple Developer ID 签名绕过 Gatekeeper + 系统守护进程 `lsd` 名称伪装与登录项持久化）
* **活跃时间与地区**：具体起止年份未在既有归档中披露（Objective-See 公开样本归档长期追踪） · 中东地区政府机构及高价值人物目标（macOS 终端） · 具体受害人数与涉案规模未在归档中披露
* **涉事软件与样本**：
  * **威胁组织**：`Windshift`（中东政府及高价值目标定向间谍组织）
  * **恶意家族与载荷**：`WindTail`、`WindTape`（实样路径 `WindTape/lsd.app/Contents/MacOS/lsd`，`78,704` 字节 64 位 `x86_64` AppKit Mach-O）
  * **代码签名与 Bundle 标识**：
    * 有效苹果开发者证书：`Developer ID Application: Caren Van (4F9G49SUXB)`（完整证书链：`Apple Certification Authority` → `Developer ID Certification Authority` → `Developer ID Application: Caren Van (4F9G49SUXB)`）
    * `signing_id` / `CFBundleIdentifier`：`lock.com.lsd`（借用 macOS 系统 LaunchServices 守护进程名 `lsd` 伪装；原档案记载随包图标名 `ACR_App` 与 `Main.storyboardc` 隐蔽入口）
  * **样本哈希与本地样本总库路径**：
    * 核心载荷 `lsd` SHA-256：`7677fa6c8c0739ae3bdd53332df4f045e273dfe7a1fddbc32b4fefc4cad16ed3`
    * 归档包 `WindTape.zip` SHA-256：`19fdeeb20ceffead1f71b14af95f5ca0d64e23ac7587d3a40afb9d71b72435cc`
    * 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/WindTape-Windshift_7677fa6c8c07_WindTape.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/WindTape-Windshift_7677fa6c8c0739ae.bin`（另存解包实体路径：`诱骗类调研wiki/corpus/samples/unpacked/7677fa6c8c0739ae/lsd`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：鱼叉网页诱导下载与 Safari 自动解压投递

* **行为序列与强迫交互**：
  1. Windshift 威胁行为体向中东地区政府及高价值目标投递定向鱼叉链接，诱导受害者在 macOS Safari 浏览器中打开伪装的钓鱼页面。
  2. 钓鱼页面触发下载打包有恶意 `.app`（如 `WindTape` / `lsd.app` / `WindTail`）的 `.zip` 压缩包，利用 macOS Safari 默认开启“下载后打开安全文件”自动解压归档的特性，使 `.app` 在无需用户手动解压的情况下直接落入本地下载目录并被 LaunchServices 注册其 `Info.plist` 中声明的自定义 URL Scheme（`CFBundleURLSchemes`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：自定义 URL Scheme 无双击唤醒与合法 Developer ID 绕过 Gatekeeper

* **行为序列与强迫交互**：
  1. 钓鱼页面随即通过网页跳转拉起对应的自定义 URL 协议，由系统自动唤醒从未被用户主动双击过的恶意 `.app` 载荷（`WindTail` / `WindTape`），规避“用户必须手动打开下载应用”的传统执行路径。
  2. 载荷 `lsd.app` 携带真实有效的苹果开发者证书 `Developer ID Application: Caren Van (4F9G49SUXB)`，且二进制命名为 `lsd`（`signing_id=lock.com.lsd`）冒充系统 LaunchServices 守护进程，从而顺利绕过 Gatekeeper 未签名拦截并降低人工核查警惕。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（恶意二进制中未提取到独立诱导弹窗文案）。

#### 阶段 3：AppKit 窗口静默隐藏与登录项持久化

* **行为序列与强迫交互**：
  1. `lsd` 启动后通过 AppKit 应用代理回调（`applicationWillHide:`、`applicationDidHide:`、`applicationWillUnhide:`）保持界面隐匿与后台驻留，不向受害者展示明显交互窗口。
  2. 载荷调用系统文件列表 API `_LSSharedFileListCreate`、`_LSSharedFileListInsertItemURL` 及 `_kLSSharedFileListSessionLoginItems` 将自身写入当前用户会话登录项（Login Items），确保持久化开机自启。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：同步网络下载二阶段载荷与子进程执行

* **行为序列与强迫交互**：
  1. 驻留后的载荷调用 Objective-C 同步 HTTP 接口 `sendSynchronousRequest:returningResponse:error:` 向远端拉取后续指令或二阶段间谍载荷（如关联同族 `WindTail` 后门组件）。
  2. 通过导入的 `_OBJC_CLASS_$_NSTask` 拉起外部子进程执行系统命令或后续窃密阶段，完成对目标 macOS 终端的静默持久化监控与数据窃取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 签名链与系统服务名伪装（`lsd` 实样 `7677fa6c`）**：
  * `WindTape/lsd.app/Contents/MacOS/lsd` 为 `78,704` 字节 64 位 Mach-O 可执行文件（`signing_id=lock.com.lsd`），证书链完整可验：
    `Apple Certification Authority` → `Developer ID Certification Authority` → `Developer ID Application: Caren Van (4F9G49SUXB)`。
  * 二进制内嵌 Apple plist DTD 与证书吊销校验 URL（`http://crl[.]apple[.]com/root[.]crl0`、`http://ocsp[.]apple[.]com/ocsp-devid010`）。
* **持久化、子进程拉起与网络通信符号清单**：
  * **登录项持久化 API**：`_LSSharedFileListCreate`、`_LSSharedFileListInsertItemURL`、`_kLSSharedFileListSessionLoginItems`
  * **子进程与同步下载 API**：`_OBJC_CLASS_$_NSTask`、`sendSynchronousRequest:returningResponse:error:`
  * **AppKit 隐身驻留回调**：`applicationWillHide:`、`applicationDidHide:`、`applicationWillUnhide:`
* **边界说明**：本地提取单文件 `lsd` 的静态字符串仅保留 plist DTD 与 Apple CRL/OCSP 系统地址，自定义 URL Scheme 字符串、C2 域名及窃密指令路径未在该二进制明文中出现，属整包 `Info.plist` / 运行期与同族 `WindTape`/`WindTail` 关联行动特征。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立新增网页全文（本档案依据原旧档案及本地 Objective-See 归档样本静态逆向整理）
* **真实下载样本**：
  * `WindTape/lsd.app`（`lsd`）| SHA-256：`7677fa6c8c0739ae3bdd53332df4f045e273dfe7a1fddbc32b4fefc4cad16ed3`（`WindTape.zip` SHA-256：`19fdeeb20ceffead1f71b14af95f5ca0d64e23ac7587d3a40afb9d71b72435cc`）| 来源：`Objective-See` | 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/WindTape-Windshift_7677fa6c8c07_WindTape.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/WindTape-Windshift_7677fa6c8c0739ae.bin`（另存解包实体路径：`诱骗类调研wiki/corpus/samples/unpacked/7677fa6c8c0739ae/lsd`）
