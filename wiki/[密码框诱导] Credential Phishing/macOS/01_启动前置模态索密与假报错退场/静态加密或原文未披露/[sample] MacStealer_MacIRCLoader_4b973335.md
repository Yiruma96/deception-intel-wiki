# [sample] MacStealer_MacIRCLoader_4b973335（430 KB x86_64 擦除隔离属性与动态加载窃密加载器实样剖析）

* **攻击类型**：密码框诱导（Credential Phishing） · 具备 `xattr` 隔离属性擦除与 `dlopen` 动态框架加载能力的 macOS `MacIRCLoader` 窃密加载器（配合同族前置索密与假报错退场序列）
* **活跃时间与地区**：2025–2026 年（MalwareBazaar 在野捕获归档） · macOS 桌面平台（未限定特定国家或地区；单包实样档案未披露具体感染规模与涉案金额）
* **涉事软件与样本**：
  * **恶意家族与构造标识**：`MacIRCLoader`（Ad-Hoc 临时签名暴露工程构造标识 `macircloader-55554944313b46d8f71234a491450f0e159019f9`，`entitlements` 含 `com.apple.security.get-task-allow`，无签名证书链）
  * **载荷形态与体积**：`Mach-O x86_64` 单架构（`430,816` 字节，魔数 `cffaedfe07000001`）
  * **关键 API 与动态加载特征**：导入 `_setxattr`、`_getxattr`、`_removexattr` 与 `_dlopen`；明文段检出 `loadFramework _ircUrl start`、CocoaLumberjack 日志残迹及 `setupInstallPath` / `URLSession` / `dataWithJSONObject` 等 ObjC 方法；静态 `urls` 仅见 Apple DTD 常量（真实 C2 运行期传入）
  * **核心载荷 SHA-256**：`4b973335755bd8d48f34081b6d1bea9ed18ac1f68879d4b0a9211bbab8fa5ff4`（外层 ZIP 归档 SHA-256：`e41ddb35dcbd48dd6dbe30f6ac4e467b94e4736f8e59002341c5eef9820ab507`）
  * **本地样本总库路径**：
    * 原始归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/MacIRCLoader_4b973335755b_4b973335755bd8d48f34081b6d1bea9ed18ac1f68879d4b0a9211bbab8fa5ff4.zip`
    * 脱壳载荷：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/MacIRCLoader_4b973335755bd8d4.macho`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：`.zip` / `.dmg` 投递与 Ad-Hoc 加载器落地

* **行为序列与强迫交互**：
  1. 样本以压缩包（`archive_sha256: e41ddb35dcbd48dd6dbe30f6ac4e467b94e4736f8e59002341c5eef9820ab507`）内嵌 `430,816` 字节 `x86_64` Mach-O 载荷形式投递。
  2. 二进制仅采用 Ad-Hoc 临时签名（`adhoc=true`、`certs=[]`），无 Apple 公证与合法开发者证书链，首次运行依赖用户经 Gatekeeper 手动放行（如右键「仍要打开」）。
* **真实诱骗原话 / 界面文案**：本样本静态字节中未包含投递页诱导文本。

#### 阶段 2：`xattr` 隔离属性擦除与 `_dlopen` 动态框架加载

* **行为序列与强迫交互**：
  1. 进程启动后调用 `_getxattr`、`_setxattr` 与 `_removexattr` 检查并擦除文件的 `com.apple.quarantine` 等扩展隔离属性（同时伴随 `MyDDLogFileInfo: setxattr(%@, %@): error = %s` 调试日志字符串），削弱系统隔离校验。
  2. 通过 Objective-C 方法 `setupInstallPath`、`changeInstallPathIfNecessary`、`installPath` 计算并建立安装落盘目录，调用 `moveItemAtPath:toPath:error:` 与 `writeToFile:options:error:` 写入后续模块，再经 `_dlopen` 与 `loadFramework` 在运行期动态加载功能框架，避免主二进制一次性暴露全部窃密与弹窗特征。
* **真实诱骗原话 / 界面文案**：本阶段为静默安装路径布置与框架加载，无前台用户界面文案。

#### 阶段 3：同族前置模态假系统密码框索密（同序列动态行为参考）

* **行为序列与强迫交互**：
  1. 本 430 KB 加载器静态明文表未直接暴露弹窗字符串（`urls` 与 UI 文案均推迟至动态加载模块呈现）；依据 `MacIRCLoader` 向 `MacStealer` 投递的同族动态行为链，后续模块会在安装/启动首屏前置弹出高仿 macOS 系统设置或安装器模态密码框。
  2. 窗口以初始化或安全组件校验名义索取登录密码，用户确认输入后弹窗关闭并将口令交由后续窃密模块处理。
* **真实诱骗原话 / 界面文案**：

> **【同族同序列参考界面文案（提取自同行为序列实景参照图）】**
> * 前置模态索密框：`"System Preferences wants to make changes."`（“系统偏好设置”想要进行更改。） / `"Type your password to allow this."`（键入您的密码以允许此操作。）

![阶段 3 实景（同序列参考 · 启动前置索密态）：System Preferences 风格模态密码弹窗（画面实景：灰色系统弹窗，橙色挂锁图标旁提示“System Preferences wants to make changes.”与“Type your password to allow this.”，下方为 Password 输入框与单个 OK 按钮）](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 4：JSON 序列化回传与假兼容性报错退场掩护（同序列动态行为参考）

* **行为序列与强迫交互**：
  1. 加载器内置 `dataWithJSONObject:options:error:` 与 `URLSession:task:didCompleteWithError:` 方法，支撑将采集到的系统环境、凭据或钱包数据序列化为 JSON 后经 HTTPS 会话回传（具体 C2 URL 由动态加载或运行期参数传入，静态明文仅见 `loadFramework _ircUrl start` 锚点）。
  2. 后台外传结束后，同序列变体在前台弹出伪造「文件因兼容性问题无法打开 / 缺少组件或扩展」提示页掩护退场，降低受害者对安装无果的警觉。
* **真实诱骗原话 / 界面文案**：

> **【同族同序列参考界面文案（提取自同行为序列退场假报错参照图）】**
> * 假兼容性报错提示：`"Please click the ▶ button on the top bar to continue."`（请点击顶栏的 ▶ 按钮继续。） / `"The file couldn't be opened due to a compatibility issue. This usually happens when required components or extensions are missing. Launching the "Compatibility Wizard" with ▶ (or ⌘+R) will resolve the issue. It will automatically install the latest components and required extensions."`（由于兼容性问题无法打开该文件。这通常发生在缺少所需组件或扩展时。使用 ▶（或 ⌘+R）启动“兼容性向导”将解决此问题。它将自动安装最新组件和所需扩展。）

![阶段 4 实景（同序列参考 · 窃密退场掩护态）：伪造兼容性缺少组件错误提示页面（画面实景：白底文本窗提示“Please click the [play] button on the top bar to continue.”，正文称“The file couldn't be opened due to a compatibility issue. This usually happens when required components or extensions are missing. Launching the "Compatibility Wizard" with [play] (or ⌘+R) will resolve the issue. It will automatically install the latest components and required extensions.”）](../../../../assets/samples/macos/ref_lab_darktrace_fake_compat_error.png)

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 结构与 Ad-Hoc 构造标识**：
  * 本地解包核验的内层文件 `4b973335755bd8d48f34081b6d1bea9ed18ac1f68879d4b0a9211bbab8fa5ff4.macho` 体积为 `430,816` 字节，魔数 `cffaedfe07000001`（64 位 `x86_64` 单架构 Mach-O）。
  * Ad-Hoc CodeDirectory 保留构造标识 `macircloader-55554944313b46d8f71234a491450f0e159019f9`（`adhoc=true`、无签名证书链），`entitlements` 含 `com.apple.security.get-task-allow`。
* **隔离属性擦除、安装路径管理与网络序列化接口**：
  * 导入关键符号：`_setxattr`、`_getxattr`、`_removexattr`、`_dlopen`。
  * 实测明文行为字符串与日志接口：
    ```text
    loadFramework _ircUrl start
    writeToFile:atomically:encoding:error:
    MyDDLogFileInfo: setxattr(%@, %@): error = %s
    hxxp://www.apple.com/DTDs/PropertyList-1.0.0.dtd
    ```
  * Objective-C 方法清单（安装路径管理、文件搬移及 JSON/URLSession 回传）：
    ```text
    setupInstallPath
    changeInstallPathIfNecessary
    installPath
    clearCurrentInstallPath
    moveItemAtPath:toPath:error:
    writeToFile:options:error:
    URLSession:task:didCompleteWithError:
    dataWithJSONObject:options:error:
    ```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：暂无新增独立外部网页报告（本篇为在野单包实样逆向剖析，关联母事件归档：`wiki/[密码框诱导] Credential Phishing/[密码框诱导] Credential Phishing.md`）。
* **真实下载样本**：
  * 来源池：`MalwareBazaar`
  * 完整 SHA-256：`4b973335755bd8d48f34081b6d1bea9ed18ac1f68879d4b0a9211bbab8fa5ff4`
  * 本地样本总库路径：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/MacIRCLoader_4b973335755b_4b973335755bd8d48f34081b6d1bea9ed18ac1f68879d4b0a9211bbab8fa5ff4.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/MacIRCLoader_4b973335755bd8d4.macho`
