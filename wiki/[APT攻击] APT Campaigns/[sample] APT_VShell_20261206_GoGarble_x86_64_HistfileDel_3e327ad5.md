# [sample] APT_VShell_20261206_GoGarble_x86_64_HistfileDel_3e327ad5（VShell macOS x86_64 Go 远控实样：Garble 符号混淆与 HISTFILE 反取证后门）

* **攻击类型**：APT 跨平台远控后门植入（Go 编译静态 Mach-O 远控植入体 · Garble 符号混淆与 Shell 历史反取证）
* **活跃时间与地区**：2026 年 12 月 6 日首次捕获（搭配 2026 年 11 月 14 日关联加载器 `Snowlight` 与同日配对 ARM64 变种构成 2026 Q4 定向渗透链） · 亚太及全球定向渗透目标 · 样本实测体积 `5,636,096` 字节（约 5.50 MB），同日另捕获配对 ARM64 精简变种 `5cd648be`（1.73 MB）
* **涉事软件与样本**：
  * **恶意家族**：`VShell`（跨平台 Go 远控后门；关联二阶段加载器 `Snowlight` / UNC5174）
  * **原始交付文件名**：`vshell_115_89_98_94_d64_3e327ad58e77.macho`
  * **载体形态与签名**：macOS `x86_64` 静态链接 Go Mach-O 可执行文件（`5,636,096` 字节，魔数 `cffaedfe07`；完全未签名，无 Apple Developer ID 证书与 Entitlements）
  * **关联 C2 基础设施**：`115[.]89[.]98[.]94`（原样本档案标记及交付文件名关联地址；同日配对 ARM64 变种 `5cd648be` 关联 `119[.]91[.]208[.]61`）
  * **高危行为与持久化机制**：`LaunchAgents` / `darwin-launchd` 后台持久化、交互式反向 Shell 环境变量 `HISTFILE=/tmp/.del` 反取证、主机与开发凭据/钱包信息搜集
  * **SHA-256 哈希**：`3e327ad58e7738129e41ded156d204fe655cee7e7e163232ee4b4303f26aec8c`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/VShell_3e327ad58e77_3e327ad58e7738129e41ded156d204fe655cee7e7e163232ee4b4303f26aec8c.zip`；解包实体：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/VShell_3e327ad58e773812.macho`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：前置社工或初始加载器投放落地

* **行为序列与强迫交互**：
  1. **定向投递与双阶段配合**：在 UNC5174 及相关定向入侵行动中，攻击者先通过前置社工投递、ClickFix 类终端诱骗或既有入侵据点（如 2026 年 11 月观测的 `Snowlight` 初始加载器）将 `VShell` 二阶段远控植入体投送至目标 macOS 主机。
  2. **双架构同步覆盖**：2026 年 12 月 6 日同日同时存在 `x86_64`（本实样 `3e327ad5`，5.50 MB）与 `ARM64`（`5cd648be`，1.73 MB）双架构版本，以适配 Intel 与 Apple Silicon 两种 macOS 终端环境。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（本实样为二阶段远控二进制，不携带前端钓鱼页面）。

#### 阶段 2：无签名静态 Go 二进制与混淆规避

* **行为序列与强迫交互**：
  1. **无签名大体积 Go 二进制落地**：该载荷编译为 `5,636,096` 字节的 `x86_64` Mach-O 可执行文件，未携带任何代码签名（`code_sig`、`signing_id`、`entitlements` 均为空）；若直接经浏览器下载落地可触发 Gatekeeper 拦截，在通过命令行/前置加载器落地执行时则绕开应用包弹窗检查。
  2. **Garble 编译期符号混淆**：载荷使用 Go 混淆工具 Garble 对包名及内部符号进行随机字符串重命名，降低静态特征与人工逆向可读性。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（载荷本身无任何图形界面或系统提示框）。

#### 阶段 3：静默后台驻留与交互式 Shell 启动

* **行为序列与强迫交互**：
  1. **无窗口后台运行**：二进制仅链接 `CoreFoundation.framework` 与 `Security.framework`，未包含前端界面或诱导弹窗文案，也不主动弹出系统密码框或诱导授权对话框。
  2. **LaunchAgents 持久化配置**：原样本档案记录及二进制内嵌字符串均指向 `launchd`（`darwin-launchd`），用于在受害者主机建立 `LaunchAgents` 后台持久化驻留。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（纯后台进程静默启动，无端内强迫交互弹窗）。

#### 阶段 4：加密隧道回连、反取证交互 Shell 与信息收割

* **行为序列与强迫交互**：
  1. **回连 C2 通道**：进程启动后依据交付配置连回远端控制端（本样本关联标注地址为 `115[.]89[.]98[.]94`；该 IP 未以明文形式出现在剥离/混淆后的二进制静态字符串中，由运行时解密或配置注入提供）。
  2. **注入 `HISTFILE=/tmp/.del` 抹除操作痕迹**：开启交互式反向 Shell 时，木马在环境中内置 `HISTFILE=/tmp/.del`，将终端命令历史重定向至临时销毁路径，避免在受害者 `~/.zsh_history` 或 `~/.bash_history` 中留下横向渗透与命令执行日志。
  3. **远程指令与凭据搜集**：作为 `VShell` 远控植入体，在受控终端上提供命令执行、文件传输、代理端口转发及主机/开发凭据、钱包相关数据搜集能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 二进制结构与未签名特征**：
  * 实测体积 `5,636,096` 字节，文件魔数 `cffaedfe 07000001`（64 位小端 `x86_64` Mach-O），包含 `13` 个加载命令（`ncmds=13`）、`LC_SYMTAB` 符号数 `10,932`；完全未进行 Apple 代码签名，无 `signing_id`、无证书链、无 `Entitlements`。
  * 动态链接框架仅见：
    ```text
    /System/Library/Frameworks/CoreFoundation.framework/Versions/A/CoreFoundation
    /System/Library/Frameworks/Security.framework/Versions/A/Security
    ```
* **Garble 编译期包名混淆与随机符号实证**：
  * 二进制符号/元数据段中大量存在 11 位随机包前缀（如 `Bv8s0uBqAhP`、`JTZ9LMOySM3`、`Owwsjh0nnJn`、`zttTMiID6r`、`zvrShl8PV3` 等），并与标准库结构及网络协议类型拼接，形成典型 Garble 混淆特征：
    ```text
    *Bv8s0uBqAhP.http2ErrCode
    *Bv8s0uBqAhP.b0WFU8
    *Bv8s0uBqAhP.bheqkO
    *Bv8s0uBqAhP.cEISyR
    *Bv8s0uBqAhP.EfTvKtJ
    *Bv8s0uBqAhP.VDrdt95
    ```
* **反取证 `HISTFILE` 重定向与 `launchd` 静态字节锚点**：
  * 在本地实样 `VShell_3e327ad58e773812.macho` 中直接检出明文环境变量串与后台守护进程标识（紧邻 Go HTTP 客户端标识之后）：
    ```text
    Go-http-client/1.1Go-http-client/2.0HISTFILE=/tmp/.del
    darwin-launchd
    ```
  * 同时，实样静态字符串密度极低（可打印字符比例仅约 `0.132`），且 `115[.]89[.]98[.]94` 等明文 C2 IP 与交互式弹窗文案均未以明文形式暴露，体现出 Go 静态大体积二进制结合 Garble 混淆与硬编码配置加密的对抗特性。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无新增独立外部网页报告（本档案依据原始样本逆向档案与本地落盘实样静态提取整理）。
* **真实下载样本**：
  * `VShell`（`vshell_115_89_98_94_d64_3e327ad58e77.macho`）| SHA-256：`3e327ad58e7738129e41ded156d204fe655cee7e7e163232ee4b4303f26aec8c` | 来源：`MalwareBazaar`（`live_malwarebazaar`） | 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/VShell_3e327ad58e77_3e327ad58e7738129e41ded156d204fe655cee7e7e163232ee4b4303f26aec8c.zip`；解包实体：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/VShell_3e327ad58e773812.macho`
