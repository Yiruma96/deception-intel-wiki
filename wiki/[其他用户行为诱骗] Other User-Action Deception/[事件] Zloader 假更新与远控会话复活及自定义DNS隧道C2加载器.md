# [事件] Zloader 假更新与远控会话复活及自定义DNS隧道C2加载器

* **攻击类型**：定向初始访问木马 · 伪装更新文件投递与多协议隐蔽远控加载器（反沙箱环境绑定 + 自定义 DNS 隧道 / WebSocket C2 + 勒索软件初始访问跳板）
* **活跃时间与地区**：2015 年首次出现，沉寂约两年后于 2023 年 9 月复活；Zscaler ThreatLabz 于 2024 年 12 月分析 2.9.4.0 版本，并后续披露 2.11.6.0 与 2.13.7.0 演进版本 · 面向少数高价值企业 Windows 终端开展精准定向投放（非广撒网传播）
* **涉事软件与样本**：恶意家族 `Zloader`（别名 `Terdot`、`DELoader`、`Silent Night`，源自 Zeus 代码谱系；`BB3` 僵尸网络标识被中高置信度评估与 `Black Basta` 勒索软件初始访问相关）；代表伪装文件名包括通用更新名 `Updater.exe`、`Updater.dll` 及 `HexaPort.exe`、`SyncSuite.exe`、`OmniScript.dll`、`PixelSignal.dll`、`HexaLab.dll`、`XenoGraph.dll`、`GridCloud.dll`、`PhoenixHub.dll`、`XenoLogic.dll`；已知僵尸网络与活动标识涵盖 `Test`（1.0）、`Penta1` / `Penta2` / `BB3`（1.1）；披露 C2 基础设施包括 HTTPS 节点 `bigdealcenter.world`、`adsemail.com`、`adsmarks.com` 与 DNS 隧道节点 `ns1.brownswer.com`、`dt1.automotosport.net`；样本 SHA-256：`86ffd411b42d8d06bdb294f48e79393adeea586c56c5c75c1a68ce6315932881`、`01fc5c5fd03b793437ed707233d067b330fb68a2de87e9d8607c6b75caca6356`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：定向投递与伪装更新文件名落地

* **行为序列与强迫交互**：
  1. 复活后的 Zloader 放弃早期广撒网银行窃密模式，转为面向特定企业目标精准部署，用作勒索软件团伙的初始访问入口。
  2. 为兼顾投递灵活性与伪装效果，新版本在严格校验文件名机制之外新增 `Updater.exe` 与 `Updater.dll` 两个通用更新文件名（同时在各活动中配以 `SyncSuite.exe`、`HexaPort.dll` 等工具化命名），降低企业终端用户及运维人员对更新程序的警觉。
* **真实诱骗原话 / 界面文案**：原文为逆向技术报告，未披露面向受害者的具体社工话术或界面文案。

#### 阶段 2：反沙箱完整性校验与主机绑定安装

* **行为序列与强迫交互**：
  1. 载荷启动后首先校验自身文件名与 Windows 进程完整性级别：2.11.6.0/2.13.7.0 版本检测到高完整性管理员权限（`0x3000`）时主动退出，以规避常以管理员权限运行的自动化沙箱；仅在标准用户中完整性（安装至 `%APPDATA%`）或系统完整性（安装至 `%PROGRAMFILES%`）下继续部署。
  2. 在非测试版本（如 2.9.4.0）中，木马基于主机名、用户名与安装时间戳生成本机专属标识摘要，并在安装时将其回写至副本可执行文件内部、启动副本后删除原始文件；若副本被转移至分析环境导致校验失配则立即终止运行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：多协议隐蔽控制信道建立（HTTPS / 自定义 DNS 隧道 / WebSocket）

* **行为序列与强迫交互**：
  1. 完成宿主绑定后，木马解密内置静态配置并建立与远端基础设施的持久化通信，主通道沿用基于 Windows SSPI 的 HTTPS POST 通信，通过多层加密与随机长度 HTTP 头部字段对抗基于包长的网络检测。
  2. 2.9.4.0 起新增自研 DNS 隧道通道，初期经由 DNS A/AAAA 记录分片封装 TLS 流量；后续 2.13.7.0 版本进一步弃用域名生成算法（DGA），改为自定义会话密钥加密叠加 Base32 编码以消除明文 TLS 握手特征，支持按 JSON 配置切换 UDP、DoH 与 DoT 解析协议，并新增 WebSocket 连接升级能力以混入常规网页流量。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：交互式控机、域内侦察与勒索软件二阶段投递

* **行为序列与强迫交互**：
  1. 攻击者借助 2.9.4.0 引入的交互式命令行能力开展人工键盘操作，支持文件收发、进程查询与终止，以及加载执行后续可执行文件与内存载荷。
  2. 后续迭代版本进一步集成面向企业内网的 LDAP 目录查询能力，用于枚举域内对象与辅助横向移动，最终衔接 Black Basta 等勒索软件部署。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **反分析与环境锁机制**：样本综合运用文件名白名单检查、进程完整性级别过滤（刻意舍弃高完整性管理员执行以对抗沙箱）、基于本机特征的二进制自修改绑定，以及多轮异或混淆与动态 API 散列解析，显著提高静态逆向与脱机复现门槛。
* **静态配置演进**：配置密钥由早期明文硬编码演进为异或动态派生；DNS 解析器列表由紧凑字节序列重构为包含协议类型（UDP/DoH/DoT）、解析器地址与查询速率限制（QPS）的轻量 JSON 结构。
* **隐蔽通信与防御启示**：Zloader 核心战术集中在防御规避、命令与控制及内网发现三大层面——通过移除 DGA、以自定义编码替代隧道内标准 TLS 结构并补充 WebSocket 通道持续对抗网络特征检测。防御侧应重点监测非系统工具进程发起的高频异常 DNS 子域查询、非常规进程从 `%APPDATA%` 发起的 LDAP 域查询，以及 `Updater.exe`/`Updater.dll` 等低信誉文件的异常子进程链。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Technical Analysis of Zloader 2.9.4.0 - DNS Tunneling - Zscaler ThreatLabz](https://www.zscaler.com/blogs/security-research/inside-zloader-s-latest-trick-dns-tunneling)
  * [Technical Analysis of Zloader Updates - Zscaler ThreatLabz](https://www.zscaler.com/jp/blogs/security-research/technical-analysis-zloader-updates)
