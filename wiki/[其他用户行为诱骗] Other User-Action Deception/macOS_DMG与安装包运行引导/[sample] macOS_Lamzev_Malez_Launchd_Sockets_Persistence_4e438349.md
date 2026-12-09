# [sample] macOS_Lamzev_Malez_Launchd_Sockets_Persistence_4e438349（Lamzev / Malez 劫持合法应用 Info.plist 与 LaunchAgents 持久驻留实样）

* **攻击类型**：高危权限诱导与隐蔽持久化 · 应用包 `Info.plist` 主入口劫持 + `LaunchAgents` 驻留防撤权（33.5 KB 极简 32 位 Mach-O 感染体）
* **活跃时间与地区**：2010 年起收录（Objective-See 公开恶意软件归档库早期样本，`first_seen=2010-01-01`，档案核验日期 2026-12-07） · macOS 平台 · 原文未披露具体感染数量与涉案金额
* **涉事软件与样本**：恶意家族 `Lamzev`（又名 `Malez` / `OSX_LAMZEV.A`）；解包主载荷为 32 位 `i386` Mach-O（魔数 `cefaedfe07000000`，`34,308` 字节，47 个符号）；代码签名状态为无签名（`signed=false`、`adhoc=false`、`certs=[]`、`entitlements=[]`）；目标篡改路径 `%s.app/Contents/Info.plist`（修改 `CFBundleExecutable` 键）与驻留路径 `~/Library/LaunchAgents/%s`、`~/Library/LaunchAgents/tmp.plist`；主载荷 SHA-256 `4e4383494fc34afd6d0ceb9fb6b91cbdfd2a7ac662b6116c129719e04881d9cf`；原始归档 `Lamzev (Malez).zip` SHA-256 `2e2ffd8a5a364899a23d603becb50b17907b1a53eafeb6f9facc397901fa7725`；本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/Lamzev_(Malez)_4e4383494fc3_Lamzev (Malez).zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/Lamzev_(Malez)_4e4383494fc34afd.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：合法应用捆绑包外壳寄生与投递

* **行为序列与强迫交互**：
  1. `Lamzev`（`Malez`）本质上是一个体积仅 `34,308` 字节的紧凑型感染/驻留 Stub，自身不携带独立诱导弹窗界面，而是依赖伪装或感染合法 `.app` 应用程序包分发。
  2. 受害者获取看似正常的第三方 macOS 应用副本后，在无防备状态下双击应用图标启动。
* **真实诱骗原话 / 界面文案**：样本本身无内置交互界面与诱导文字，完全依赖宿主 `.app` 应用名称与图标外壳触发运行。

![阶段 1 实景（同行为序列参照截图）：恶意载荷寄生合法软件或开发者工具引导步骤诱导执行并获取系统权限的前置场景参考](../../assets/samples/macos/ref_lab_jamf_dev_terminal_installer.png)

#### 阶段 2：劫持目标应用 `Info.plist` 入口字段

* **行为序列与强迫交互**：
  1. 二进制内含 `"Patching Info.plist"` 与 `"%s.app/Contents/Info.plist"` 格式化字符串。
  2. 恶意代码定位本地合法 `.app` 包内的 `Info.plist` 配置文件，读取并篡改 `CFBundleExecutable` 主可执行入口键值，使其指向恶意副本或中间加载器；此后每当用户正常打开被感染应用时，系统便会优先拉起恶意载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：`LaunchAgents` 持久化配置写入与重加载保活

* **行为序列与强迫交互**：
  1. 二进制唯一导入的外部系统 API 为 `_system`，通过 shell 直接执行 `launchctl` 命令及文件操作。
  2. 静态提取的命令行与路径模板显示，样本内嵌 Apple `PropertyList-1.0.dtd` 模板，通过 `cp tmp.plist ~/Library/LaunchAgents` 将临时配置文件写入用户自启动代理目录，并构造 `~/Library/LaunchAgents/%s` 与 `Library/LaunchAgents/tmp.plist` 路径。
  3. 随后依次调用 `launchctl unload ~/Library/LaunchAgents` 与 `launchctl load ~/Library/LaunchAgents`（以及 `rm -f ~/Library/LaunchAgents/%s` 清理/轮换旧配置），在不触发独立权限弹窗的情况下完成静默自启驻留与反清理保活。
* **真实诱骗原话 / 界面文案**：本阶段为后台静默执行，未触发独立用户界面或诱导话术。

![阶段 3 实景（同行为序列参照截图）：macOS 系统授权与仿系统服务命名请求变更弹窗示例，用于说明持久化守护进程在后续或同序列攻击中常伴随的权限/防撤权面](../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

![阶段 3 实景（同行为序列参照截图）：macOS「Security & Privacy → Accessibility」辅助功能开关状态示例，演示常驻代理与控制权授予后的持久化维持面](../../assets/samples/macos/ref_lab_objsee_coldroot_tcc_accessibility.png)

#### 阶段 4：持久按需唤醒与后续载荷拉起（同族边界说明）

* **行为序列与强迫交互**：
  1. 通过上述 `LaunchAgents` 代理项，恶意进程可在系统重启或用户重新登录时持续恢复运行，维持持久化立足点。
  2. 按 `OSX_LAMZEV.A` 家族档案记载，驻留机制进一步结合 `launchd` 配置（如家族早期档案提及的 `Sockets` 按需触发能力）或拉起后续远程载荷；但本 `34,308` 字节单文件静态字节中未包含 URL、网络通信 API 或后续窃密指令明文。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 结构与签名特征**：
  * 文件格式：32 位 `i386` Mach-O（魔数 `cefaedfe07000000`），体积 `34,308` 字节，符号数 `47`。
  * 签名状态：完全无代码签名（`signed=false`、`adhoc=false`、`certs=[]`、`entitlements=[]`）。
* **核心导入 API 与静态字符串锚点**：
  ```text
  唯一导入外部 API：
  - _system

  应用包 Info.plist 劫持字符串：
  - "Patching Info.plist"
  - "%s.app/Contents/Info.plist"
  - "CFBundleExecutable"

  LaunchAgents 持久化与清理 shell 命令/路径：
  - "cp tmp.plist ~/Library/LaunchAgents"
  - "launchctl unload ~/Library/LaunchAgents"
  - "launchctl load ~/Library/LaunchAgents"
  - "rm -f ~/Library/LaunchAgents/%s"
  - "Library/LaunchAgents/%s"
  - "Library/LaunchAgents/tmp.plist"
  - "hxxp://www[.]apple[.]com/DTDs/PropertyList-1[.]0[.]dtd"
  ```
* **静态与动态分析边界**：本 34.3 KB 二进制静态实证了 `_system` 调用、`Info.plist` `CFBundleExecutable` 篡改逻辑以及 `~/Library/LaunchAgents` plist 拷贝与 `launchctl unload/load` 持久化命令；二进制内未见独立用户交互弹窗文本、URL 网络端点及 `SockServiceName` 套接字配置字面量，其按需唤醒及后续载荷下载外传行为属于同族历史记录，无法仅从该 Stub 静态字节直接还原。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为本地实样静态逆向分析档案，未附外部独立网页报道链接（原始样本源自 Objective-See 公开恶意软件样本归档库）。
* **真实下载样本**：
  * 样本池：Objective-See 公开恶意软件归档（`Lamzev (Malez).zip`）
  * 完整 SHA-256（主载荷）：`4e4383494fc34afd6d0ceb9fb6b91cbdfd2a7ac662b6116c129719e04881d9cf`
  * 原始归档 SHA-256（`Lamzev (Malez).zip`）：`2e2ffd8a5a364899a23d603becb50b17907b1a53eafeb6f9facc397901fa7725`
  * 本地样本总库路径：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/Lamzev_(Malez)_4e4383494fc3_Lamzev (Malez).zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/Lamzev_(Malez)_4e4383494fc34afd.bin`
    * 本地解包实体路径：[Lamzev_Malez__Lamzev](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/4e4383494fc34afd/Lamzev_Malez__Lamzev)
