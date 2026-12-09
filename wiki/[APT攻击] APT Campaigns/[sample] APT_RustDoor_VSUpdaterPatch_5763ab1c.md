# [sample] 朝鲜关联 RustDoor 假 Visual Studio 更新补丁 macOS 后门（VisualStudioUpdater_Patch 实样）

* **攻击类型**：APT 定向鱼叉投递 · 假冒 Visual Studio IDE 更新补丁的 macOS Universal Fat Rust 后门
* **活跃时间与地区**：历史样本池归档（`ObjectiveSee_Local`） · 归属关联朝鲜相关 `RustDoor` 家族（原档案提及与 Bitdefender 披露及 ALPHV 生态交叉关联） · 原档案未披露具体受害地区、发案数量与涉案金额
* **涉事软件与样本**：伪装二进制 `VisualStudioUpdater_Patch`（`6,964,136` 字节 Universal Fat Mach-O，`x86_64` + `arm64`，未签名） · 实测字符串片段含 `hxxp://88[.]214[.]26[.]026/os_versionsrc/main[.]rspwdidgateway/` 及构建路径 `/Users/ms57/.cargo/registry/src/index[.]crates[.]io-6f17d22bba15001f/...`（原档案另记有参考 C2 `88[.]214[.]26[.]22`、伴生诱饵 `turkishfurniture[.]blog/job.pdf` 及 `untitled-dd1ea4130d7fcda2` ad-hoc 标识，未在当前单包实样中直接检出） · 归属家族 `RustDoor` · 平台 `macOS` · SHA-256：`5763ab1ccadc2724d6ec728926eb4dc574a6005a8456a65035dee5edb3cc2a0a`（归档参考哈希 `28f3d0e04cecd1e87f2aaa2f37e0c5ac76a32d55f6e6c2039afe64e29d433419`） · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/RustDoor_5763ab1ccadc_RustDoor.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/RustDoor_5763ab1ccadc2724.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假 IDE 更新补丁伪装与投递

* **行为序列与强迫交互**：
  1. 攻击者将 `6.96 MB` Universal Fat Rust 编译二进制命名为 `VisualStudioUpdater_Patch`，伪装为面向软件开发者的 Visual Studio 更新补丁进行定向投递。
  2. 据原档案记录，同套件伴生脚本亦会在初始阶段下载并展示 PDF 文档作为掩护，分散目标注意力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导运行与后台静默派生进程

* **行为序列与强迫交互**：
  1. 利用开发者对 IDE 补丁更新的信任，诱导目标主动打开该未签名二进制（`signed=false`），绕过常规自动拦截流程。
  2. 结合后台无主窗口运行特征降低感知，并通过 `posix_spawn` 系列系统调用派生子进程、重定向标准输入输出及调整进程组。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：系统敏感框架访问与远程通信

* **行为序列与强迫交互**：
  1. 二进制静态链接 `Security`、`DiskArbitration`、`IOKit` 与 `SystemConfiguration` 框架，具备访问系统钥匙串、磁盘卷宗、硬件设备及网络配置的接口能力。
  2. 通过内嵌或分片的 HTTP 通信逻辑向远端服务器发起回连与状态交互；原档案亦记载该家族具备 `LaunchAgents` 持久化及浏览器/钱包凭据窃取能力，但本地实样核心字符串多处于加密或分片状态。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 架构与签名属性（实样 `5763ab1c...`，`6,964,136` 字节）**：
  * 文件头魔数为 `0xCAFEBABE`，包含 `x86_64` 与 `arm64` 双架构；本地字节核验显示 `code_sig.signed=false`，无有效签名证书与 Entitlements。
* **关键导入符号与系统框架引用**：
  * `LC_SYMTAB` 导入 `_posix_spawnp`、`_posix_spawn_file_actions_adddup2`、`_posix_spawnattr_setpgroup` 用于子进程创建与句柄重定向。
  * 链接 `/System/Library/Frameworks/Security.framework/Versions/A/Security` 以及 `DiskArbitration`、`IOKit`、`SystemConfiguration` 框架。
* **构建残留与字符串分片特征**：
  * 二进制内残留 Rust 开发者构建路径 `/Users/ms57/.cargo/registry/src/index[.]crates[.]io-6f17d22bba15001f/...`、依赖包引用及错误串 `reportError: failed to change dir`。
  * 可见分片或拼接形态 URL 串 `hxxp://88[.]214[.]26[.]026/os_versionsrc/main[.]rspwdidgateway/`，其余主体配置与 C2 字符串未以完整明文暴露。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇由原样本归档记录及本地实样静态核验整理，关联父级事件档案 `wiki/[APT攻击] APT Campaigns/[APT] RustDoor与GateDoor伪装Visual Studio更新的朝鲜关联macOS后门.md`）
* **真实下载样本**：
  * 来源池：`ObjectiveSee_Local` · SHA-256：`5763ab1ccadc2724d6ec728926eb4dc574a6005a8456a65035dee5edb3cc2a0a`
  * 本地样本总库原始归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/RustDoor_5763ab1ccadc_RustDoor.zip`
  * 本地样本总库解包实样：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/RustDoor_5763ab1ccadc2724.bin`
