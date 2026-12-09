# [sample] APT_CDDS_LibpcapA11ySurveillance_623f99cb（OSX.CDDS 定向 macOS 监控植入体与持久化组件分析）

* **攻击类型**：APT 定向间谍监控 · 无签名 macOS C++ 植入体、LaunchAgent 防撤权持久化与系统服务伪装
* **活跃时间与地区**：收录于 Objective-See 恶意样本归档（归档套件包含 `UserAgent_v2019`、`UserAgent_v2021`、`installer_v2021` 等 2019–2021 年代演进版本）；主要针对 macOS 高敏终端目标（公开分析指向外交与社会活动人士定向监控场景，原文未披露具体发案数、感染量或涉案金额）。
* **涉事软件与样本**：
  * **恶意家族与平台**：`OSX.CDDS` / macOS（`x86_64` Mach-O，未签名、无苹果开发者证书与 Entitlements）。
  * **归档内核心与配套组件**（`CDDS.zip`，共 9 项，归档体积 4,675,001 字节，密码 `infect3d`）：
    * 核心客户端载荷 `CDDS/client`：2,816,772 字节 `x86_64` Mach-O（magic `cffaedfe`，909 个符号），SHA-256 `623f99cbe20af8b79cbfea7f485d47d3462d927153d24cac4745d7043c15619a`。
    * 配套组件：`CDDS/kAgent`（67,376 字节 Mach-O，SHA-256 前缀 `570cd76b…bdbe6`）、`CDDS/UserAgent_v2019`（2,348,012 字节）、`CDDS/UserAgent_v2021`（2,068,908 字节）、`CDDS/installer_v2021`（2,575,107 字节）、`CDDS/at`（15,292 字节）、`CDDS/arch`（24,228 字节）、`CDDS/install_flash_player_osx.dmg`（1,194,193 字节仿冒 Flash 安装镜像）、`CDDS/readme.txt`。
  * **伪装服务与持久化路径**：`/Library/LaunchAgents/com.UserAgent.va.plist`（服务标识 `com.UserAgent.va`）。
  * **外联探测与协议标识**：公网 IP 探测接口 `http://cgi1[.]apnic[.]net/cgi-bin/my-ip[.]php`；自定义二进制状态协议 `CDDSClientStatus`、`CDDSClearDataRequest`。
  * **高危权限与能力**：`_system` 命令执行、`launchctl unload -w` / `launchctl load -w` 持久化状态覆盖；据 Objective-See 公开分析，完整 CDDS 监控框架还涉及辅助功能（Accessibility）、屏幕截图与击键采集及 `libpcap` 网络抓包能力。
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/OSX.CDDS_623f99cbe20a_CDDS.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/OSX.CDDS_623f99cbe20af8b7.bin`（归档包标注 SHA-256 `537d77fcb6364f8f156f6febc07acb3a5540faf0279a3422e80178caf0e97085`）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：定向投递与伪装安装诱饵落地

* **行为序列与强迫交互**：
  1. 攻击者面向特定目标终端投递 CDDS 监控套件，套件归档内除核心植入体 `client` 外，还包含多代 `UserAgent_v2019` / `UserAgent_v2021`、`installer_v2021`、`kAgent` 及仿冒 Flash 更新镜像 `install_flash_player_osx.dmg` 等配套组件。
  2. 核心载荷 `CDDS/client` 为 2.8 MB 未签名 `x86_64` Mach-O 单文件植入体，不包含苹果官方开发者签名与公证信息。
* **真实诱骗原话 / 界面文案**：原文及 `CDDS/client` 静态明文未披露本阶段面向用户的对话或网页诱导文案（归档内附带 `install_flash_player_osx.dmg` 作为常见插件更新诱饵形态）。

#### 阶段 2：系统服务标识伪装与 LaunchAgent 防撤权持久化

* **行为序列与强迫交互**：
  1. 植入体将持久化配置文件命名为 `/Library/LaunchAgents/com.UserAgent.va.plist`，以 `com.UserAgent.va` 冒充常规系统用户代理服务，降低人工排查与运维人员警觉。
  2. 通过组合调用 `launchctl unload -w` 与 `launchctl load -w` 命令强制覆盖持久化服务的 `disabled` 状态标记，确保即便服务曾被禁用也能恢复常驻自启，实现防撤权式持久化重载。
* **真实诱骗原话 / 界面文案**：原文及静态字节未披露独立自绘窗口或用户交互文案（`client` 二进制的 909 个符号中未出现 `NSAlert`、`osascript` 或密码输入框相关明文字符串）。

#### 阶段 3：系统原生授权交互与高敏监控权限获取

* **行为序列与强迫交互**：
  1. 据 Objective-See 公开分析记载，CDDS 监控框架依赖 macOS 原生辅助功能（Accessibility）授权机制及「系统设置」跳转流程，借系统自身弹出的权限请求窗口获取屏幕录制与键盘输入监听能力。
  2. 需说明的是，本地解包后的 `CDDS/client` 静态明文字符串中未直接包含 `NSAlert`、`osascript` 提示语或 TCC 权限诱导原文，该环节交互行为来自同家族公开分析。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体逐字诱导话术（静态字节中无自绘弹窗原文）。

#### 阶段 4：公网 IP 侦察、多线程监控与状态协议回传

* **行为序列与强迫交互**：
  1. 植入体调用 `_system` 执行 `curl -o %s http://cgi1[.]apnic[.]net/cgi-bin/my-ip[.]php`，主动探测并记录受害主机的出口公网 IP 地址。
  2. 利用 `_pthread_mutexattr_init` 与 `_pthread_mutexattr_settype` 等线程同步原语协调后台多线程任务，并借助自定义二进制状态协议 `CDDSClientStatus` 与 `CDDSClearDataRequest` 与控制端交互状态及清理数据请求；据公开分析，完整框架同时协同网络抓包与屏幕/击键采集模块对高敏终端实施长期监控。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面文案。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 基本特征与无签名状态**：
  * `CDDS/client` 实测为 `x86_64` 架构 Mach-O 可执行文件（magic `cffaedfe`），大小 `2,816,772` 字节，包含 `909` 个符号；代码签名链为空（未签名、无苹果开发者证书及 Entitlements）。
* **持久化与防撤权命令字符串锚点**：
  * 持久化路径与标识：`/Library/LaunchAgents/com.UserAgent.va.plist`、`com.UserAgent.va`
  * 状态强制重载命令：`launchctl unload -w`、`launchctl load -w`
* **外联侦察、状态协议与关键导入符号**：
  * 公网 IP 探测命令：`curl -o %s hxxp://cgi1[.]apnic[.]net/cgi-bin/my-ip[.]php`
  * 自定义协议标识：`CDDSClientStatus`、`CDDSClearDataRequest`
  * 导入符号：`_system`、`_pthread_mutexattr_init`、`_pthread_mutexattr_settype`
* **配套多组件归档清单**：
  * 同包除 `client` 外还包含 `UserAgent_v2019`、`UserAgent_v2021`、`installer_v2021`、`kAgent`（67,376 字节 Mach-O）、`at`、`arch` 及 `install_flash_player_osx.dmg`，体现跨年度多组件协同演进形态。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Objective-See Blog: CDDS Analysis（样本归档 `readme.txt` 内附分析链接）](https://objective-see.com/blog/blog_0x69.html)
  * 关联事件档案：`wiki/[APT攻击] APT Campaigns/[APT] APT28 OSX.Komplex与定向监控CDDS及CallMe针对macOS外交与社会活动人士的间谍行动.md`
* **真实下载样本**：
  * `OSX.CDDS` `CDDS/client`（来源池：`ObjectiveSee_Archive`）
    * 完整 SHA-256：`623f99cbe20af8b79cbfea7f485d47d3462d927153d24cac4745d7043c15619a`（归档包标注 SHA-256：`537d77fcb6364f8f156f6febc07acb3a5540faf0279a3422e80178caf0e97085`）
    * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/OSX.CDDS_623f99cbe20a_CDDS.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/OSX.CDDS_623f99cbe20af8b7.bin`
    * 本地解包实体路径：`诱骗类调研wiki/corpus/samples/unpacked/623f99cbe20af8b7/inner_extracted/623f99cb_client`
