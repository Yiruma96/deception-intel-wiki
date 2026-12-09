# [sample] macOS ShadeStager 原生 ARM64 Rust 加载器借 osascript 与 LaunchAgents 窃取浏览器凭据实样

* **攻击类型**：高危权限诱导 / 静默窃密加载器 · Apple Silicon 原生 Rust 二进制借子进程拉起 `osascript`、诱导完全磁盘访问（FDA）与 `LaunchAgents` 登录驻留窃取凭据
* **活跃时间与地区**：2026 年 4 月由安全厂商 Mosyle 首次公开披露（Objective-See 样本库归档） · 全球范围（macOS Apple Silicon / ARM64 设备） · 单一二进制体积 `1,653,584` 字节（约 1.65 MB）
* **涉事软件与样本**：
  * **恶意家族**：`ShadeStager`（`ShadeStager-2026`）
  * **二进制与签名**：原生 `arm64` Rust Mach-O 可执行文件（`ShadeStager/ShadeStager`），Ad-Hoc 临时签名 `signing_id = shade_stager-5d3341811fc0fa6c`（`certs = []`、`entitlements = []`，无有效开发者签名链）
  * **内部工具与指令特征**：明文横幅 `=== Nocturne Credential Harvester ===`，命令词表 `command shell pwd cd ls upload sysinfo sleep cat`
  * **内置回环与测试 Beacon 端点**：`hxxps://localhost:8443/api/beacon`、`hxxp://localhost:9443`
  * **敏感目标与持久化路径**：`Library/LaunchAgents`、`~/Library/Application Support/Google/Chrome`、`~/Library/Application Support/Firefox/Profiles`
  * **主载荷 SHA-256**：`7e8003bee92832b695feb7ae86967e13a859bdac4638fa76586b9202df3d0156`
  * **归档包 SHA-256**：`473786628333ad93bbc16fd61237dbe063b521cb60b324c61da38284412bdc4b`（`ShadeStager.zip`）
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/ShadeStager-2026_7e8003bee928_ShadeStager.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/ShadeStager-2026_7e8003bee92832b6.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：无公证 ARM64 载荷投递与 Gatekeeper 人工放行

* **行为序列与强迫交互**：
  1. 攻击者以恶意下载或伪装工具形式投递原生编译的 `1.65 MB` ARM64 Rust 加载器 `ShadeStager`（本地归档为 `ShadeStager.zip` 内的用户态单文件可执行体）。
  2. 样本仅采用 Ad-Hoc 临时签名（`shade_stager-5d3341811fc0fa6c`），无 Apple Developer ID 证书与公证记录，目标主机首次运行需依赖用户右键「打开 / 仍要打开」或先期清除隔离属性（`quarantine`）方能落地执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（静态字节未包含投递页与伪装界面文本）。

#### 阶段 2：子进程派生与脚本宿主 / 完全磁盘访问权限撬动

* **行为序列与强迫交互**：
  1. `ShadeStager` 启动后调用 `_sysctlbyname` 采集宿主机硬件型号与内核版本生成主机指纹，随后利用 `_posix_spawnp` 配合文件描述符重定向 API 派生子进程。
  2. 子进程调用 `/usr/bin/osascript` 执行 AppleScript（实测包含 `tell application "System Events" to get the name of every login item`）枚举系统登录项，并在同序列攻击路径中结合脚本宿主或系统设置引导，撬动「隐私与安全性 → 完全磁盘访问（Full Disk Access）」或受保护目录读取权限以绕过单文件选择器限制。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 静态二进制无内置 `NSAlert` 或密码框文案；同家族 TCC 诱导路径通常以「安装兼容性检查 / 完成安装所必需」引导用户打开「系统设置 → 隐私与安全性 → 完全磁盘访问」添加并开启本程序，或借 `osascript` 脚本宿主运行索取目录权限（注：此处引导文案为同家族行为对照，非本样本静态字节直接提取）。

![阶段 2 实景（本机实拍 · 同行为序列参照）：网页或引导页面弹出是否允许打开 Script Editor 的系统确认框（「Do you want to allow this website to open "Script Editor"?」），诱使用户放行脚本宿主执行命令](../../../../assets/samples/macos/ref_lab_jamf_reclaim_disk_fda_lure.png)

![阶段 2 授权实景（本机实拍 · 同行为序列参照）：macOS TCC 受保护目录访问权限请求弹窗（图中以「"TextMate" would like to access files in your Desktop folder.」为例，诱导点击 Allow 放行读取）](../../../../assets/samples/macos/ref_lab_darktrace_tcc_folder_prompt.png)

#### 阶段 3：`LaunchAgents` 登录驻留、浏览器凭据收集与回传控制

* **行为序列与强迫交互**：
  1. 载荷面向 `Library/LaunchAgents` 路径写入启动项配置，建立用户登录自启持久化机制。
  2. 内置窃密与命令模块（含 `=== Nocturne Credential Harvester ===` 横幅及 `command shell pwd cd ls upload sysinfo sleep cat` 指令集）锁定浏览器数据目录 `Google/Chrome` 与 `Application Support/Firefox/Profiles`，搜集 Cookie、登录数据及浏览器扩展/钱包凭据。
  3. 数据通过内嵌 Rust TLS 网络栈回传；当前样本静态字符串中检出测试/本地回环心跳端点 `hxxps://localhost:8443/api/beacon` 与 `hxxp://localhost:9443`（实际野战变种可通过运行期拼接或加密配置指向外部 C2）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **原生 ARM64 Rust 结构与签名特征**：
  * 文件体积 `1,653,584` 字节，纯 `arm64`（Apple Silicon）Mach-O 可执行文件，运行时为 Rust（`sym_count = 140`，`objc_classes = []`、`objc_methods = []`，主程序不含 Objective-C 界面模板类）。
  * `CodeDirectory` 记录 `adhoc = true`，`signing_id = "shade_stager-5d3341811fc0fa6c"`，`certs = []`、`entitlements = []`；二进制内可扫出的 `DigiCert` / `GlobalSign` 等证书名称实为 Rust `rustls` 库内置的根证书文本，并非开发者代码签名证书。
* **符号表（`LC_SYMTAB`）实测导入 API**：
  * 进程派生与重定向：`_posix_spawnp`、`_posix_spawn_file_actions_init`、`_posix_spawn_file_actions_destroy`、`_posix_spawn_file_actions_adddup2`、`_posix_spawnattr_setpgroup`。
  * 系统信息采集：`_sysctlbyname`。
* **关键明文字符串实证**：
  * 脚本与权限枚举：`osascript`、`tell application "System Events" to get the name of every login item`。
  * 窃密与远控横幅及命令集：`=== Nocturne Credential Harvester ===`、`command shell pwd cd ls upload sysinfo sleep cat`。
  * 持久化与目标目录：`Library/LaunchAgents`、`Google/Chrome`、`Application Support/Firefox/Profiles`。
  * 测试/本地通信端点：`hxxps://localhost:8443/api/beacon`、`hxxp://localhost:9443`。
* **静态分析边界说明**：
  * Rust 符号表、Ad-Hoc 签名、上述命令横幅、AppleScript 登录项枚举命令、`LaunchAgents` 及 Chrome/Firefox 路径均为本地磁盘实样字节实证；主程序无任何 `NSAlert` 或弹窗 UI 模板字符串，外部真实 C2 域名亦未在静态明文中出现（仅见 `localhost:8443/9443` 回环地址），界面诱骗环节需结合动态行为或 `osascript` 子进程运行期构造进一步观测。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：本篇为本地归档恶意实样深度静态逆向分析档案（源头归档标注 2026-04 Mosyle 披露 `ShadeStager`），无独立外部网页报告。
* **真实下载样本**：
  * **主载荷 SHA-256**：`7e8003bee92832b695feb7ae86967e13a859bdac4638fa76586b9202df3d0156`
  * **归档包 SHA-256**：`473786628333ad93bbc16fd61237dbe063b521cb60b324c61da38284412bdc4b`（来源池：`ObjectiveSee_Local`）
  * **样本总库路径**：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/ShadeStager-2026_7e8003bee928_ShadeStager.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/ShadeStager-2026_7e8003bee92832b6.bin`
  * **本地解包与原始归档路径**：
    * [ShadeStager](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/7e8003bee92832b6/ShadeStager)（`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\7e8003bee92832b6\ShadeStager`）
    * [ShadeStager.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/ShadeStager.zip)（`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\ShadeStager.zip`，解压密码 `infect3d`）
