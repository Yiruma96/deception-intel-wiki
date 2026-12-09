# [sample] 朝鲜 BotKing 组织 Rust crates.io 供应链投毒 ARM64 原生后门（t_rust_arm64 / 74d3447e）

* **攻击类型**：APT 供应链投毒 / 开发者构建期恶意依赖植入（Rust crates.io 仿冒与受控依赖包投放 ARM64 原生植入体）
* **活跃时间与地区**：活跃时间未在样本元数据中披露（关联朝鲜 Lazarus / Slow Pisces 跨代 macOS 行动，以及 Wiz 披露的 `arrayref` Rust 生态供应链投毒追踪）；主要针对使用 Apple Silicon（ARM64）Mac 的 Web3 与区块链开发者；未披露具体感染量与涉案金额。
* **涉事软件与样本**：
  * 投毒载体：仿冒或受控的 Rust `crates.io` 依赖包（关联 `arrayref` 生态供应链投毒）
  * 恶意家族：`BotKing`
  * 核心载荷：`BotKing/t_rust_arm64`（Mach-O ARM64 原生二进制，实测 `3,072,096` 字节，无加壳）
  * 代码签名状态：Ad-Hoc 临时签名（`signed=true, adhoc=true, signing_id="t_rust_arm64"`，无苹果开发者证书链与 Entitlements）
  * 样本哈希：核心载荷 SHA-256 `74d3447e7cf99c99ea01a16332ec27432dfb0f491e10e67cd118065a60483306`；原始档案记录归档 `BotKing.zip` SHA-256 `4abd1fc21cdc6b162b4f4c8476201c4cfad22c11e3c29dad354703a64f710471`
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/BotKing_74d3447e7cf9_BotKing.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/BotKing_74d3447e7cf99c99.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：供应链依赖投毒与工程引入

* **行为序列与强迫交互**：
  1. 攻击者通过被投毒的 Rust `crates.io` 开源依赖包（与公开追踪的 `arrayref` 供应链投毒手法高度重合）进入 Web3 及区块链开发者的工程依赖树。
  2. 整个接触过程依托正常的开源包依赖解析机制完成，无需额外发送钓鱼邮件或伪装独立安装程序。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：构建期静默落地与身份混入

* **行为序列与强迫交互**：
  1. 受害开发者在 Apple Silicon（ARM64）Mac 终端执行 `cargo build` 等正常构建流程时，恶意依赖包在构建脚本阶段静默拉起并落地原生 ARM64 可执行文件 `t_rust_arm64`。
  2. 该植入体采用 `signing_id="t_rust_arm64"` 的 Ad-Hoc 临时签名，以常规构建产物的形态混入开发者本地构建目录，全程无前端安装向导、权限弹窗或用户点击交互。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：宿主机指纹采集与子进程派生

* **行为序列与强迫交互**：
  1. 原生载荷启动后，调用 `sysctlbyname` 接口采集宿主机硬件与系统配置指纹信息。
  2. 通过 `posix_spawnp` 配合 `posix_spawn_file_actions_*` 及 `posix_spawnattr_*` 系列 API，以受控的文件描述符映射、进程组隔离与信号掩码属性派生外部受控子进程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：后续通信与窃密边界

* **行为序列与强迫交互**：
  1. 本地实测二进制明文中仅存在通用 Rust 网络与 TLS 协议栈字符串，未出现明文 C2 域名、特定加密钱包路径或 `launchd` 持久化标签。
  2. 结合同族行动特征，此类构建期植入体通常用于后续拉取载荷、窃取开发者钱包与驻留，但本样本的具体 C2 地址与二阶段窃密目标需依赖动态执行环境或后续载荷进一步取证。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 二进制架构与链接特征**：魔数为 `cffaedfe` 的 64 位 ARM64 原生 Mach-O 可执行文件，实测体积 `3,072,096` 字节，包含 `18` 个加载命令（`ncmds=18`）与 `193` 个符号（`sym_count=193`），采用纯原生静态链接编译，无脚本解释器或外挂运行时框架，亦未加壳或全量加密。
* **代码签名与权限配置**：`signed=true` 但 `adhoc=true`，仅附带本地临时签名标识 `signing_id="t_rust_arm64"`，无苹果开发者证书链（`certs=[]`）与 Entitlements 权限声明（`entitlements=[]`）。
* **核心导入符号清单**：
  * 进程派生与控制：`_posix_spawnp`、`_posix_spawn_file_actions_init`、`_posix_spawn_file_actions_adddup2`、`_posix_spawn_file_actions_destroy`、`_posix_spawnattr_init`、`_posix_spawnattr_setflags`、`_posix_spawnattr_setpgroup`、`_posix_spawnattr_setsigdefault`、`_posix_spawnattr_destroy`
  * 主机信息采集：`_sysctlbyname`
* **对抗隐藏与上下文混杂**：二进制内部去除明文 C2 与特定窃密路径（`urls=[]`），仅保留 Rust 生态通用依赖字符串（如 `getrandom` 的 Node.js ES module 提示、`HTTP/2.0`/`HTTP/3.0`、TLS 握手枚举、DigiCert/GlobalSign/SSL.com 等 TLS 根证书名称串及通用 plist DTD），高度贴合开发者正常编译产物上下文，降低基于明文 IOC 的静态检出率。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立新增网页全文（本档案基于 Objective-See 本地样本归档与静态逆向整理；随包 `BotKing/readme.txt` 附有 Wiz 关于 `arrayref` Rust 供应链攻击及 `@L0Psec` 的公开追踪引用；关联母事件档案为 `[APT] 朝鲜Lazarus与Slow Pisces跨代macOS行动（Dacls、WatchCat、GMERA、BotKing与RNStealer）.md`）。
* **真实下载样本**：
  * 核心载荷 SHA-256：`74d3447e7cf99c99ea01a16332ec27432dfb0f491e10e67cd118065a60483306`（`BotKing/t_rust_arm64`）
  * 归档记录 SHA-256：`4abd1fc21cdc6b162b4f4c8476201c4cfad22c11e3c29dad354703a64f710471`（`BotKing.zip`）
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/BotKing_74d3447e7cf9_BotKing.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/BotKing_74d3447e7cf99c99.bin`（另存解包实体路径：`诱骗类调研wiki/corpus/samples/unpacked/74d3447e7cf99c99/inner_extracted/74d3447e_t_rust_arm64`）
