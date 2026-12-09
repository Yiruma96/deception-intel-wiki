# [事件] OBTS v8剖析macOS公证干净Swift加载器（Odyssey等）与Docker Desktop黑盒隔离免弹窗规避Gatekeeper及XProtect窃密案

* **攻击类型**：macOS 隔离防御规避（Isolated Defense Evasion：容器化载荷黑盒隐藏、无显性恶意代码公证加载器投递）
* **活跃时间与地区**：2025 年 10 月（Objective by the Sea v8 披露，溯源案例含 2025 年初 `ByBit` / `SAFE` 钱包事件及 Google H2 Cloud Threat Horizons 报告）· 全球（主要针对研发人员、安全工程师与加密资产团队）；定量指标显示轻量容器载荷镜像可控制在 150 MB 以下，Swift 原生调用 POC 代码不足 50 行，相关实战关联案件 `ByBit` 交易所因 `SAFE` 钱包开发者 macOS 终端失陷造成创纪录的 15 亿美元 ETH 被盗。
* **涉事软件与样本**：实战涉及 `Odyssey` 信息窃取木马（利用获 Apple 签名与公证的干净 Swift 下载器动态调用 `osascript`，后证书遭吊销）、`ByBit` / `SAFE` 钱包入侵链（疑似 DPRK Trade Traitor 组织使用的含 Docker 运行选项 Python 载荷）、Mandiant 响应的 2 起 DPRK 容器载荷攻击事件及 SpecterOps SO-CON 披露的红队容器化技法；滥用载体包括 `Docker Desktop`（`/var/run/docker.sock`、配置 `settings-store.json` / `settings.json`、`com.docker.backend`）、macOS Tahoe `Container Framework`（Container CLI、`api-server` XPC 守护进程、`com.apple.container*` 服务、`com.apple.Virtualization.VirtualMachine` / `com.apple.Virtualization.Virtual.PID`）、镜像及代码托管平台（Docker Hub、GitHub、PyPI、NPM）与 AI/ML 仿冒容器（MCP 服务或模型镜像）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：干净公证加载器投递与开发者语境诱骗

* **行为序列与强迫交互**：
  1. 攻击者构建仅包含基础网络请求或系统调用的“干净”加载器（如 `Odyssey` 窃密木马采用极简 Swift 程序，仅负责下载并触发 `osascript`，从而顺利通过 Apple 签名与公证检查，零告警穿过 Gatekeeper 与 XProtect）。
  2. 在投递形态上，载荷可借助 `.pkg`、`.dmg`、`.app` 或 PyPI/NPM 脚本包，结合编程挑战、调试协作、AI 模型及 MCP 服务等高频研发语境，诱导目标用户运行初始程序或从 Docker Hub、GitHub 拉取恶意容器镜像。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * `ByBit` / `SAFE` 钱包模拟案件中，初始访问 Python 应用向用户呈现两种执行路径，其中一项即诱导用户通过 Docker 容器运行该 Python 载荷。
> * 实战社会工程常将载荷包装为包含 Dockerfile 的编程测试、调试求助项目或 AI/MCP 工具容器，使拉取与启动镜像的操作契合研发人员的日常习惯。

#### 阶段 2：静默唤醒容器守护进程或对接原生容器框架

* **行为序列与强迫交互**：
  1. 在 `Docker Desktop` 环境下（即便软件当前未启动），低权限载荷检测本机环境后可修改用户态可写的 Docker 配置文件，在无 GUI 弹窗的情况下静默启用默认 Socket 与后台运行模式，随即通过 `/var/run/docker.sock` 的 RESTful API 从私有仓库拉取紧凑容器镜像（通常小于 150 MB）。
  2. 在 macOS Tahoe 环境下，不足 50 行的原生 Swift 客户端可直接调用系统新引入的 `Container Framework` 客户端 API，经 XPC 接口与 `api-server` 通信，自动获取 Linux VM 内核并拉取符合 OCI 规范的恶意镜像，全流程免用户权限提示。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：Linux VM 黑盒隔离运行与宿主机凭据收割

* **行为序列与强迫交互**：
  1. 容器启动时将宿主机高敏目录（如用户钥匙串、SSH 密钥与机密文档路径）挂载至容器内；内置轻量级非特权脚本（如仅在内存打包挂载目录并外传至远程文件托管平台的 Python 程序）在数秒内完成收割。
  2. 由于载荷完全运行于隔离的 Linux VM 内，Gatekeeper 与 XProtect 检查均不生效，且容器内部进程不直接穿越 Apple Endpoint Security 框架（ESF）；宿主机侧仅能观测到受信任且已签名的平台/官方二进制（`com.docker.backend`、`com.apple.Virtualization.VirtualMachine` 或 `com.apple.Virtualization.Virtual.PID`）代表容器执行常规文件与网络读写，难以与具体发起载荷或容器动作直接关联。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：现场清理与配置回滚抹除取证痕迹

* **行为序列与强迫交互**：
  1. 确认敏感数据成功外传后，恶意控制程序随即销毁运行完毕的容器实例并清理本地缓存镜像，同时将篡改过的 Docker 配置文件及守护进程状态还原至入侵前模样，整个攻击周期在数秒内结束且几乎不留持久化取证线索。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **“隔离防御规避”架构实质**：传统容器安全假设风险在于“容器逃逸向宿主渗透”，而“Bring Your Own Blackbox”模式反向将容器自身作为保护壳与执行器——容器镜像作为压缩文件系统快照天然避开二进制与脚本静态特征扫描，其运行时活动则隐匿于合法高噪的虚拟化进程信任伞下，且 macOS Tahoe 尚未提供针对容器创建、运行与删除的专属 ESF 事件，形成显著端侧检测盲区。
* **端侧防御与检测工程要点**：
  1. **容器控制面配置与拉起管控**：结合文件访问控制（如 Santa）锁定 Docker 配置文件，监控非官方进程（非 Docker Team ID `9BNSXJN65R`）篡改 `settings.json` / `settings-store.json`，并拦截由 `python*`、`node`、`open` 或未签名父进程异常启动 Docker 的行为。
  2. **原生容器 XPC 接口异常监测**：依托 ESF 的 `xpc_connect` 事件审计非 Apple 平台二进制向 `com.apple.container*` 系统服务的跨进程连接请求。
  3. **容器内层遥测基线化**：全面接入 Docker 容器日志与 OSQuery 容器表信息，建立开发者容器使用基线，重点排查匿名镜像拉取、宿主关键凭据目录挂载及秒级启停清理异常。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [This is BYOB: Bring your own Blackbox Isolated Defense Evasion on MacOS - OBTS v8](https://objectivebythesea.org/v8/talks/OBTS_v8_cWilhoit.pdf)
