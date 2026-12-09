# [sample] APT_Tibet_MacKontrol_Backdoor_d60f61f1：Tibet APT 伪装 .dmg 后缀的 macOS 无签名后门 MacKontrol.B 实样

* **攻击类型**：国家级 APT 面向 macOS 终端的定向后门投递（`.dmg` 磁盘映像后缀欺骗伪装 Universal Fat Mach-O 可执行体 + 会话登录项与 `LaunchAgents` 双重持久化 + 系统进程 AppleEvent 控制与远控命令执行）
* **活跃时间与地区**：由 F-Secure 与 AlienVault 追踪披露的 Tibet APT 行动 · 定向针对 NGO、外交机构及社会活动人士的 macOS 终端 · 原文与归档样本未披露具体受害人数或感染总量。
* **涉事软件与样本**：
  * **恶意家族与归档路径**：`MacKontrol-TibetAPT`（`MacKontrol.B`） · 归档内路径 `MacKontrol (MacControl, Tibet)/MacKontrol.B/MacKontrol.dmg`
  * **文件伪装特征**：文件名伪装为 `.dmg` 磁盘映像后缀，实测文件头魔数为 `cafebabe00000002`（`ppc + i386` Universal Fat Mach-O 原生可执行体，体积 `100,376` 字节，无 `koly` DMG 尾块）
  * **代码签名状态**：完全未签名（`signed=false`、`adhoc=false`、无代码签名证书与 Entitlements）
  * **核心持久化与控制 API**：`LSSharedFileListCreate`、`LSSharedFileListInsertItemURL`、`kLSSharedFileListSessionLoginItems`、`~/Library/LaunchAgents/`、`__Z29SendAppleEventToSystemProcessm`（`SendAppleEventToSystemProcess`）、`kPSNOfSystemProcess`、`_system$UNIX2003`、`_sysctl`
  * **样本 SHA-256**：主载荷 `d60f61f1f03a5011a0240694e110c6d370bf68a92753093186c6d14e26a15428`（原始归档包 `4e9c8f0b3bb2a394ed4d753415f0e0fddaea24060c0af8513612dcf36aa8b036`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/MacKontrol-TibetAPT_d60f61f1f03a_MacKontrol (MacControl, Tibet).zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/MacKontrol-TibetAPT_d60f61f1f03a5011.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：鱼叉投递与 `.dmg` 磁盘映像后缀伪装

* **行为序列与强迫交互**：
  1. 攻击者围绕 NGO 与外交及社会活动议题向目标投递恶意文件 `MacKontrol.dmg`（`100,376` 字节）。
  2. 该文件在文件名上刻意采用 macOS 用户高度熟悉的磁盘映像扩展名 `.dmg`，诱导受害者误以为是一个待挂载打开的常规软件镜像或资料镜像包。
* **真实诱骗原话 / 界面文案**：

> **【文件命名与外观伪装（实样直出）】**
> * 投递文件名：`MacKontrol.dmg`（不设任何应用自绘 GUI 弹窗，依赖 Finder 中的 `.dmg` 文件名后缀诱导用户直接双击触发执行）

#### 阶段 2：后缀与魔数背离触发 Mach-O 原生可执行体直跑

* **行为序列与强迫交互**：
  1. 与合法的 UDIF 磁盘映像不同，`MacKontrol.dmg` 尾部完全不包含 `koly` 元数据尾块（不构成任何有效磁盘镜像或文件系统），其头部实为 `cafebabe00000002` 魔数的 `ppc + i386` Universal Fat Mach-O 原生可执行二进制。
  2. 该二进制未携带任何 Apple 开发者签名或 Ad-Hoc 签名（`signed=false`、`adhoc=false`、无证书及 Entitlements），在早期 macOS 环境下或配合社会工程诱导用户直接运行后，无需挂载镜像即直接进入原生指令执行流。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段应用自绘交互弹窗或对话文本（样本无窗口标题或自绘提示框）。

#### 阶段 3：登录项注册、LaunchAgents 持久化与系统进程 AppleEvent 控制

* **行为序列与强迫交互**：
  1. **会话登录项持久化**：载荷导入并使用 Carbon/CoreServices 的 `LSSharedFileListCreate`、`LSSharedFileListInsertItemURL` 与 `kLSSharedFileListSessionLoginItems` / `kLSSharedFileListItemLast`，将自身注册进当前用户的会话登录自启动列表（Login Items），实现用户重启登录后自动拉起。
  2. **LaunchAgents 目录驻留**：二进制静态明文字符串同时包含 `Library/LaunchAgents/` 路径引用，配合登录项机制形成双重持久化驻留。
  3. **向系统进程发送 AppleEvent 控制指令**：导入 C++ 符号 `__Z29SendAppleEventToSystemProcessm`（`SendAppleEventToSystemProcess`）并引用 `kPSNOfSystemProcess`，具备向 macOS 系统进程直接发送 AppleEvent 实现系统级控制（如重启/休眠/注销或系统事件调度）的能力。
* **真实诱骗原话 / 界面文案**：本阶段均通过底层系统 API 在后台静默执行，未见向受害者弹出的诱骗提示。

#### 阶段 4：系统环境指纹采集、Shell 命令执行与远控通信边界

* **行为序列与强迫交互**：
  1. 载荷通过 `_sysctl` 获取宿主机硬件与操作系统环境指纹，并导入 `_system$UNIX2003` 执行任意 Shell 系统命令。
  2. 根据公开同族 `MacKontrol` 分析及当前实样符号特征，植入体在后台建立远控并执行文件窃取或系统操作；其具体 C2 域名/IP 与远控指令未硬编码于当前静态字符串表中，属于运行期动态通信阶段内容。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **文件魔数与容器欺骗实证（`MacKontrol.dmg`，`100,376` 字节）**：
  * 文件头魔数：`0xCAFEBABE`（`cafebabe00000002`，Mach-O Universal Fat 双架构二进制 `ppc + i386`），非合法 `.dmg` 磁盘映像格式（无 `koly` 尾块）。
  * 签名状态：完全无代码签名（`code_sig.signed=false`，`adhoc=false`，无证书链，无 `entitlements`）。
* **静态导入符号与关键字符串实证（实样二进制直出）**：
  ```text
  # 会话登录项持久化 API
  _LSSharedFileListInsertItemURL
  _kLSSharedFileListSessionLoginItems
  _kLSSharedFileListItemLast

  # 向系统进程发送 AppleEvent 的设备级控制符号
  __Z29SendAppleEventToSystemProcessm   (SendAppleEventToSystemProcess)
  _kPSNOfSystemProcess

  # 系统命令执行与主机指纹采集
  _system$UNIX2003
  _sysctl

  # 持久化路径字符串
  Library/LaunchAgents/
  ```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无外部新增网页报告链接（本篇为本地落盘实样独立逆向剖析；同平台 macOS 定向间谍战役参见仓库同目录 `[APT] APT28 OSX.Komplex与定向监控CDDS及CallMe针对macOS外交与社会活动人士的间谍行动`）。
* **真实下载样本**：
  * `MacKontrol-TibetAPT` (`MacKontrol.B / MacKontrol.dmg`)：Objective-See 公开恶意样本集归档 | 主载荷 SHA-256 `d60f61f1f03a5011a0240694e110c6d370bf68a92753093186c6d14e26a15428`（归档包 SHA-256 `4e9c8f0b3bb2a394ed4d753415f0e0fddaea24060c0af8513612dcf36aa8b036`）| 本地路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/MacKontrol-TibetAPT_d60f61f1f03a_MacKontrol (MacControl, Tibet).zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/MacKontrol-TibetAPT_d60f61f1f03a5011.dmg`
