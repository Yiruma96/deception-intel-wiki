# [事件] OBTS v6剖析macOS文件系统级攻击Lateralus借危险重命名与路径控制绕过用户级TCC数据库目录隔离

* **攻击类型**：macOS 隐私隔离绕过（TCC Bypass）与本地权限提升（LPE） / 文件系统原语滥用（危险重命名与路径竞态及用户挂载混淆）
* **活跃时间与地区**：2023 年（Objective by the Sea v6 演讲《Unexpected, Unreasonable, Unfixable: Filesystem Attacks on macOS》公开披露，作者 Gergely Kalman） · 全球 macOS 终端 · 定量指标：披露 5 项重点分析漏洞（`CVE-2023-32407`、`CVE-2023-32422`、`batsignal`、`CVE-2023-40443`、`CVE-2023-32428`）及 2 项相关案例（`CVE-2023-38571`、`CVE-2023-32364`）；原文未披露在野感染统计
* **涉事软件与样本**：披露漏洞与研究代号：`lateralus`（`CVE-2023-32407`，Metal 库危险重命名 TCC 绕过）、`sqlol`（`CVE-2023-32422`，`libsqlite` 调试日志写操作 TCC 绕过）、`batsignal`（无独立 CVE，Spotlight LPE，撞车 `CVE-2022-32801` 及其绕过变体）、`alfred`（`CVE-2023-40443`，Spotlight 挂载点迁移 LPE）、`badmalloc`（`CVE-2023-32428`，`MallocStackLogging` 结合 SUID `crontab` LPE），以及删减提及的 `librarian`（`CVE-2023-38571`，`Music` 重命名 TCC 绕过）与沙箱逃逸（`CVE-2023-32364`）；涉及系统组件：`~/Library/Application Support/com.apple.TCC/`（`TCC.db`）、`Metal` 框架（`NSFileManager createFileAtPath`）、`libsqlite`（`SQLITE_ENABLE_SQLLOG`）、`Music` 应用（持有 FDA 与可写 `Cache.db`）、`Spotlight`（`mds`、`mds_stores`、`mdworker`、`VolumeConfiguration.plist`）、`MallocStackLogging.framework`、`crontab`；无关联本地下载实样

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：规避受保护目录直写拦截并筛选特权文件原语

* **行为序列与强迫交互**：
  1. 尽管 SIP 与沙箱禁止普通进程直接读写 `~/Library/Application Support/com.apple.TCC/` 目录下的 `TCC.db`，但 macOS 并未像 Android 那样以独立 UID 隔离各应用文件边界，且系统中存在大量持有高权限或完全磁盘访问权（FDA）的组件。
  2. 攻击者通过审计 `open()`、`rename()`、`access()` 等传统 POSIX 系统调用中的符号链接处理缺失、环境变量调试开关及竞态窗口，构建实现 TCC 绕过（需同时满足完整路径控制与内容控制）或本地提权（LPE）的迂回路径。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：借危险重命名与调试日志特性获取路径及内容控制（Lateralus / sqlol）

* **行为序列与强迫交互**：
  1. 在 `lateralus`（`CVE-2023-32407`）中，Apple Metal 图形库依据环境变量将管线数据写入指定文件，底层 `Foundation` 框架的 `NSFileManager createFileAtPath` 先创建随机临时文件，再调用跟随符号链接的 `rename()` 完成目标替换；攻击者在可控目录内读取临时文件写入受控内容，同时循环原子交换目录与符号链接，从而将写入重定向至受保护位置完成 TCC 绕过。
  2. 在 `sqlol`（`CVE-2023-32422`）中，macOS 生产版 `libsqlite` 错误开启了 `SQLITE_ENABLE_SQLLOG` 调试特性，可通过环境变量强制将打开的数据库转储至可跟随符号链接的指定位置；配合具备 FDA 权限且拥有可写 `Cache.db` 的 `Music` 应用，攻击者可将伪造的 TCC 表结构混入合法数据库并借符号链接直接覆盖 `TCC.db`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：滥用用户态卷挂载与文件描述符泄漏实施本地提权（batsignal / alfred / badmalloc）

* **行为序列与强迫交互**：
  1. 针对运行于 `root` 权限且拥有 FDA 的 Spotlight 守护进程（`mds` / `mds_stores`），`batsignal` 与 `alfred`（`CVE-2023-40443`）连续利用非特权用户可挂载和离线编辑磁盘镜像的特性绕过防护：先后包括离线微调 HFS+ 目录名绕开 `.Spotlight-V100` 路径校验、借 Union 联合挂载与系统盘硬链接替代被封禁的符号链接（后由 SIP 禁用联合挂载修补），以及在挂载点与 `mdworker` 正则放行的临时目录之间高频切换挂载位置并借助 `VolumeConfiguration.plist` 重建机制写入系统特权配置。
  2. 在 `badmalloc`（`CVE-2023-32428`）中，环境变量可迫使 `dyld` 将 `MallocStackLogging` 注入任意程序；因其在校验目标目录时存在 `access()`/`open()` 竞态、打开文件仅用 `O_NOFOLLOW` 而未设 `O_NOFOLLOW_ANY`，且未添加 `O_CLOEXEC` 关闭继承标志，攻击者可利用 SUID 程序（如 `crontab`）启动外部编辑器的机制继承高权限打开的文件描述符完成本地提权。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：静默接管隐私授权边界与端侧防御加固方向

* **行为序列与强迫交互**：
  1. 上述文件系统逻辑缺陷使低权限载荷能够全程免交互弹窗直接读写篡改 `TCC.db`（进而获取摄像头、定位、通讯录与全盘访问权）或修改 `/etc/sudoers` 等系统关键文件达成 `root` 提权。
  2. 研究者强调单纯基于路径正则的防御无法应对挂载点重定位、硬链接与符号链接并发切换；端侧安全监控需依托 Endpoint Security 审计对 `~/Library/Application Support/` 上级路径的异常重命名、磁盘挂载迁移及特权文件原子替换行为。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **`rename()` 原子替换竞态根因（`CVE-2023-32407`）**：`NSFileManager createFileAtPath` 遵循“创建 `.dat.nosyncXXXX.XXXXXX` 临时文件 → 写入数据 → `rename()` 移至目标名”的流程。由于 POSIX `rename()` 对路径末端及父级组件中的符号链接默认跟随解析且源、目的路径分步查找，结合 `renamex_np()` / `RENAME_SWAP` 进行目录与符号链接原子互换即可打破写入路径隔离。
* **缺失 `O_NOFOLLOW_ANY` 与 `O_CLOEXEC` 导致的跨权泄漏（`CVE-2023-32428`）**：`MallocStackLogging` 虽限制了文件权限并随机化文件名，但其防御存在三处设计缺口：先 `access()` 后 `open()` 构成典型 TOCTOU 窗口；`open()` 仅使用 `O_NOFOLLOW` 校验末端节点，未启用 `O_NOFOLLOW_ANY` 拦截中间父目录符号链接；且打开描述符未设置 `O_CLOEXEC`，使其在 SUID 进程派生子进程时发生跨特权边界泄漏。
* **正则白名单与文件系统感知缺失（`batsignal` / `CVE-2023-40443`）**：早期 Spotlight 沙箱规则基于静态路径正则（如放行 `/private/var/folders/[^/]+/[^/]+/[CT]/com.apple.metadata.mdworker`）控制访问，未感知用户态卸载、Union 挂载与挂载点移动等底层 VFS 状态变化。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Unexpected, Unreasonable, Unfixable: Filesystem Attacks on macOS - OBTS v6](https://objectivebythesea.org/v6/talks/OBTS_v6_gKalman.pdf)
