# [APT] TriangleDB（Operation Triangulation）iMessage零点击内存级iOS间谍框架

* **攻击类型**：高级移动终端零点击（Zero-Click）APT 间谍软件攻击（iMessage 恶意附件零点击漏洞触发 + 多阶段提权至 `root` + 纯内存 Objective-C 间谍植入物 `TriangleDB` + 持久化阻断系统更新与自动清痕）
* **活跃时间与地区**：至少自 2019 年起持续至 2023 年 6 月披露时仍在活跃（卡巴斯基在企业移动设备专用 Wi-Fi 网络监控平台 KUMA 中发现多部 iOS 设备异常外连；截至 2023 年 6 月受影响最高系统版本达 iOS 15.7；MITRE ATT&CK 于 2025 年 4 月 23 日正式收录 `Operation Triangulation` 词条） · 全球定向企业与安全研究机构工作人员持有的 Apple iOS 设备（且植入物代码 `CRConfig` 中留有 `populateWithFieldsMacOSOnly` 方法，表明 macOS 亦在潜在打击覆盖范围之内）
* **涉事软件与样本**：
  * **攻击行动与间谍植入物**：`Operation Triangulation` / `TriangleDB`（基于 Objective-C 编写的内存级 iOS 间谍框架，代码中普遍使用数据库隐喻命名，如将目录称为 `Table`、文件称为 `Record`、C2 服务器称为 `DB Server`、钥匙串条目称为 `Index`/`row`）
  * **关联漏洞与利用载体**：iMessage 服务及加密附件（约 242 KB，经 `*.ess.apple.com` 与 `.icloud-content.com` / `content.icloud.com` 下载）；已披露关联漏洞包含 `CVE-2022-46690`（已在 iOS 16.2 修复）
  * **已披露 C2 域名（15 个）**：`addatamarket[.]net`、`backuprabbit[.]com`、`businessvideonews[.]com`、`cloudsponcer[.]com`、`datamarketplace[.]net`、`mobilegamerstats[.]com`、`snoweeanalytics[.]com`、`tagclick-cdn[.]com`、`topographyupdates[.]com`、`unlimitedteacup[.]com`、`virtuallaughing[.]com`、`web-trackers[.]com`、`growthtransport[.]com`、`anstv[.]net`、`ans7tv[.]net`
  * **通信协议与加密**：HTTPS POST 请求（携带含数字串 `pubKI` 的 Cookie `g`）+ Protobuf 序列化 + 3DES 对称加密与 RSA 非对称加密；支持主备 C2 服务器切换（`lS` / `lSf`）
  * **样本哈希（`TriangleDB` 植入物，v1.7.0.5 等版本）**：
    * MD5：`063db86f015fe99fdd821b251f14446d`
    * SHA-1：`1a321b77be6a523ddde4661a5725043aba0f037f`
    * SHA-256：`fd9e97cfb55f9cfb5d3e1388f712edd952d902f23a583826ebe55e9e322f730f`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：通过 iMessage 服务零点击静默投递恶意附件

* **行为序列与强迫交互**：
  1. 攻击者向目标 Apple iOS 设备的 iMessage 账号发送一条包含特制恶意附件的加密消息。
  2. 目标设备后台服务 `IMTransferAgent`（`com.apple.datausage.messages` / `com.apple.MobileSMS`）与 Apple 服务域名 `*.ess.apple.com` 及 `.icloud-content.com` / `content.icloud.com` 通信，自动拉取大小约为 `242 KB` 的加密恶意附件并触发 `Library/SMS/Attachments/` 子目录时间戳变更。
  3. 整个过程完全在后台自动完成，**不需要受害者点击消息、打开附件或执行任何端侧交互**（Zero-Click）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（此阶段为零点击 iMessage 漏洞投递，无需任何诱骗文案或用户界面交互）。

#### 阶段 2：无交互触发漏洞链逃逸沙箱并提权至内核 `root`

* **行为序列与强迫交互**：
  1. iOS 系统在后台解析该恶意 iMessage 附件时，在无用户交互的情况下触发漏洞（其中已确认的组件漏洞之一为 `CVE-2022-46690`），率先逃逸 iMessage 沙箱并获得代码执行能力（取证时间线 `timeline.csv` 中在 1–3 分钟窗口内可见 `com.apple.WebKit.WebContent` 流量及 `com.apple.ImageIO.plist`、`com.apple.locationd.StatusBarIconManager.plist` 修改记录）。
  2. 初始漏洞载荷随后向攻击者 C2 域名发起多次 HTTPS 连接，下载多个后续漏洞利用阶段，进一步利用内核漏洞将执行权限提升至 `root`。
  3. 随后恶意代码修改系统更新配置文件 `com.apple.softwareupdateservicesd.plist`，阻断受害设备正常下载安装 iOS 系统更新，使用户在尝试升级系统时持续失败，从而保证后续即使设备重启仍可被再次利用同一漏洞链重复感染。
* **真实诱骗原话 / 界面文案**：

> **【受感染设备升级受阻后的系统报错界面文案（非诱骗话术，系恶意篡改配置引发的阻断提示）】**
> * 原文未披露攻击者主动展示的诱骗界面；被篡改 `com.apple.softwareupdateservicesd.plist` 后，受害者在尝试更新 iOS 时会遇到系统报错：`"Software Update Failed. An error ocurred downloading iOS"`（“软件更新失败。下载 iOS 时发生错误”）。

#### 阶段 3：纯内存部署 `TriangleDB` 并删除原始投递消息与附件清痕

* **行为序列与强迫交互**：
  1. 获取 `root` 权限后，漏洞链从 C2 服务器下载最终全功能 APT 间谍平台 `TriangleDB` 并**仅在设备内存中部署运行**，不向闪存持久化落盘二进制主体（设备一旦重启，内存中的 `TriangleDB` 痕迹即全部消失；若未重启，默认在运行 30 天后自动终止卸载，除非操作者通过 `CRXExtendTimeout` 指令延长生命周期）。
  2. 为掩盖攻击入口，攻击者脚本在部署完成后立即删除最初收到的 iMessage 消息及 `Library/SMS/Attachments/` 下的实体附件文件，仅遗留被修改过时间戳的空附件目录以及已弃用系统进程 `BackupAgent` 的异常网络流量记录。
  3. `TriangleDB` 启动后通过 `CRConfig` 加载加密配置，利用 Protobuf 经 HTTPS POST 定期向主 C2 服务器发送心跳信标（`Diagnostic data`），包含植入物版本号（如 `v1.7.0.5`）、设备唯一标识（`IMEI`、`MEID`、序列号、`iOS` 版本 `osV`）及系统更新守护进程状态。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（此阶段为内存驻留与取证清痕阶段）。

#### 阶段 4：窃取钥匙串、地理位置与特定文件并反射加载内存插件

* **行为序列与强迫交互**：
  1. C2 服务器在心跳响应中下发以 `CRX` 命名的 24 条指令（采用 3DES + RSA 加密及 Protobuf 封装），实现对受害设备的全维度间谍控制：
     - **钥匙串凭据窃取（`CRXGetIndexesV2` / `0xFB03`）**：持续监控设备锁屏状态，一旦用户解锁屏幕，即从 `/private/var/Keychains/keychain-2.db` 数据库的 `genp`（通用密码）、`inet`（网络密码）、`keys` 与 `cert` 表中完整提取口令、密钥与数字身份证书（兼容自 iOS 4 起的各版本钥匙串结构）。
     - **目录实时监控与正则外传（`CRXPollRecords` / `0xFC10`）**：获取目标目录 Unix 文件描述符并绑定 `vnode` 事件处理器，按攻击者下发的路径 `p` 与文件名正则 `m` 实时捕获变更文件，结合 `sDC`（是否追溯历史修改）与 `eWo`（是否仅在 Wi-Fi 下回传）参数调度上传。
     - **地理位置追踪（`0xF401`）**：采集经纬度坐标、海拔、航向与移动速度，默认仅在设备息屏时采集以避免引起耗电或状态栏异常感知，亦可通过配置标志强制覆盖该限制。
     - **进程、应用与文件系统操控**：通过 `CRXQueryShowTables`（`fts` API 列目录）、`CRXFetchRecord`（读文件）、`CRXGetSchemas`（枚举进程）、`CRXPurgeRecord`（发送 `SIGKILL`/`SIGSTOP` 强杀进程）及 `0xFD01`（枚举已安装 iOS 应用）实施全面侦察。
     - **内存反射加载外部模块（`CRXUpdateRecord` / `CRXRunRecord` / `CRXUpdateRunRecord`）**：支持动态下发额外 `Mach-O` 可执行模块并直接反射加载至内存执行；尽管植入物申请了摄像头、麦克风、通讯录及蓝牙等高危系统权限（entitlements）但未在主体中直接调用，推测相关音视频窃听功能由后续内存模块动态承载。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（此阶段为静默后台窃密与内存模块加载）。

---

### 真实样本静态逆向与代码对抗特征

* **Objective-C 符号保留与数据库黑话混淆**：`TriangleDB` 主体以 Objective-C 编译，保留了开发阶段的方法名（如 `-[CRConfig populateWithSysInfo]`、`-[CRConfig populateWithFieldsMacOSOnly]`、`-[CRConfig swapLpServerType:]`），但将类成员变量压缩为无明确语义的缩写（`pubKI`、`iDa`、`uD`、`deN`、`prT`、`seN`、`uDI`、`iME`、`meI`、`osV`、`pwI`），并在全工程中使用数据库术语掩盖间谍意图（如将 C2 称为 `DB Server`、文件称为 `Record`、目录称为 `Table`、地理定位称为 `DB Status`、模块称为 `Schema`）。
* **滚动异或字符串解密（`+[CRConfig unmungeHexString:]`）**：样本内置字符串先经十六进制编码并采用链式滚动 XOR 加密；运行时由 `+[CRConfig unmungeHexString:]` 逐对解析双字符十六进制字节并依次与前一加密字节异或还原明文，避免静态字符串扫描直接命中敏感路径或指令。
* **双层非对称/对称混合加密通信与休眠抖动**：所有 C2 报文经 Protobuf 序列化后套用 3DES 与 RSA 双重加密，通过 HTTPS POST 传输并利用 Cookie 字段 `g` 携带数字串 `pubKI` 作为会话标识；植入物支持通过 `CRXForward`（`0xFB01`）与 `CRXFastForward`（`0xFB02`）动态调整 `caP ± caS` 伪随机休眠区间，且支持主备 C2 服务器动态切换（`CRXConfigureDBServer` / `0xF201`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Dissecting TriangleDB, a Triangulation spyware implant - Securelist](https://securelist.com/triangledb-triangulation-implant/110050)
  * [Operation Triangulation: iOS devices targeted with previously unknown malware - Securelist](https://securelist.com/operation-triangulation/109842)
