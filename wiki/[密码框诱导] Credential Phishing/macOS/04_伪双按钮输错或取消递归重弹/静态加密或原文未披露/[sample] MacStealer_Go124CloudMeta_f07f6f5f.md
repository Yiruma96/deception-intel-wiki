# [sample] MacStealer_Go124CloudMeta_f07f6f5f（9.33 MB Go 1.24 编译 macOS 凭据窃密与驻留载荷实样剖析）

* **攻击类型**：密码框诱导（Credential Phishing） · Go 1.24 静态编译 macOS 原生窃密载荷（关联开发者/云端节点凭据窃取、`LaunchAgents` 持久化与同族假系统密码框诱骗链）
* **活跃时间与地区**：2025–2026 年（MalwareBazaar 在野捕获归档） · macOS 桌面及云端 CI/CD 构建节点（未限定特定国家或地区；单包实样档案未披露具体感染规模与涉案金额）
* **涉事软件与样本**：
  * **恶意家族**：`CloudMeta-GoStealer`（关联 `Aurora Stealer` / `MacStealer` Go 语言窃密家族）
  * **载荷形态与签名**：`Mach-O x86_64`（`9,329,040` 字节，Go 1.24 编译，无签名、非 Ad-Hoc，`signed=false`、`adhoc=false`、`entitlements=[]`、无签名证书链）
  * **关联行为与归档标记**：原归档记录标注多云元数据探测（AWS `169.254.169.254`、阿里云 `100.100.100.200`、Azure `vmId`、GCP `metadata/v1/id`）、浏览器/钱包窃取与 `launchd` 驻留；内层二进制静态直接检出 `Security.framework`、`CoreFoundation`、`launchctl`、`Library/LaunchAgents` 及 4 段截断 `hxxps://` 片段（`hxxps://L`、`hxxps://H9`、`hxxps://E1`、`hxxps://H`，完整 C2 端点于运行期组装）
  * **核心载荷 SHA-256**：`f07f6f5f19c960fb6d7e0617624cc2d309ac80875bd26987d2c309c434e181f7`（外层 ZIP 归档 SHA-256：`373b30d55251aedd4a65f9613f0118295c98a9155665a157c3c7cb4db96dd83a`）
  * **本地样本总库路径**：
    * 原始归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/CloudMeta-GoStealer_f07f6f5f19c9_f07f6f5f19c960fb6d7e0617624cc2d309ac80875bd26987d2c309c434e181f7.zip`
    * 脱壳载荷：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/CloudMeta-GoStealer_f07f6f5f19c960fb.macho`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：开发者工具/破解软件侧载投递与大体积 Go 载荷落地

* **行为序列与强迫交互**：
  1. 样本以破解软件或开发者工具包形态侧载投递，外层 ZIP 归档内包含单一 `9,329,040` 字节（约 9.33 MB）的 64 位 `x86_64` Go 1.24 Mach-O 二进制。
  2. 载荷无任何 Apple 开发者签名及 `entitlements` 权限声明（`signed=false`），仅链接 `CoreFoundation` 与 `Security.framework` 而不链接 `AppKit`，首次运行后不展示任何常规软件主界面。
* **真实诱骗原话 / 界面文案**：本样本静态字节中未暴露投递页或引导界面文案。

#### 阶段 2：纯 Go 静态编译规避与系统 TLS/主机环境初始化

* **行为序列与强迫交互**：
  1. 恶意程序利用 Go 1.24 静态链接产出的 9.33 MB 大体积与 `8,911` 个符号淹没常规小特征，且 Objective-C 类表与方法表完全为空（`objc_classes=[]`、`objc_methods=[]`），借此规避依赖 AppKit/ObjC 符号的静态检查。
  2. 启动后调用 `_crypto/x509.initSystemRoots` 与 `_crypto/x509.internal/macos.SecTrustSettingsPolicy` 初始化系统根证书与 macOS 信任策略以接管 TLS 通信，并通过 `_net.getSystemNSS` 与 `sysctl` 采集本机网络及系统指纹。
* **真实诱骗原话 / 界面文案**：本阶段为静默运行期初始化，无用户可见界面文案。

#### 阶段 3：同族假系统密码弹窗诱导与报错重弹序列（同序列动态行为参考）

* **行为序列与强迫交互**：
  1. 在 `9.33 MB` Go 二进制静态字符串表中未直接露出界面文本（配置与弹窗文案于运行期拼接或解密）；依据 `MacStealer` 家族公开动态行为特征，载荷在后台准备完毕后可拉起伪造系统认证窗口索要 macOS 登录密码。
  2. 对话框初态模拟真实 macOS `SecurityAgent` 认证框保留「Cancel / OK」伪双按钮以降低用户防备，点击取消会触发循环重弹；当用户输入错误口令或留空提交时，界面切换为递进报错提示框迫使用户输入真实开机密码。
* **真实诱骗原话 / 界面文案**：

> **【同族同序列参考界面文案（提取自同行为序列实景参照图）】**
> * 初态授权弹窗：`"com.apple.audio.driver2 wants to make changes."`（com.apple.audio.driver2 想要进行更改。） / `"Enter your password to allow this."`（输入您的密码以允许此操作。）
> * 递进报错弹窗：`"Incorrect password. Please try again. (4/10)"`（密码不正确。请重试。(4/10)）

![阶段 3 实景（同序列参考 · 初态）：保留 Cancel 与 OK 伪双按钮的高仿 macOS 系统授权弹窗（画面实景：锁图标旁显示“com.apple.audio.driver2 wants to make changes.”与“Enter your password to allow this.”，用户名已填 user，密码框为空，底部有 Cancel 与 OK 按钮）](../../../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

![阶段 3 实景（同序列参考 · 递进报错态）：本地验密失败后的 System Preferences 风格重输提示框（画面实景：灰色标题栏显示 System Preferences，橙色挂锁图标旁提示“Incorrect password. Please try again. (4/10)”，下方为蓝色边框密码输入框与蓝色 Continue 按钮）](../../../../assets/samples/macos/ref_lab_datadog_syspref_pwd_retry_step2.png)

#### 阶段 4：凭据窃取、`LaunchAgents` 持久化与 HTTPS 外传

* **行为序列与强迫交互**：
  1. 依据原归档威胁特征记录，木马运行期面向本地终端及云端 CI/CD 构建机搜集浏览器凭据、钥匙串、加密钱包、环境变量以及公有云元数据（记录标注涵盖 AWS、阿里云、Azure、GCP 元数据接口），同时通过 `launchctl` 向 `Library/LaunchAgents` 写入 plist 实现重启持久化驻留。
  2. 采集数据经内部加密封装后通过 Go HTTPS 栈外传（静态二进制中仅残留 4 段截断 `hxxps://` 片段，完整远端端点需动态抓包获取）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 二进制结构与符号统计**：
  * 本地解包核验的内层文件 `f07f6f5f19c960fb6d7e0617624cc2d309ac80875bd26987d2c309c434e181f7.macho` 体积为 `9,329,040` 字节，魔数 `cffaedfe07000001`（64 位 `x86_64` Mach-O），`17 ncmds`、`8,911` 个符号，`signed=false`、`adhoc=false`、`entitlements=[]`。
  * 仅链接 `/System/Library/Frameworks/Security.framework/Versions/A/Security` 与 `CoreFoundation`，`objc_classes` 与 `objc_methods` 为空。
* **实测关键导入符号与字符串锚点**：
  * Go TLS 与系统根证书初始化及网络系统探测符号：
    ```text
    _crypto/x509.initSystemRoots
    _crypto/x509.internal/macos.SecTrustSettingsPolicy
    _net.getSystemNSS
    sysctl
    ```
  * 实测明文持久化路径锚点与截断 HTTPS 片段（完整 C2 与 UI 文案受编译封装影响需运行期动态还原）：
    ```text
    launchctl
    Library/LaunchAgents
    hxxps://L   hxxps://H9   hxxps://E1   hxxps://H
    ```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：暂无新增独立外部网页报告（本篇为在野单包实样逆向剖析，关联母事件归档：`wiki/[密码框诱导] Credential Phishing/[密码框诱导] Credential Phishing.md`）。
* **真实下载样本**：
  * 来源池：`MalwareBazaar`
  * 完整 SHA-256：`f07f6f5f19c960fb6d7e0617624cc2d309ac80875bd26987d2c309c434e181f7`
  * 本地样本总库路径：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/CloudMeta-GoStealer_f07f6f5f19c9_f07f6f5f19c960fb6d7e0617624cc2d309ac80875bd26987d2c309c434e181f7.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/CloudMeta-GoStealer_f07f6f5f19c960fb.macho`
