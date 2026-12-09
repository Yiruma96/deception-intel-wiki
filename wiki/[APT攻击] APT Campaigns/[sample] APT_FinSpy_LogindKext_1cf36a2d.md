# [sample] 商业监控套件 FinSpy 伪装 macOS 系统登录服务 logind 与内核扩展实样（1cf36a2d）

* **攻击类型**：商业 APT 间谍套件 · macOS 系统守护进程名称冒充（`logind`）、内核扩展（`.kext`）捆绑与隐蔽监控
* **活跃时间与地区**：历史在野归档样本（Objective-See 恶意样本库收录） · 跨地区定向监控行动
* **涉事软件与样本**：
  * **伪装服务名与归档目录**：`logind`（框架归档目录名 `org.logind.ctp.archive`）
  * **核心载荷路径**：`FinSpy/org.logind.ctp.archive/storage.framework/Contents/MacOS/logind`
  * **核心 Mach-O 属性**：64 位 Mach-O（magic `cffaedfe`，`x86_64` 架构，体积 `536,860` 字节，`ncmds=14`、`sym_count=1`、无有效签名/Entitlements/证书链）
  * **同包附属组件（共 23 项归档成员）**：含 `logind.kext/Contents/MacOS/logind`（`20,392` 字节，SHA-256 `65c89525...1cce5`）、`storage.framework`、`7f.bundle`、`logind.plist`、`helper2`、`helper3`、`dataPkg` 及 `7FC.dat`、`AAC.dat`、`80C.dat` 等数据资源文件
  * **恶意家族**：`FinSpy`（FinFisher）
  * **核心载荷 SHA-256**：`1cf36a2d8a2206cb4758dcdbd0274f21e6f437079ea39772e821a32a76271d46`
  * **外层归档 `FinSpy.zip` SHA-256**：`a8626b9447fe0eef4370c2a3d47760b8f162e67dc09659e16d4abae90c35ced8`（体积 `8,453,428` 字节）
  * **样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/FinSpy_1cf36a2d8a22_FinSpy.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/FinSpy_1cf36a2d8a2206cb.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装框架包定向投递落地

* **行为序列与强迫交互**：
  1. 攻击者以 FinSpy 框架归档形态（`FinSpy/org.logind.ctp.archive/`）向目标 macOS 主机投放载荷包。
  2. 归档内同时打包冒充系统登录服务名称的可执行体 `logind`（位于 `storage.framework/Contents/MacOS/logind`）、内核扩展 `logind.kext`、配置文件 `logind.plist`、辅助组件 `helper2`/`helper3` 与加密资源文件（`dataPkg`、`7FC.dat`、`AAC.dat`、`80C.dat`）。
* **真实诱骗原话 / 界面文案**：原文与本地实样字节均未披露本阶段投递诱饵文案。

#### 阶段 2：无界面执行与系统服务名掩护

* **行为序列与强迫交互**：
  1. 本地解包后的内层 Mach-O 主载荷（`1cf36a2d_logind`）本身无任何图形界面资源或明文窗口提示字符串，执行文件直接命名为 `logind`，在进程列表与框架路径中模仿 macOS 原生认证/登录相关基础设施以降低排查警觉。
  2. 结合 FinSpy 同族公开分析，商业间谍套件在安装与提权环节常配合系统组件更新或管理员认证提示获取高权限执行授权（注：当前剥离符号的 `1cf36a2d_logind` 静态字节本身不包含明文弹窗字符串或提权 API 符号）。
* **真实诱骗原话 / 界面文案**：本地实样二进制静态字节未包含任何弹窗或界面文案（同族背景提示参考以无引号说明区分）。

#### 阶段 3：内核扩展加载与 `launchd` 持久化部署

* **行为序列与强迫交互**：
  1. 归档中同时配套了 `logind.plist` 持久化配置与 `logind.kext/Contents/MacOS/logind` 内核扩展模块（`20,392` 字节），配合 `7f.bundle` 与 `helper2`、`helper3` 构成多模块协同驻留架构。
  2. 结合 FinSpy 家族分析，部署完成后恶意组件借助 `launchd` 实现系统启动自驻留，并加载内核扩展获取底层系统事件与 I/O 拦截能力（具体加载命令与调用序列因主程序符号表完全剥离而在静态字节中不可见）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面文案。

#### 阶段 4：隐蔽监控与本地敏感数据采集

* **行为序列与强迫交互**：
  1. 归档附带的 `dataPkg` 及多份 `.dat` 资源文件（`7FC.dat`、`AAC.dat`、`80C.dat`）用于承载加密配置或模块载荷。
  2. 按 FinSpy 商业监控套件机制，驻留成功后长期在后台截获本地文档、通讯记录与音频数据并向控制端外传（受限于本样本符号表剥离与字符串加密，具体 C2 域名与通信协议无法从静态明文直接读取）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面文案。

---

### 真实样本静态逆向与代码对抗特征

* **高度剥离的 Mach-O 二进制结构**：
  * 解包后的核心载荷 `1cf36a2d_logind` 为 64 位 Mach-O 可执行文件（magic `cffaedfe`，`x86_64`，体积 `536,860` 字节），包含 `14` 个加载命令（`ncmds=14`），但符号表被剥离至仅剩 `sym_count=1`。
  * 二进制无代码签名与授权配置（`signed=false`、`adhoc=false`，`entitlements` 与 `certs` 均为空），静态明文字符串、硬编码 URL、API 符号及 Objective-C 方法名均被剥离或隐藏。
* **多组件捆绑与系统命名伪装**：
  * `FinSpy.zip` 压缩归档（密码 `infect3d` / `infected`）共包含 `23` 个成员，利用 `org.logind.ctp.archive` 目录层级将主程序 `storage.framework/Contents/MacOS/logind`、内核扩展 `logind.kext/Contents/MacOS/logind`（`20,392` 字节）及 `logind.plist` 统一冠以 `logind` 命名，借系统服务名称实现文件级与进程级伪装。
  * 载荷及配置拆分为 `7f.bundle`、`helper2`、`helper3`、`dataPkg` 与 `7FC.dat`/`AAC.dat`/`80C.dat` 等独立文件，降低单一静态特征暴露面。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原样本归档及关联主事件页（[[[APT] FinSpy与GravityRAT商业及区域APT跨平台macOS监控与伪装聊天木马]]）未附独立外部网页报告链接，样本源自 Objective-See 公开 macOS 恶意样本归档 `FinSpy.zip`。
* **真实下载样本**：
  * 核心 Mach-O SHA-256：`1cf36a2d8a2206cb4758dcdbd0274f21e6f437079ea39772e821a32a76271d46`
  * 外层归档 SHA-256：`a8626b9447fe0eef4370c2a3d47760b8f162e67dc09659e16d4abae90c35ced8`
  * 样本总库归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/FinSpy_1cf36a2d8a22_FinSpy.zip`
  * 样本总库载荷：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/FinSpy_1cf36a2d8a2206cb.bin`
  * 本地解包路径：`诱骗类调研wiki/corpus/samples/unpacked/1cf36a2d8a2206cb/inner_extracted/1cf36a2d_logind`（原归档：[FinSpy.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/FinSpy.zip)）
