# [sample] RustDoor 朝鲜 DPRK APT 动态冒用 Visual Studio 与 Lark 飞书图标 150 秒假密码框后门实样（baa676b6）

* **攻击类型**：APT 定向间谍后门 · macOS 无签名 Rust Mach-O 后门动态盗用本机真实应用图标弹出单按钮假系统密码框，窃取口令、Safari 会话 Cookie 与开发密钥
* **活跃时间与地区**：2024-09-17（MalwareBazaar 捕获） · 朝鲜 DPRK APT（`RustDoor` / `GateDoor`）面向软件开发者、区块链研发与跨国科技企业定向投递 · 原文未披露具体感染数量
* **涉事软件与样本**：
  * **恶意家族 / 原始投递文件名**：`RustDoor`（`GateDoor`） / `localfile.x64`（3,022,328 字节 `x86_64` Rust 编译 Mach-O，完全无签名无公证）
  * **动态图标冒用目标**：按内嵌配置动态读取目标主机已安装应用的真实 `.icns` 图标——`Visual Studio`（`id: 1`）、`Google Chrome`（`id: 2`，`/Applications/Google Chrome.app/Contents/Resources/app.icns`）、`Lark` 飞书国际版（`id: 3`，`/Applications/Lark.app/Contents/Resources/app.icns`）、`Finder`（`id: 7`，`/System/Library/CoreServices/Finder.app/Contents/Resources/Finder.icns`）
  * **窃密靶点**：Safari 二进制 Cookie（`Containers:com.apple.Safari:Data:Library:Cookies:Cookies.binarycookies`）及 `.pem`、`.ppk`、`.asc`、`.rdp`、`.sql`、`.txt`、`.rtf`、`.doc`、`.xls`、`.png`、`.pdf`、`.zip` 等文件
  * **SHA-256**：`baa676b671e771bf04b245e648f49516b338e1f49cbd9b4d237cc36d57ab858d`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/RustDoor_baa676b671e7_baa676b671e771bf04b245e648f49516b338e1f49cbd9b4d237cc36d57ab858d.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/RustDoor_baa676b671e771bf.macho`（关联档案库：[baa676b671e771bf04b245e648f49516b338e1f49cbd9b4d237cc36d57ab858d.macho](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/baa676b671e771bf/baa676b671e771bf04b245e648f49516b338e1f49cbd9b4d237cc36d57ab858d.macho)）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：面向研发与 Web3 企业人员定向投递无签名载荷

* **行为序列与强迫交互**：
  1. 攻击者面向安装有 Visual Studio、Chrome 与 Lark（飞书国际版）的软件工程师及科技企业人员定向投递 `localfile.x64`（常伪装为 Visual Studio 更新或办公组件）。
  2. 样本本身完全无代码签名与 Apple 公证（`signed=false`），运行时需借助社工引导绕过 Gatekeeper 拦截，并在样本内部通过 `sysctl` 检测环境指纹。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段应用外投递具体话术。

#### 阶段 2：按本机已装软件借用原版图标弹出 150 秒单按钮假密码框

* **行为序列与强迫交互**：
  1. 后门依据内嵌 JSON 配置策略（`dialog_version: 2`）探测目标主机已安装软件，动态读取 `/Applications/` 下对应软件的真实 `.icns` 图标文件作为弹窗图标，并将提示中的 `<username>` 替换为当前 macOS 登录用户名。
  2. 样本通过 `osascript` 调用密文输入对话框（`with hidden answer`），仅保留单一 `Continue` 按钮而取消「取消」按钮，并设置 `giving up after 150` 的 150 秒超长模态停留以施加心理压迫，同时辅以冷启动报错特征诱导用户配合授权。
* **真实诱骗原话 / 界面文案**：

> **【RustDoor 假系统授权弹窗逐字原话（冒用 Visual Studio 编译权限，来源：样本分析档案记录）】**
> * `"Visual Studio requires permission \nto compilation projects. \nPlease enter password for <username>"`（Visual Studio 需要权限以编译项目。请输入 `<username>` 的密码）
> * 弹窗按钮文案：`"Continue"`（仅此单按钮，无取消选项，超时 150 秒）

#### 阶段 3：口令校验与系统持久化驻留

* **行为序列与强迫交互**：
  1. 用户输入开机密码后，后门结合 `check_valid_pass` 策略通过本地 `dscl` `authonly` 验证口令真伪，并提取有效密码写入隐藏凭据文件 `/.passwd`。
  2. 样本通过 `LaunchAgents`、`lock_in_rc: true`（向 `.config/zsh` 写入 `rc_remote_load_command`）以及 `chflags hidden zsh` 隐藏属性实现隐蔽驻留。
* **真实诱骗原话 / 界面文案**：本阶段后台静默执行，无用户可见弹窗。

#### 阶段 4：定向收割 Safari 会话 Cookie 与开发运维高敏密钥

* **行为序列与强迫交互**：
  1. 样本定向复制 Safari 认证 Cookie 文件 `Cookies.binarycookies`。
  2. 依据后缀白名单与递归深度配置（`copy_files_variant: 3`、`copy_depth: 2`），搜刮目标主机上的 SSH/云主机私钥（`.pem`、`.ppk`）、PGP 密钥（`.asc`）、远程桌面配置（`.rdp`）、数据库脚本（`.sql`）与办公文档。
* **真实诱骗原话 / 界面文案**：本阶段后台静默执行，无用户可见界面与文案。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 架构与二进制静态特征（实样 `baa676b6...macho`，3,022,328 字节）**：
  * **编译与签名状态**：Rust 编译原生 `x86_64` Mach-O（含 `BorrowedCowBytes`、`SlimAVX2`、`AppEntity` 符号，29 个加载命令、250 个符号），完全无签名与权限声明（`signed=false`、`adhoc=false`、`entitlements=[]`）。
  * **系统框架与子进程调用**：链接 `AppKit`、`QuartzCore`、`DiskArbitration`、`Security`、`SystemConfiguration`、`IOKit`；调用 `_posix_spawnp` / `_posix_spawn_file_actions_adddup2` 派生子进程，调用 `_sysctl` / `_sysctlbyname` 采集系统指纹。
  * **本地字符串实证与分析边界**：二进制 5,020 条字符串中明文可见 `Password`、`dialog`、`osascript -e`、`text returned:`、`launchctl unload -w /Users//Library/LaunchAgents`、`.docks` 与 `icon.icns`；多品牌 JSON 图标映射配置（Visual Studio / Chrome / Lark / Finder）、150 秒超时模板与具体窃密后缀白名单来源于同 SHA-256 样本分析档案记录，本地自动化字符串扫描未直接展开编码区全文及外传 C2 端点。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇依据原样本归档记录及本地实样静态核验整理，关联母页 `wiki/[APT攻击] APT Campaigns/[APT] RustDoor与GateDoor伪装Visual Studio更新的朝鲜关联macOS后门.md`）
* **真实下载样本**：
  * 来源：MalwareBazaar（首次捕获：`2024-09-17`） · SHA-256：`baa676b671e771bf04b245e648f49516b338e1f49cbd9b4d237cc36d57ab858d`
  * 本地样本总库原始归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/RustDoor_baa676b671e7_baa676b671e771bf04b245e648f49516b338e1f49cbd9b4d237cc36d57ab858d.zip`
  * 本地样本总库解包实样：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/RustDoor_baa676b671e771bf.macho`
  * 本地档案库路径：[baa676b671e771bf04b245e648f49516b338e1f49cbd9b4d237cc36d57ab858d.macho](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/baa676b671e771bf/baa676b671e771bf04b245e648f49516b338e1f49cbd9b4d237cc36d57ab858d.macho)（原始加密归档：[baa676b671e771bf04b245e648f49516b338e1f49cbd9b4d237cc36d57ab858d.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/baa676b671e771bf/baa676b671e771bf04b245e648f49516b338e1f49cbd9b4d237cc36d57ab858d.zip)，密码 `infected`）
