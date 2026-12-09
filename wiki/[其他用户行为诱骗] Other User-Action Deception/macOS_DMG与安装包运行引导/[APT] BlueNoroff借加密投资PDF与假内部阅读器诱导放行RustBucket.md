# [APT] BlueNoroff借加密投资PDF与假内部阅读器诱导放行RustBucket

* **攻击类型**：APT 鱼叉社工与 macOS 未签名应用诱导放行（假专用 PDF 阅读器引导手动绕过 Gatekeeper + PDF 密钥触发型多阶段 Rust 远控木马投放与 LaunchAgent 持久化）
* **活跃时间与地区**：VirusTotal 最早相关样本提交于 2023 年 1 月；Jamf Threat Labs 于 2023 年 4 月 21 日首次公开披露；Sekoia.io 于 2023 年 5 月追踪到更新 C2 IP；Elastic Security Labs 于 2023 年 7 月 14 日披露带持久化机制的新变种（追踪编号 `REF9135`） · 目标覆盖美国（Elastic 披露的 `REF9135` 受害者为总部位于美国的获风投支持加密货币支付服务商，主营薪资发放与 B2B 交易）及欧美、亚太地区金融与加密资产机构 · Jamf 分析时 Stage-1/Stage-2 与 Elastic 分析时的新变种在 VirusTotal 上均录得 0 引擎检出（`https://webhostwatto.work[.]gd` 后续检出率为 `12/89`）；Stage-3 Rust 通用二进制体积约 11.2 MB；内层解密展示的风投诱饵 PDF 共 9 页
* **涉事软件与样本**：
  * **威胁组织与关联行动**：朝鲜 Lazarus Group 下属分支 **BlueNoroff**（又关联 `APT38`、`DangerousPassword`、`REF9135`、Kaspersky 追踪行动 `SnatchCrypto`）
  * **恶意家族**：`RustBucket` / `MacOS.Trojan.RustBucket`
  * **伪装应用与载体**：
    * Stage-1 未签名编译 AppleScript 应用：`Internal PDF Viewer.app`（核心脚本 `/Contents/Resources/Scripts/main.scpt`）
    * Stage-2 假阅读器（Objective-C，使用 Apple `PDFKit` 框架）：`Internal PDF Viewer.app`（ad-hoc 临时签名，Bundle ID 伪装为苹果官方风格的 `com.apple.pdfViewer`）
    * Elastic 变种持久化伪装程序与 LaunchAgent：二进制副本 `/Users/<user>/Library/Metadata/System Update`、启动项 `/Users/<user>/Library/LaunchAgents/com.apple.systemupdate.plist`（Label `com.apple.systemupdate`），另有 IOC 样本名 `ErrorCheck`
  * **C2 域名与网络基础设施**：
    * `cloud[.]dnx[.]capital`（Jamf 报告 Stage-1 外连风投主题域名，Proofpoint 曾披露）
    * `https://webhostwatto.work[.]gd`（Elastic 变种持久化启动参数 C2，关联 `DangerousPassword` 钓鱼行动，解析 IP `104.168.167[.]88`）
    * `companydeck[.]online`（与 `webhostwatto.work[.]gd` 共享 TLS 叶证书指纹 `1031871a8bb920033af87078e4a418ebd30a5d06152cd3c2c257aecdf8203ce6`，关联 APT38 VT Graph）
    * `crypto.hondchain[.]com`、`starbucls[.]xyz`、`jaicvc[.]com`、`docsend.linkpc[.]net`（动态 DNS，中等置信度关联），均注册于 IP `64.44.141[.]15`（`starbucls[.]xyz` 与 `jaicvc[.]com` 共享 TLS 指纹 `788261d948177acfcfeb1f839053c8ee9f325bd6fb3f07637a7465acdbbef76a`）
  * **样本哈希（Jamf 披露 SHA-1 与 Elastic 披露 SHA-256）**：
    * Stage-1 Dropper（SHA-1）：`0be69bb9836b2a266bfd9a8b93bb412b6e4ce1be`
    * Stage-2 `Internal PDF Viewer.app`（SHA-1）：`ca59874172660e6180af2815c3a42c85169aa0b2`
    * 恶意诱饵 PDF（SHA-1）：`7e69cb4f9c37fad13de85e91b5a05a816d14f490`
    * Stage-3 Rust Universal Binary（SHA-1）：`182760cbe11fa0316abfb8b7b00b63f83159f5aa`
    * Elastic 变种 Stage-2 Swift 二进制 `/Users/Shared/.pd`（SHA-256）：`7887638bcafd57e2896c7c16698e927ce92fd7d409aae698d33cdca3ce8d25b8`
    * Elastic 变种 Stage-3 `MacOS.Trojan.RustBucket` 参考样本（SHA-256）：`9ca914b1cfa8c0ba021b9e00bda71f36cad132f27cf16bda6d937badee66c747`
    * Elastic 披露其余关联 `MacOS.Trojan.RustBucket`（SHA-256）：`7fccc871c889a4f4c13a977fdd5f062d6de23c3ffd27e72661c986fae6370387`、`ec8f97d5595d92ec678ffbf5ae1f60ce90e620088927f751c76935c46aa7dc41`、`de81e5246978775a45f3dbda43e2716aaa1b1c4399fe7d44f918fccecc4dd500`（`ErrorCheck`）、`4f49514ab1794177a61c50c63b93b903c46f9b914c32ebe9c96aa3cbc1f99b16`、`fe8c0e881593cc3dfa7a66e314b12b322053c67cbc9b606d5a2c0a12f097ef69`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冒充风投机构投递“受限 PDF”诱饵制造阅读障碍

* **行为序列与强迫交互**：
  1. BlueNoroff 长期针对加密货币服务商、风投机构及金融企业开展钓鱼活动（与 Kaspersky 披露的 `SnatchCrypto` 行动同源，注册了大量仿冒风投机构和银行的域名，如 `cloud[.]dnx[.]capital` 等）。
  2. 攻击者向目标人员投递一份看似投资合作或商业尽调材料的恶意 PDF 文件（如 `7e69cb4f9c37fad13de85e91b5a05a816d14f490`）。
  3. 当受害者在 macOS Finder 中直接双击打开该 PDF 时，文档无法展示正文内容，而是呈现一条极简提示，要求受害者必须改用指定的专用应用程序打开以查看完整细节。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 恶意诱饵 PDF 在 Finder 中直接打开时仅显示简短提示信息，告知用户必须使用所需的专用应用程序打开该 PDF 才能查看完整详情（Jamf 原文："This minimal message informs the user that they must open the PDF using the necessary application in order to see the full details."）。

*(注：报告所配封面头图经核查为纯装饰性博客插画，非真实诱饵弹窗实拍，故不作阶段截图内嵌。)*

#### 阶段 2：诱导下载并手动绕过 Gatekeeper 放行未签名 `Internal PDF Viewer.app`

* **行为序列与强迫交互**：
  1. 受害者依据指示获取第一阶段载荷 `Internal PDF Viewer.app`（`0be69bb9836b2a266bfd9a8b93bb412b6e4ce1be`）。由于该应用系未签名的编译型 AppleScript 应用，在默认 macOS 安全策略下无法直接运行，受害者被“查看完整投资方案”的业务诱因驱动，在系统提示后手动覆盖并绕过 Gatekeeper 限制予以放行。
  2. 一旦启动，Stage-1 内的 `/Contents/Resources/Scripts/main.scpt`（或在新变种中经 `/usr/bin/osascript` 调用的 AppleScript）执行多条 `do shell script` 与 `curl` 命令：
     - **Jamf 披露初代链**：从 `cloud[.]dnx[.]capital` 下载包含第二阶段载荷的 ZIP 压缩包，解压写入 `/Users/Shared/` 目录并启动同名的 Stage-2 `Internal PDF Viewer.app`（Bundle ID 伪装为 `com.apple.pdfViewer`，带 ad-hoc 签名）。
     - **Elastic 披露 `REF9135` 新变种**：`osascript` 调用 `curl` 向服务端发起请求（HTTP 请求体含字符串 `pd`，`User-Agent` 刻意写为 `cur1-agent`——用数字 `1` 替换字母 `l` 以过滤扫描器与分析人员；若缺少该特定 UA，服务端返回 HTTP `405 Method Not Allowed`），将 Stage-2 Swift 二进制保存为隐藏文件 `/Users/Shared/.pd`（`7887638bcafd57e2896c7c16698e927ce92fd7d409aae698d33cdca3ce8d25b8`）并向其传入首个参数作为 C2 URL 启动。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体对话原话（以应用名称 `Internal PDF Viewer.app` 冒充合法内部阅读软件）。

#### 阶段 3：假阅读器内打开诱饵 PDF“密钥”，内存解密展示 9 页风投材料维系骗局

* **行为序列与强迫交互**：
  1. Stage-2 `Internal PDF Viewer.app` 基于 Apple `PDFKit` 框架开发，启动后呈现外观简陋但可真实浏览 PDF 的常规窗口界面，在用户加载特定文件之前不会执行任何恶意网络通信（将诱饵 PDF 本身用作解密与触发“密钥”，借此规避无上下文环境下的沙箱与静态分析）。
  2. 受害者在假阅读器中选择并打开阶段 1 收到的恶意 PDF 后，`PEPWindow` 类中的 `viewPDF` 函数跳转到该 PDF 内的指定偏移位置检测数据块。
  3. 验证存在后，调用 `_encrypt_data` 函数利用可执行文件 `__CONST` 段中硬编码的 100 字节 XOR 密钥对嵌入数据块进行内存解密（全程不写入磁盘），立即在当前窗口渲染出一部共 **9 页**的完整文档——其内容系直接复制某家合法小型风投公司网站页面制作而成，展示其对不同科技初创企业的投资意向，使受害者误以为“该专用阅读器确实成功解开了加密方案”。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 假阅读器在应用界面中直接渲染解密出的 9 页风投机构科技初创投资介绍 PDF，从而向受害者制造“必须使用此客户端才能查看 PDF 完整内容”的真实感假象（Jamf 原文："This newly decrypted PDF is then displayed to the user in the application, providing the illusion that this app was truly necessary in order to view the full details of the PDF."）。

#### 阶段 4：提取末尾隐藏 C2 下载 Stage-3 Rust 通用远控载荷

* **行为序列与强迫交互**：
  1. 在 9 页诱饵文档展示的同时，Stage-2 再次选取原始诱饵 PDF 底部字节并调用同一 `_encrypt_data` 函数和 100 字节 XOR 密钥，解出隐藏的攻击者 C2 URL。
  2. 随后调用 `_downAndExecute`（Elastic Swift 变种对应为 `downAndExec`），新建线程循环发送 HTTP `POST` 请求并休眠重试直至收到 HTTP `200` 响应（Elastic 变种在请求体携带 `pw` 并将 `User-Agent` 设为全小写 `mozilla/4.0 (compatible; msie 8.0; windows nt 5.1; trident/4.0)` 以规避未携带精确 UA 的分析请求）。
  3. 取得 Stage-3 载荷后：
     - **Jamf 样本**：在临时目录以当前 Mach 时间戳（自 2001 年 1 月 1 日午夜起秒数，如 `/var/folders/g6/w3s4hg8n57sgfjl4xgrhjs_w0000gn/T/703517604263`）落盘，赋予可执行权限并将解码出的 C2 地址作为首个命令行参数拉起运行。
     - **Elastic 变种**：通过 `NSFileManager` 的 `temporaryDirectory` 与 `NSUUID` 的 `UUID.init` 拼接随机路径写出载荷，调用 `NSTask` 执行。
  4. Stage-3 为 Rust 编写的 FAT/Universal Mach-O 二进制（兼容 ARM 与 x86 架构，Jamf 样本重约 11.2 MB，带 ad-hoc 签名）：
     - 运行时动态生成 16 字节随机实例 ID，通过 `webT::getinfo` 采集计算机名、活动进程列表及状态、当前时间戳、系统安装时间（读取 `/var/log/install.log`）、系统启动时间以及是否运行于虚拟机等环境指纹；
     - 通过 `WebT::send_request` 向传入的 C2 URL 发送 `POST` 请求上报指纹并轮询控制指令：支持 `0x30`（向 `$TMPDIR/.<8位随机数字>` 上传 Mach-O 二进制或 Shell 脚本、`chmod` 赋权执行并回传状态）与 `0x31`（自毁终止进程），每次执行后休眠 60 秒循环待命。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（此阶段为阅读器内部后台解码与远控通信流程）。

#### 阶段 5：创建 LaunchAgent 持久化驻留与动态 C2 基础设施轮换（Elastic 变种强化能力）

* **行为序列与强迫交互**：
  1. Elastic 于 2023 年 6–7 月捕获的未检出变种新增内置持久化能力：将恶意二进制复制至 `/Users/<user>/Library/Metadata/System Update`。
  2. 同步在 `/Users/<user>/Library/LaunchAgents/com.apple.systemupdate.plist` 写入用户级 LaunchAgent 配置（Label 为 `com.apple.systemupdate`），启用 `RunAtLoad=true`、`LaunchOnlyOnce=true` 与 `KeepAlive=true`，并在 `ProgramArguments` 中配置执行上述 `System Update` 副本及 C2 参数 `https://webhostwatto.work[.]gd`，实现用户每次登录自动启动且进程异常退出后自动拉起。
  3. 在对抗检测层面，Elastic 观测到一旦分析人员开始从 `crypto.hondchain[.]com` 拉取 Stage-2 与 Stage-3 二进制，该服务器随即返回 HTTP `404 Not Found` 并迅速切换至同 IP（`64.44.141[.]15`）下的新域名 `starbucls[.]xyz`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（持久化文件伪装为 `com.apple.systemupdate` 与 `System Update` 以混入系统正常组件）。

---

### 真实样本静态逆向与代码对抗特征

* **关键类、函数与行为对抗逻辑（Jamf & Elastic 逆向汇总）**：
  * **Stage-1 Dropper**：编译型 AppleScript `/Contents/Resources/Scripts/main.scpt`；Elastic 变种经 `/usr/bin/osascript` 调用 `curl` 并校验定制 UA `cur1-agent`（字符 `1` 替代 `l`）及请求体 `pd`，对非目标 UA 返回 `405 Method Not Allowed`。
  * **Stage-2 解密与加载核心**：
    * Jamf Objective-C 版（Bundle ID `com.apple.pdfViewer`，ad-hoc 签名）：`PEPWindow` 类 `viewPDF` 方法按偏移提取诱饵 PDF 内嵌数据块与末尾 C2 密文，两次调用 `_encrypt_data` 使用 `__CONST` 段硬编码 100 字节 XOR 密钥进行内存解密；`downAndExecute` / `downAndExecute_block_invoke` 轮询下载 Stage-3 并以 Mach 时间戳命名落盘执行。
    * Elastic Swift 版（`/Users/Shared/.pd`）：`downAndExec` 构造 `POST`（请求体 `pw`，全小写 UA `mozilla/4.0 (compatible; msie 8.0; windows nt 5.1; trident/4.0)`），调用 `NSFileManager.temporaryDirectory` + `NSUUID.UUID.init` 生成路径并经 `NSTask` 拉起 Stage-3。
  * **Stage-3 Rust 远控核心**：FAT Mach-O（ARM + x86）；核心符号 `webT::getinfo`、`WebT::send_request`；指令码 `0x30`（上传可执行文件/脚本至 `$TMPDIR/.<8 random digits>` + `chmod` + 执行）与 `0x31`（退出）。
* **Elastic 持久化 LaunchAgent 关键字段（`/Users/<user>/Library/LaunchAgents/com.apple.systemupdate.plist`）**：
  * `Label`: `com.apple.systemupdate`
  * `RunAtLoad`: `true`
  * `LaunchOnlyOnce`: `true`
  * `KeepAlive`: `true`
  * `ProgramArguments`: `["/Users/<user>/Library/Metadata/System Update", "https://webhostwatto.work[.]gd"]`
* **Elastic EQL 狩猎规则与 YARA 规则原文**：

```eql
// Suspicious Curl File Download via Osascript
process where process.parent.name : "osascript" and process.name : "curl" and process.args : "-o"

// Suspicious URL as argument to Self-Signed Binary
process where event.type == "start" and event.action == "exec" and
 process.code_signature.trusted == false and
 process.code_signature.signing_id regex~ """[A-Za-z0-9\_\s]{2,}\-[a-z0-9]{40}""" and
 process.args : "http*" and process.args_count <= 3
```

```yara
rule MacOS_Trojan_RustBucket {
    meta:
        author = "Elastic Security"
        creation_date = "2023-06-26"
        last_modified = "2023-06-26"
        license = "Elastic License v2"
        os = "MacOS"
        arch = "x86"
        category_type = "Trojan"
        family = "RustBucket"
        threat_name = "MacOS.Trojan.RustBucket"
        reference_sample = "9ca914b1cfa8c0ba021b9e00bda71f36cad132f27cf16bda6d937badee66c747"
        severity = 100

    strings:
        $user_agent = "User-AgentMozilla/4.0 (compatible; MSIE 8.0; Windows NT 5.1; Trident/4.0)"
        $install_log = "/var/log/install.log"
        $timestamp = "%Y-%m-%d %H:%M:%S"
    condition:
        all of them
}
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [BlueNoroff APT group targets macOS with 'RustBucket' Malware - Jamf](https://www.jamf.com/blog/bluenoroff-apt-targets-macos-rustbucket-malware)
  * [The DPRK strikes using a new variant of RUSTBUCKET - Elastic Security Labs](https://www.elastic.co/security-labs/threat-command/DPRK-strikes-using-a-new-variant-of-rustbucket)
* 本地真实样本总库归档（SHA-256 `de81e5246978775a45f3dbda43e2716aaa1b1c4399fe7d44f918fccecc4dd500`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/Lazarus_de81e5246978775a45f3dbda43e2716aaa1b1c4399fe7d44f918fccecc4dd500.zip`
