# [事件] SentinelOne拆解macOS磁盘映像两步右键打开向导：伪Install PKG图标实为指向.hidden隐藏目录AES加密脚本的Finder替身案

* **攻击类型**：高危权限诱导与防御规避 / macOS DMG 两步右键绕过 Gatekeeper 诱骗及隐藏脚本解密执行（初始访问与防御规避）
* **活跃时间与地区**：2025-04-28 报告更新（覆盖自 `Shlayer` 推广的隐藏脚本范式，并横向剖析 2021 年 9 月 `OSX.Zuru`、`pymafka` 与 `CrateDepression` 等跨阶段 macOS 载荷演化） · 全球（macOS 企业与个人终端；原文未披露单一活动的总感染规模或涉案金额）
* **涉事软件与样本**：核心演示家族为 `Bundlore.E`（商品化广告软件与 PUP 投递平台，沿用 `Shlayer` 手法），典型伪装载体包括 `Player_253.app`（应用包内脚本路径 `/Volumes/Player/Player_253.app/Contents/MacOS/MUwj3QKorpMfT39foaHiE5Cf6oBSVw`）与挂载卷宗内伪装 `Install PKG` 图标（实为指向 `.hidden` 隐藏目录脚本的 Finder 替身）；首阶段磁盘映像观测到通过 AWS S3（`s3.amazonaws.com`）分发；原文关联样本哈希：`ffb2d3e70fcef59935aaa716b4637b252922277e38740d889d256ae12a6ae4ea`（SHA-256，Bundlore App Bundle 脚本样本）、`2070b149b7d99cd4b396a8b78de5a28c1f2b505a`（SHA-1，对应 SHA-256 `1dc8b1c97dfaae22f1c6514b6e05e4bf72dbf69bae747da21844739010219bed`，DMG 替身脚本样本）；报告延伸对比家族含 `XCSSET`（SHC 编译脚本）、`OSX.Zuru` / `pymafka`（伪装 iTerm2、MS Remote Desktop、SecureCRT、Navicat 14，落地 `/private/tmp/GoogleUpdate` 与 `/private/var/tmp/zad`，`__cstring` 节 MD5 为 `c5a055de400ba07ce806eabb456adf0a`）、run-only AppleScript 及 Go 语言 `Poseidon`（Mythic）与 `Sliver`（伪装 `softwareupdate`）植入体

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：内容诱饵引流与 DMG 磁盘映像挂载

* **行为序列与强迫交互**：
  1. 商品化广告软件与 PUP 投递平台（如 `Bundlore`、`Shlayer` 系活动）通过内容诱饵将定制 `.dmg` 磁盘映像托管于云存储（观测到 AWS S3 链接）并诱导 macOS 用户下载。
  2. 受害者双击下载的 `.dmg` 文件将其挂载为本地卷宗，触发攻击者预先编排的定制 Finder 窗口视觉界面。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：两步图文向导诱导手动绕过 Gatekeeper

* **行为序列与强迫交互**：
  1. 挂载后的磁盘映像窗口直接向用户展示两步图文操作向导，引导用户不要按常规双击，而是右键点击窗口中的 `Install PKG` 图标并选择“打开”。
  2. 该交互设计专门诱导用户亲手豁免 macOS 内建的 Gatekeeper 未验证来源拦截机制。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 挂载磁盘映像后，窗口呈现两步图文操作说明，催促用户右键点击 `Install PKG` 图标并选择打开，从而手动越过 macOS 内建的 Gatekeeper 限制（原文未逐字摘录背景图完整文字）。

#### 阶段 3：Finder 替身透明跳转 `.hidden` 隐藏目录脚本

* **行为序列与强迫交互**：
  1. 若在 Finder 中开启显示隐藏文件，可确认用户被诱导右键打开的 `Install PKG` 并非真实安装程序包，而是指向同卷宗下 `.hidden` 隐藏目录内轻度混淆 Shell 脚本的 Finder 替身（Alias）。
  2. 另一类同类变体（如伪装播放器 `Player_253.app`）则直接将混淆 Shell 脚本置为应用包的主可执行入口，待用户触发后自动衔接解密流程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：本地 AES 解密执行、环境探测与二阶段回连

* **行为序列与强迫交互**：
  1. 隐蔽脚本在 `/tmp` 下创建 12 位随机命名的临时目录，使用 AES-256-CBC 与 Base64 解密同目录内嵌的数据文件生成可执行载荷，剥离隔离属性并赋权运行后立即删除临时目录以清除落盘痕迹。
  2. 载荷随后查询系统与环境变量以判断是否运行在虚拟机环境中，并读取本地 `LSQuarantine` 下载隔离记录检索来源链接（如包含 `s3.amazonaws.com` 的记录），将收集信息回传至 C2 服务器以换取下一阶段载荷进行挂载与启动。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（报告原图）：SentinelOne 披露的 Bundlore 隐蔽 Shell 脚本采用 Base64 与 AES-256-CBC 解密执行内置载荷的静态视图](../../assets/report_screenshots/p1_perm/www-sentinelone-com-56efebba7d_89927987.png)

---

### 真实样本静态逆向与代码对抗特征

* **DMG 替身与动态解密对抗（`Bundlore.E`）**：利用 Finder 替身掩蔽点号隐藏目录（`.hidden`）中的引导脚本，在随机临时目录瞬时解密二进制载荷、清除隔离属性并自删，同时结合虚拟化环境检测与 `LSQuarantine` 来源核查实现定向二阶段投递。
* **报告延伸归类的 6 类 macOS 载荷混淆机制（架构概览）**：
  * **SHC 编译脚本（如 `XCSSET`）**：通过 Shell Script Compiler 将脚本转为混淆 C 源码并编译剥离符号，利用防调试与过期参数生成高频变化哈希，对抗静态分析，但保留特定编译器特征串。
  * **Python 多层编码与打包**：在 macOS 12.3 移除自带 Python 2.7 后，攻击者仍在开发环境借助多重 Base64 或 `.pyc` 封装 Meterpreter、Empyre 等框架载荷以规避静态检测。
  * **高混淆 Mach-O 与 Cobalt Strike（`OSX.Zuru` / `pymafka`）**：通过 UPX 加壳并在解包后的大型 C 语言 Mach-O 中填充逾 4 万个垃圾函数干扰逆向，可通过节熵值与 `__cstring` 节 MD5 静态识别。
  * **只读编译（run-only）AppleScript 嵌套**：利用四字节十六进制编码在只读编译脚本内再嵌入一层只读脚本以阻断 `osadecompile` 反编译，可借 `FADE DEAD` 块结束魔数辅助静态识别。
  * **Go 语言植入体（`Poseidon` 与 `Sliver`）**：静态打包 Go 运行时形成 10 MB 以上大体积二进制以试探沙箱体积上限，借协程并发或多协议 C2（DNS/HTTPS/mTLS/WireGuard）配合 LaunchAgents 持久化，但在解包后的字符串与 `__DATA` 节留有稳定签名特征。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [macOS Payloads: Hidden DMG .hidden Directory Script Aliases Behind Right-Click 'Install PKG' Gatekeeper Bypass Guides - SentinelOne](https://www.sentinelone.com/blog/macos-payloads-7-prevalent-and-emerging-obfuscation-techniques)
