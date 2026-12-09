# [sample] macOS 2026-12-06 Poseidon Stealer 伪装 DocSend 安装器（371 KB 原生 ARM64 Mach-O 实样）

* **攻击类型**：密码框诱导（Credential Phishing） · macOS 商业文档平台 `DocSend` 安装器伪装投递、前置系统密码框索密、`Security.framework` 钥匙串调用及伪造 Apple 软件更新 `User-Agent` 外传
* **活跃时间与地区**：2026 年 12 月 6 日（MalwareBazaar 实时捕获，与同日 Go 编译变体 `f9260b6f` 构成双技术栈同步投递） · macOS Apple Silicon（ARM64）平台（主要面向创投、法务与 Web3 商业路演用户） · 原旧档案未披露具体感染数量与涉案总金额
* **涉事软件与样本**：原始载荷 `docsendinstaller_update09cc_9a30421a755d.macho`（`370,960` 字节 64 位原生 ARM64 Mach-O，`0xcffaedfe` / `cputype=0x0100000c`，Rust 运行时混编 Objective-C）；伪装标识 `com.docsendinstaller.update.09cc`（`adhoc=true`，无开发者证书链与 entitlements）；恶意家族 `PoseidonStealer`（`PoseidonStealer-ObjC-ARM64-MachO`）；动态链接 `/System/Library/Frameworks/Security.framework/Versions/A/Security`、`CoreFoundation`、`Foundation`、`libobjc.A`；既有分析记录伪造 `User-Agent: com.apple.SoftwareUpdate/1.0`；SHA-256 `9a30421a755d23c6df57dd0d4af6d3526fc6dbb9f34638f82cd1bfeefefa296c`；样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/PoseidonStealer-ObjC-ARM64-MachO_9a30421a755d_9a30421a755d23c6df57dd0d4af6d3526fc6dbb9f34638f82cd1bfeefefa296c.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/PoseidonStealer-ObjC-ARM64-MachO_9a30421a755d23c6.macho`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冒充商业文档分享平台 `DocSend` 更新器投递并绕过 Gatekeeper

* **行为序列与强迫交互**：
  1. 攻击者瞄准创投、法务与 Web3 商业路演场景常用的文档分享服务 `DocSend`，将商业计划书或合同审阅更新包装为 `docsendinstaller_update09cc`，并将 `CodeDirectory` 标识设为 `com.docsendinstaller.update.09cc`。
  2. 因为该二进制仅使用 Ad-hoc 签名（无合法 Apple Developer 证书链），首次运行会触发 macOS Gatekeeper 拦截，攻击者借文档预览/更新迫切性诱导受害者执行右键“打开”等操作绕过限制启动程序。
* **真实诱骗原话 / 界面文案**：原文与静态二进制未直接暴露前置落地页宣传文案（仅签名元数据含 `com.docsendinstaller.update.09cc`）。

#### 阶段 2：启动前置模态假密码框索密与身份验证诱骗

* **行为序列与强迫交互**：
  1. 程序通过 `_sysctlbyname` 采集机型与运行环境指纹，并借助 `_ptrace` 实施反调试对抗，随后调用 `_posix_spawnp` 整套子进程派生与管道重定向 API 启动外部任务。
  2. 按 `Poseidon Stealer` 家族链路，安装器在未呈现任何真实文档之前即于前台弹出仿冒系统认证的模态密码框，借安装更新或文档加密身份校验为由套取 macOS 开机口令。
* **真实诱骗原话 / 界面文案**：本样本行为字符串经编译期加密无法静态直读；同家族前置 `System Preferences` 模态密码框实测界面文案参见下方参照图。

> **【同家族前置模态索密参照界面实景文案（见图 1）】**
> * 弹窗提示：`"System Preferences wants to make changes."`（系统偏好设置想要进行更改。）
> * 辅助说明：`"Type your password to allow this."`（键入您的密码以允许此操作。）
> * 输入框占位符与按钮：`"Password"`（密码） / `"OK"`（好）

![阶段 2 实景（同家族同行为序列参照）：灰色系统弹窗配橙色挂锁图标的 System Preferences 模态密码框](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 3：钥匙串窃密、伪装系统更新流量外传与假兼容性报错退场

* **行为序列与强迫交互**：
  1. 二进制直接动态链接苹果原生 `Security.framework`，并在 Objective-C 类中实现 `URLSession:didBecomeInvalidWithError:` 与 `authenticationMethod` 以接管 TLS 会话及证书挑战。
  2. 既有分析记录表明，程序收集钥匙串、浏览器凭据与钱包数据后，在 `NSURLRequest` 发起 C2 回传时将 HTTP `User-Agent` 伪造为苹果官方软件更新客户端 `com.apple.SoftwareUpdate/1.0`，以混入正常系统更新流量。
  3. 窃密数据外传完成后，同行为序列样本于前台抛出伪造的“版本不兼容/缺少组件”提示界面，消除受害者对程序无正常文档界面的怀疑。
* **真实诱骗原话 / 界面文案**：本样本假报错提示页面文案未在静态字符串中直接暴露；同行为序列退场掩护兼容性报错页实景文案参见下方参照图。

> **【同行为序列退场掩护参照界面实景文案（见图 2）】**
> * 顶部提示：`"Please click the ▶ button on the top bar to continue."`（请点击顶栏的 ▶ 按钮以继续。）
> * 错误说明：`"The file couldn't be opened due to a compatibility issue. This usually happens when required components or extensions are missing."`（由于兼容性问题，无法打开该文件。这通常发生在缺少所需组件或扩展程序时。）
> * 诱导修复指引：`"Launching the "Compatibility Wizard" with ▶ (or ⌘+R) will resolve the issue. It will automatically install the latest components and required extensions."`（使用 ▶（或 ⌘+R）启动“兼容性向导”将解决此问题。它将自动安装最新组件和所需扩展程序。）

![阶段 3 实景（同行为序列参照）：白底假兼容性报错提示页，诱导按 ▶ 或 ⌘+R 运行兼容性向导](../../../../assets/samples/macos/ref_lab_darktrace_fake_compat_error.png)

---

### 真实样本静态逆向与代码对抗特征

* **ARM64 异构混编架构与 Ad-hoc 签名**：
  * 原生 64 位小端 ARM64 Mach-O（魔数 `0xcffaedfe` / `cffaedfe0c000001`，`cputype=0x0100000c`），体积 `370,960` 字节，检测出 `Rust` 运行时与 Objective-C 混编特征。
  * `CodeDirectory` 实测：`signed=true`、`adhoc=true`、`signing_id=com.docsendinstaller.update.09cc`，证书数组与 entitlements 均为空。
* **进程派生、反调试与系统框架符号实测**：
  * 动态链接框架：`CoreFoundation`、`Foundation`、`/System/Library/Frameworks/Security.framework/Versions/A/Security`、`libobjc.A`。
  * 导入系统调用与反调试/指纹原语：
    ```text
    _posix_spawnp
    _posix_spawn_file_actions_adddup2 / _posix_spawn_file_actions_init / _posix_spawn_file_actions_destroy
    _posix_spawnattr_setflags / _posix_spawnattr_setpgroup / _posix_spawnattr_setsigdefault
    _ptrace
    _sysctlbyname
    ```
  * Objective-C 网络会话方法：`URLSession:didBecomeInvalidWithError:`、`authenticationMethod`。
* **既有分析记录与静态边界说明**：
  * 既有静态记录提及 `com[.]docsendinstaller[.]update[.]09cc`、`User-Agent`、`com[.]apple[.]SoftwareUpdate/1[.]0` 与 `NSHTTPURLResponse`；而在对落盘二进制进行标准可读串提取时，除 `Security.framework` 动态链接路径外，其余明文 URL、HTTP User-Agent 及弹窗文本均经编译期加密而未以明文形式留存，具体网络外传包头与弹窗渲染细节需结合动态抓包及沙箱执行验证。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MalwareBazaar 样本归档（docsendinstaller_update09cc_9a30421a755d.macho）](https://bazaar.abuse.ch/sample/9a30421a755d23c6df57dd0d4af6d3526fc6dbb9f34638f82cd1bfeefefa296c)
* **真实下载样本**：
  * MalwareBazaar 样本页：[https://bazaar.abuse.ch/sample/9a30421a755d23c6df57dd0d4af6d3526fc6dbb9f34638f82cd1bfeefefa296c](https://bazaar.abuse.ch/sample/9a30421a755d23c6df57dd0d4af6d3526fc6dbb9f34638f82cd1bfeefefa296c)
  * SHA-256：`9a30421a755d23c6df57dd0d4af6d3526fc6dbb9f34638f82cd1bfeefefa296c`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/PoseidonStealer-ObjC-ARM64-MachO_9a30421a755d_9a30421a755d23c6df57dd0d4af6d3526fc6dbb9f34638f82cd1bfeefefa296c.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/PoseidonStealer-ObjC-ARM64-MachO_9a30421a755d23c6.macho`
  * 本地归档实样路径：`corpus/samples/unpacked/9a30421a755d23c6/9a30421a755d23c6df57dd0d4af6d3526fc6dbb9f34638f82cd1bfeefefa296c.macho`、`corpus/samples/raw/9a30421a755d23c6/9a30421a755d23c6df57dd0d4af6d3526fc6dbb9f34638f82cd1bfeefefa296c.zip`
