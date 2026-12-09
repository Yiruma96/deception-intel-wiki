# [sample] GoStealer-DoH（77938e7d）：7.73 MB 未签名 Go 语言 macOS 窃密器与 DNS-over-HTTPS 隐蔽解析架构

* **攻击类型**：macOS 权限绕过与隐蔽窃密 · 未签名 Go 原生 Mach-O 载荷 + 冷启动绕过与 DoH 隐蔽解析框架
* **活跃时间与地区**：2025–2026 年 · 地区与具体感染规模未披露（面向 macOS `x86_64` 桌面环境）
* **涉事软件与样本**：恶意家族 `GoStealer-DoH` · 载荷形态 `Mach-O x86_64`（`7,731,824` 字节） · 无代码签名与权限声明（`signed=false`, `adhoc=false`, `entitlements=[]`, `certs=[]`） · 链接系统框架 `Security.framework` · 核心 Mach-O 载荷 SHA-256 `77938e7d01bf97cf19e7ab0be0f81a366ad5d2e8ccbae332f69383fb641ed1a4` · 外层归档 SHA-256 `e1d11ab35c65fca08aa72f0e720275aff153a781faa51c1e64059e682477583e` · 本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/GoStealer-DoH_77938e7d01bf_77938e7d01bf97cf19e7ab0be0f81a366ad5d2e8ccbae332f69383fb641ed1a4.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/GoStealer-DoH_77938e7d01bf97cf.macho`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：未签名大体积 Go 二进制投递与冷启动放行诱导

* **行为序列与强迫交互**：
  1. 攻击者投递一个体积达 `7,731,824` 字节（`7.73 MB`）的未签名 `x86_64` Go 语言 Mach-O 可执行文件，利用 Go 静态编译产物体积较大、字符串高度混杂的特性降低传统静态特征检测的可见性。
  2. 由于样本无有效 Apple 开发者签名（`signed=false`、`certs=[]`），直接运行会触发 macOS Gatekeeper 拦截；样本在行为档案中关联冷启动错误门控（`ERROR_GATE`）与系统「隐私与安全性」设置引导模式，迫使用户前往系统设置点击「仍要打开」以完成人工放行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（本地静态字节核验显示 `high_value_strings` 与 `urls` 均为空，未从二进制明文中提取到具体的报错弹窗文本）。

![阶段 1 实景（系统机制参照）：macOS 系统设置「隐私与安全性」面板中的未验证开发者应用拦截提示及「Open Anyway（仍要打开）」人工放行界面参照](../../assets/samples/macos/ref_official_apple_privacy_security_pane.png)

#### 阶段 2：系统安全框架加载与主机指纹/信任策略探测

* **行为序列与强迫交互**：
  1. 样本启动后动态链接系统框架 `/System/Library/Frameworks/Security[.]framework/Versions/A/Security`，具备与系统安全上下文、钥匙串及证书信任体系交互的底层能力。
  2. 二进制符号表显示其导入 `_golang.org/x/sys/unix.SysctlRaw` 与 `_crypto/x509/internal/macos.SecTrustSettingsPolicy`，用于采集宿主系统内核硬件指纹参数并处理 macOS 系统证书信任设置策略。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：DoH 隐蔽解析与运行期数据外传准备

* **行为序列与强迫交互**：
  1. 样本导入 `_net/http/httptrace..inittask` 以支撑细粒度 HTTP 会话追踪；初始分析记录其采用 HTTPS DNS-over-HTTPS（DoH）查询模板（`hxxps://%s%s?name=%s&type=A`）动态解析回传端点以规避传统明文 DNS 审计，但本地静态磁盘字节核验未发现明文硬编码的 DoH 完整 URL 或 C2 域名，表明解析端点可能在运行期动态拼接或解密生成。
  2. 初始威胁标签将其关联至浏览器凭据与加密钱包窃密（`browser_or_wallet_theft`）及 `b64_gzip_loader` 能力特征，具体运行期弹窗或外传目标依赖动态沙箱执行进一步验证。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 二进制与签名状态**：
  * 64 位 `x86_64` Mach-O（Magic `cffaedfe07000001`），总大小 `7,731,824` 字节；外层 ZIP 仅包含单一 `.macho` 成员，无嵌套脚本或附带文档。
  * 代码签名检查：`signed=false`、`adhoc=false`、`entitlements=[]`、`certs=[]`，属于完全未签名的 Go 原生二进制。
* **关键导入符号与系统框架依赖**：
  * 动态链接框架：`/System/Library/Frameworks/Security[.]framework/Versions/A/Security`
  * Go 运行时与系统交互符号：
    * `_net/http/httptrace..inittask`（HTTP 请求链路追踪初始化）
    * `_crypto/x509/internal/macos.SecTrustSettingsPolicy`（macOS X.509 信任策略读取）
    * `_golang.org/x/sys/unix.SysctlRaw`（底层 `sysctl` 系统信息与硬件指纹读取）
* **静态可见性边界**：
  * 静态字符串与 URL 抽取结果为空（`high_value_strings=[]`、`urls=[]`），无明文 C2 域名或 DoH 服务器地址暴露在静态数据段中。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部权威网页报告（本案基于在野捕获样本本地静态逆向与二进制实证归档）
* **真实下载样本**：
  * 来源池：`live_malwarebazaar`（MalwareBazaar 在野捕获 macOS 样本）
  * 核心 Mach-O SHA-256：`77938e7d01bf97cf19e7ab0be0f81a366ad5d2e8ccbae332f69383fb641ed1a4`
  * 外层归档 SHA-256：`e1d11ab35c65fca08aa72f0e720275aff153a781faa51c1e64059e682477583e`
  * 本地样本总库路径：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/GoStealer-DoH_77938e7d01bf_77938e7d01bf97cf19e7ab0be0f81a366ad5d2e8ccbae332f69383fb641ed1a4.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/GoStealer-DoH_77938e7d01bf97cf.macho`
