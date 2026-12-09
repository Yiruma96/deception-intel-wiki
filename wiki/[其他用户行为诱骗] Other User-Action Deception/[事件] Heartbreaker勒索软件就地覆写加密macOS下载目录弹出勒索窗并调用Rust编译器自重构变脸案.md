# [事件] Heartbreaker勒索软件就地覆写加密macOS下载目录弹出勒索窗并调用Rust编译器自重构变脸案

* **攻击类型**：macOS 自重构（Metamorphic）勒索软件 / 就地文件覆写加密与本地重编译免杀
* **活跃时间与地区**：样本于 2025-05 首次上传 VirusTotal（被发现时全引擎零检出），2026-10-18 由 Objective-See 公开完整逆向分析 · 全球 macOS（Apple Silicon / ARM64）
* **涉事软件与样本**：独立可执行样本 `heartbreaker`（`Mach-O 64-bit executable arm64`，ad-hoc 签名：`Identifier=heartbreaker-e2c97a640967e3f6`，`flags=0x20002(adhoc,linker-signed)`）；Rust 实现依赖 `eframe`、`aes-gcm = "0.10.3"` 与 `mimicore`（`https://github.com/saaaarwar/mimicore`，同作者关联后继框架 `metacore`）；持久化路径 `~/Library/LaunchAgents/com.network.startup.plist`（Label `com.myapp.startup`）；勒索产物体征 `.heartbreaker` 后缀与桌面 `README.txt`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：零检出 Mach-O 样本投递与初始执行

* **行为序列与强迫交互**：
  1. 攻击者构建基于 Rust 编译、带有 ad-hoc 链接签名的 Apple Silicon（ARM64）Mach-O 可执行文件 `heartbreaker`（早期上传 VirusTotal 时未触发任何杀毒引擎检出）。
  2. 受害者在 macOS 主机上运行该可执行文件后，主入口 `entry()` 立即启动勒索及后续自重构流程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：LaunchAgent 持久化驻留写入

* **行为序列与强迫交互**：
  1. 主函数首要操作为调用 `mimicore::add_to_startup()`，在 `~/Library/LaunchAgents/com.network.startup.plist` 写入开机自启配置（属性列表模板声明 Label 为 `com.myapp.startup`、`ProgramArguments` 指向当前运行路径、`RunAtLoad` 为 `true`）。
  2. 该持久化设计旨在后续用户登录时重新拉起样本，以继续加密 `~/Downloads` 中新增或恢复的文件；同时程序忽略 `add_to_startup()` 返回值，即便写盘失败也不会阻断后续加密。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：下载目录就地覆写加密与恐吓勒索窗弹出

* **行为序列与强迫交互**：
  1. `heartbreaker` 递归扫描当前进程可访问的用户 `~/Downloads` 目录（跳过已带 `.heartbreaker` 后缀的文件，但未处理 macOS 隐私目录权限边界），将目标文件内容读入内存并生成 12 字节随机 Nonce。
  2. 使用硬编码 32 字节密钥（`` g_w`:D2Xq6Yxez-5{#3mfd=VcB.Qhsub ``）通过 AES-256-GCM 加密内容，直接就地截断（Truncate）并覆写原文件为 `12-byte nonce || ciphertext || 16-byte GCM authentication tag` 结构，随后重命名为 `<原文件名>.heartbreaker`。
  3. 在桌面写入 `README.txt` 勒索信并弹出基于 `eframe` 的图形化警告窗口索要 0.003 BTC 赎金（窗口内附带实际不可用且被禁用的 `"Decrypt Files"` 按钮）；若目录下无可加密目标文件，则直接跳过图形界面进入下一阶段。
* **真实诱骗原话 / 界面文案**：

> **【样本内嵌勒索窗口与提示字符串】**
> * `"HEARTBREAKER WARNING!"`（HEARTBREAKER 警告！）
> * `"Your system has been encrypted!"`（你的系统已被加密！）
> * `"Please send 0.003 BTC ..."`（请发送 0.003 BTC……）
> * `"Decrypt Files"`（解密文件 — 界面上处于禁用状态的伪按钮）
>
> **【关联框架 metacore 提权错误回退提示】**
> * `"Try running the program as administrator (e.g., sudo ./heartbreaker)."`（尝试以管理员身份运行该程序，例如 `sudo ./heartbreaker`。）

#### 阶段 4：内嵌源码自变换与调用 Cargo 重编译自替换

* **行为序列与强迫交互**：
  1. 当勒索窗口关闭（或无文件可加密）后，控制流返回 `main()` 并检测宿主环境是否安装 Rust/`cargo`；若缺少 `cargo`，木马会先尝试自动安装 Rust 工具链再继续。
  2. 随即调用 `rewrite()`，将编译期通过 Rust `include_str!` 宏内嵌于二进制数据段中的 `main.rs`、`build.rs` 及重建的 `Cargo.toml` 传入 `mimicore::morph()`。
  3. 变形引擎对代码标记区之间的内容执行去旧垃圾、变量随机重命名、插入 15 个无实际功能的哑函数并打乱函数顺序，随后在临时目录运行发布版编译并尝试用新生成的 Mach-O 覆盖替换当前正在运行的二进制文件，以此改变每代样本的静态哈希值。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **可逆的硬编码加密缺陷**：尽管采用了标准的 AES-256-GCM 认证加密与独立 12 字节 Nonce，但所有文件及样本均复用同一硬编码密钥 `` g_w`:D2Xq6Yxez-5{#3mfd=VcB.Qhsub ``，结合文件头部存储的 Nonce 可直接无损解密恢复，无需支付赎金。
* **基于源码自携带的跨代变形机制**：
  * 样本并非传统意义上的内存壳或指令级多态，而是利用 `include_str!("main.rs")` 与 `include_str!("../build.rs")` 将自身源码打包进 Mach-O 常量区。
  * 通过 `// METAMORPHIC_MARKER_START` 与 `// METAMORPHIC_MARKER_END` 定界符限定变异区间，每次重建前先正则清理上一代生成的 `func_*` 哑函数及随机变量，再重新生成 `r_*`（`metacore` 中为 `w_*`）随机标识符与 15 个 `func_*` 填充函数并乱序排列，使子代二进制同样携带下一代重构所需的变换后源码。
* **高熵就地覆写行为检测与对抗边界**：Objective-See 验证表明，尽管重编译改变了二进制字节与静态哈希，但基于 macOS Endpoint Security 框架监控“不可信进程高频截断并写入高信息熵数据后关闭文件”的行为启发式方案（如 `RansomWhere?`）仍可捕获并挂起进程；同时报告也客观指出此类行为检测属事后触发（挂起前已有少量文件可能被加密），且若攻击者刻意降速、拆分子进程或针对极小文件则可能引入绕过代价与检测挑战。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Heartbreaker: Analyzing Metamorphic macOS Ransomware & Endpoint Security Entropy Detection - Objective-See](https://objective-see.org/blog/blog_0x8A.html)
  * [Heartbreaker macOS Ransomware Threat: In-Place Downloads Encryption & Rust Self-Rebuild - Spectrum Security](https://www.spectrum.security/threats/heartbreaker-macos-ransomware)
