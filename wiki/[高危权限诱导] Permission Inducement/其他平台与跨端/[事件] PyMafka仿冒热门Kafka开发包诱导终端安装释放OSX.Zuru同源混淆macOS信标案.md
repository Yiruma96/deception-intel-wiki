# [事件] PyMafka仿冒热门Kafka开发包诱导终端安装释放OSX.Zuru同源混淆macOS信标案

* **攻击类型**：高危权限诱导 · 开源软件源拼写仿冒（Typosquatting）借开发者终端信任上下文投递跨平台远程控制信标
* **活跃时间与地区**：2022 年 5 月 17 日上架 PyPI，5 月 19 日经举报下架，5 月 20 日与 5 月 27 日分别由 Sonatype 与 SentinelLabs 公开披露 · 全球企业研发终端（覆盖 macOS、Windows 与 Linux） · 被仿冒的合法包 `pykafka` 累计下载超 4,240,305 次，恶意包 `pymafka` 下架前下载量约 300 次；VirusTotal 初期仅不足三分之一引擎检出（macOS 样本首报时检出率为 20/61）。
* **涉事软件与样本**：恶意 PyPI 包 `pymafka`（仿冒 Apache Kafka Python 客户端 `pykafka`），含 `pymafka-1.0.tar.gz`、`pymafka-3.0.tar.gz` 及安装脚本 `setup.py`；远端投放载荷包括 macOS 端 `MacOs`（本地落盘路径 `/var/tmp/zad`）、Windows 端 `win.exe`（本地落盘路径 `C:\Users\Public\iexplorer.exe`）与 Linux 端 `env`；核心家族为 Cobalt Strike 信标（macOS 载荷与 `OSX.Zuru` 存在同源二进制混淆段特征）；载荷分发与回连服务器涉及 `141.164.58[.]147`、`39.106.227[.]92` 及 `39.107.154[.]72`；关键 SHA-256 为 `pymafka-3.0.tar.gz`（`4de4f47b7f30ae31585636afd0d25416918d244fcc9dfe50967a47f68bb79ce1`）、`MacOs`（`b117f042fe9bac7c7d39eab98891c2465ef45612f5355beea8d3c4ebd0665b45`）与 `win.exe`（`137edba65b32868fbf557c07469888e7104d44911cd589190f53f6900d1f3dfb`）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：在 PyPI 上架拼写近似的仿冒包构筑输入陷阱

* **行为序列与强迫交互**：
  1. 攻击者瞄准广泛服务于企业级数据流基础设施的 Apache Kafka Python 客户端 `pykafka`，于 2022 年 5 月 17 日在 PyPI 官方包仓注册仅一字母之差的恶意包 `pymafka`。
  2. 包详情页刻意保持空白简介，依赖开发者在命令行高频安装依赖时的拼写误触形成被动引流。
* **真实诱骗原话 / 界面文案**：

> **【PyPI 仿冒包详情页界面文案】**
> * `"pymafka 1.0"`（仿冒包名称与版本号）
> * `"pip install pymafka"`（引导复制执行的终端安装命令）
> * `"No project description provided"` / `"The author of this package has not provided a project description"`（未提供项目描述）

![阶段 1 实景（报告原图）：PyPI 上架的仿冒包 pymafka 1.0 页面，无项目描述并提供 pip install pymafka 安装命令](../../assets/report_screenshots/p1_perm/www-sonatype-com-d959169a97_34bb9d88.png)

#### 阶段 2：诱导研发人员在终端主动执行安装触发钩子脚本

* **行为序列与强迫交互**：
  1. 企业 macOS 或跨平台开发者在配置 Kafka 开发环境时，于本地终端或 IDE 命令行误输入并执行 `pip install pymafka`。
  2. 包管理器在解析与安装源码包期间自动执行内嵌 `setup.py`，全过程隐藏在常规依赖安装输出中，未触发独立图形化安装确认或 Gatekeeper 隔离阻断。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：按操作系统分流拉取载荷并落盘至监控盲区

* **行为序列与强迫交互**：
  1. `setup.py` 自动探测宿主操作系统类型（`Windows`、`Linux` 或 `Darwin`），并向远端服务器分流请求对应平台的可执行载荷。
  2. 在 macOS（`Darwin`）端，脚本从 `141.164.58[.]147` 下载名为 `MacOs` 的 Mach-O 文件，静默写入非常规临时目录 `/var/tmp/zad`（区别于常见的 `/tmp` 或 `$TMPDIR`），赋予可执行权限并转入后台运行。
  3. 在 Windows 与 Linux 端，则分别将对应载荷落地至 `C:\Users\Public\iexplorer.exe`（拼写仿冒系统进程 `iexplore.exe`）或尝试自 `39.107.154[.]72` 拉取并执行 `env` 脚本。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 3 实景（报告原图）：Sonatype 披露的 pymafka 安装脚本 setup.py 跨平台分流与载荷落盘逻辑截图](../../assets/report_screenshots/p1_perm/www-sonatype-com-d959169a97_2df5e75c.png)

#### 阶段 4：复用终端权限上下文静默运行混淆信标回连控制端

* **行为序列与强迫交互**：
  1. 落地于 `/var/tmp/zad` 的载荷在开发者终端父进程上下文中直接拉起，继承终端既有文件系统与开发目录访问权限，向控制端（`39.106.227[.]92`）发起 Cobalt Strike 信标回连以等待远端指令。
  2. 由于载荷经过加壳与区段混淆处理，早期安全检测覆盖率较低，攻击者借此在企业开发机建立隐蔽初始接入点。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（报告原图）：macOS 恶意样本 MacOs 上传 VirusTotal 初期检出结果（20/61），多家引擎将其识别为 Cobalt Strike 信标变种](../../assets/report_screenshots/p1_perm/www-sonatype-com-d959169a97_a86d6ae4.png)

---

### 真实样本静态逆向与代码对抗特征

* **加壳与同源混淆特征**：SentinelLabs 分析证实，macOS 载荷 `MacOs` 外层采用 UPX 加壳以规避静态特征扫描；脱壳后的 Mach-O 文件（约 3.6 MB）与此前通过搜索引擎推广木马传播的 `OSX.Zuru` 载荷（脱壳后约 5.7 MB）在区段结构上高度同源——二者的 `__TEXT.__cstring` 与 `__const` 区段不仅大小一致，且哈希值完全相同（其中 `__TEXT.__cstring` 的 MD5 为 `c5a055de400ba07ce806eabb456adf0a`），各区段信息熵分布曲线亦高度吻合，表明攻击者复用了同一套 macOS Cobalt Strike 信标混淆构建工具链。
* **投递规避与防御重点**：攻击核心结合了“初始访问（供应链拼写仿冒）”与“防御规避（非标准临时目录落盘与加壳混淆）”两类策略。防护侧应部署私有包仓防火墙与拼写近似拦截策略，限制开发构建进程（`pip`/`python`）向裸 IP 下载可执行文件，并将 `/var/tmp` 目录的可执行文件写入与后台拉起纳入端侧实时监控范围。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [New 'pymafka' Malicious Package Drops Cobalt Strike on macOS, Windows, Linux - Sonatype](https://www.sonatype.com/blog/new-pymafka-malicious-package-drops-cobalt-strike-on-macos-windows-linux)
  * [Use of Obfuscated Beacons in 'pymafka' Supply Chain Attack Signals a New Trend in macOS Attack TTPs - SentinelOne](https://www.sentinelone.com/labs/use-of-obfuscated-beacons-in-pymafka-supply-chain-attack-signals-a-new-trend-in-macos-attack-ttps)
* 本地真实样本总库归档（SHA-256 `b117f042fe9bac7c7d39eab98891c2465ef45612f5355beea8d3c4ebd0665b45`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/Unknown_b117f042fe9bac7c7d39eab98891c2465ef45612f5355beea8d3c4ebd0665b45.zip`
