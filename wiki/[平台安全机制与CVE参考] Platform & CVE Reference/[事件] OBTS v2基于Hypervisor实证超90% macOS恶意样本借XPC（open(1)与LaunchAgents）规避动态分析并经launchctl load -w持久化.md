# [事件] OBTS v2基于Hypervisor实证超90% macOS恶意样本借XPC（open(1)与LaunchAgents）规避动态分析并经launchctl load -w持久化

* **攻击类型**：防御规避与持久驻留（基于 XPC 跨上下文进程拉起逃逸动态监控及 `LaunchAgents` 标准化持久化）
* **活跃时间与地区**：2019 年 6 月（OBTS v2 披露）· 全球 macOS 生态 · Hypervisor 动态分析实证超过 **90%** 的 macOS 恶意样本使用 XPC/跨进程通信实现进程派生逃逸与持久化控制。
* **涉事软件与样本**：实证案例家族包括 `OSX.Komplex`（持久化路径涉及 `/Users/Shared/.local/kextd`、`/Users/Shared/com.apple.updates.plist` 与 `~/Library/LaunchAgents/com.apple.updates.plist`）及 `OSX.ColdRoot`（Pascal 编写的 RAT，涉及键击日志文件 `/private/var/tmp/adobe_logs.log`、辅助功能数据库自添加与 `LaunchDaemon` 驻留，原 C2 已下线）；机制验证涉及模拟 XPC 服务标识 `com.evil.xpc-downloader`；未披露具体样本 SHA-256 哈希或开发者证书。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：载荷落地与规避传统进程派生监控

* **行为序列与强迫交互**：
  1. 恶意程序在用户态落地后，避免直接调用传统的进程创建与执行接口以逃避常规基于父子进程树的行为监控。
  2. 超过 90% 的 macOS 恶意样本广泛转向系统底层的 XPC 消息、XPC RPC、CFPort、MIG 与 Mach 进程间通信机制，并常借助未公开的 `bplist16` 序列化格式封装调用参数，使 `ProcInfo`、`dtrace` 等运行于系统内的观测工具难以衔接上下文。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：借 XPC 与 `open(1)` 跨上下文拉起孤儿化子进程

* **行为序列与强迫交互**：
  1. 恶意进程通过向 `launchd` 提交包含任务描述符（如 `SubmitJob`）的 XPC 请求，或借助 `open(1)`、LaunchServices 与 `NSXPCConnection` 按需拉起指定辅助服务与目标程序。
  2. 目标进程最终作为 `PID 1`（`launchd`）的直接子进程运行，从而完全脱离原始恶意样本的父子进程关联链，令常规动态分析沙箱丢失后续执行轨迹。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：隐藏目录释放与 `LaunchAgents` 三步持久化

* **行为序列与强迫交互**：
  1. 以 `OSX.Komplex` 为典型代表，macOS 样本高度标准化地执行三步持久化流程：首先将内嵌载荷释放或拷贝至系统隐藏路径（如 `/Users/Shared/.local/`）。
  2. 随后向 `~/Library/LaunchAgents/` 写入自启动 `.plist` 配置文件并借助 `launchctl load -w`（底层实质为向 `launchd` 发送 XPC 启用指令）立即激活持久驻留；部分家族（如 `OSX.ColdRoot`）同时改写辅助功能授权库并注册 `LaunchDaemon`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：跨上下文隐蔽执行与终端窃密

* **行为序列与强迫交互**：
  1. 取得持久驻留或辅助功能访问权限后，衍生进程与驻留服务在独立上下文中静默执行文件管理、进程控制及窃密任务。
  2. 在 `OSX.ColdRoot` 实测分析中，驻留组件利用 SkyLight（CoreGraphics）事件监听接口捕获键盘敲击并写入伪装临时日志 `/private/var/tmp/adobe_logs.log`，同时调用显示图像抓取接口将桌面截图编码为 JPEG 流经 Socket 回传至 C2 服务器。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Hypervisor 级 TDP 隔离监控机制**：为克服系统内插桩易被恶意代码察觉且缺少跨层函数追踪工具的局限，研究者采用硬件辅助虚拟化中的二维分页（Two-Dimensional Paging, TDP）实现透明度监控——将目标可执行文件与系统动态库/内核划分为两个内存集合并交替限制执行权限，跨边界调用将触发页故障陷入 Hypervisor 层，在无需修改客户机 OS 且对内核隐蔽的条件下完整保留 Objective-C 与底层系统调用语义。
* **Objective-C 运行时自省与 XPC 端口接力跟踪**：鉴于 Objective-C 类簇与协议导致静态函数原型难以直接解码参数，分析器在 Hypervisor 中通过 `isa_t` 掩码（`ISA_MASK = 0x00007ffffffffff8ULL`）并结合 `dyld` 共享缓存中的 `__DATA` 段偏移高效解析运行时对象真实类名；同时针对 XPC 异步唤醒特性，系统拦截解析 `xpc_pipe_routine` 等底层消息中的 Mach 端口句柄并登记为待追踪目标（pending xpc target），一旦 `launchd` 将接收端口分配给新拉起的恶意服务进程，监控器即刻接力跟踪新进程全部行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Hypervisor-based Analysis of macOS Malware - OBTS v2](https://objectivebythesea.org/v2/talks/OBTS_v2_Seele.pdf)
