# [事件] HZ RAT伪装OpenVPN安装包针对macOS钉钉与微信明文数据后门

* **攻击类型**：伪装正规办公软件捆绑投递与后门窃密（涉及 Initial Access、Execution 与 Collection 战术阶段）
* **活跃时间与地区**：Windows 变种最早于 2022 年 11 月被 DCSO 发现；macOS 安装包样本最早于 2023 年 7 月 26 日上传至 VirusTotal；2024 年 6 月由卡巴斯基（Sergey Puzan）发现 macOS 变种并于 2024 年 8–9 月公开披露 · 主要针对中国企业办公及社交软件用户，4 个活跃 C2 中多数位于中国（另有 2 个位于美国与荷兰），部分样本内置内网私有 IP 指向定向内网渗透 · VirusTotal 初始上传时 `0/58` 检出（原文未披露具体受害者人数或经济损失规模）
* **涉事软件与样本**：
  * **伪装载体**：被木马化的 `OpenVPNConnect.pkg` 安装包（封装正版 `OpenVPN Connect` 客户端；大小 `77.28 MB`；MD5：`8d33f667ca135a88f5bf77a0fab209d4`；SHA-1：`40a2ef0be85d4fbaf529aa6cf81a22a50b2a4`；SHA-256：`87393d937407a6fe9e69dad3836e83866107809980e20a40ae010d7d72f90854`；VirusTotal 记录其历史下载源为 `hxxp://vpn.mihoyo[.]com/uploads/OpenVPNConnect.zip`，是否系合法域名遭入侵尚不明确）
  * **包内核心恶意组件**：`Contents/Info.plist` 启动入口指向 `Contents/MacOS/exe`（171 字节 Shell 脚本）与 `Contents/MacOS/init`（58 KB Mach-O 64-bit x86_64 C++ 后门）
  * **后门样本家族与哈希**：`HZ Rat` macOS 后门（报告共披露 12 个 Mach-O 64-bit x86_64 后门 MD5，代表值包括 `0c3201d0743c63075b18023bb8071e73`、`6cc838049ece4fcb36386b7a3032171f`、`6d478c7f94d95981eb4b6508844050a6`、`9cdb61a758afd9a893add4cef5608914`、`dd71b279a0bf618bbe9bb5d934ce9caa` 等）
  * **控制端（C2）基础设施**：硬编码公网及私有 IP 列表（常用 `8081` 端口，代表公网 C2 包括 `111.21.246[.]147`、`123.232.31[.]206`、`47.100.65[.]182`、`20.60.250[.]230` 等共 10 个）
  * **目标应用与明文数据文件**：微信（`userinfo.data`）、钉钉（`orgEmployeeModel`、`sAlimailLoginEmail`、`<date>.holmes.mapping`）以及 Google 密码管理器本地记录

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借助企业 VPN 工具名义与合法域名来源降低戒备

* **行为序列与强迫交互**：
  1. 攻击者将恶意载荷封装进企业员工日常高频使用的 `OpenVPN Connect` 安装包（`OpenVPNConnect.pkg`）中，利用远程接入软件的强刚需身份降低目标警惕。
  2. 根据 VirusTotal 历史源信息，该压缩包曾从知名游戏公司关联域名 `hxxp://vpn.mihoyo[.]com/uploads/OpenVPNConnect.zip` 下载（站点本身是否被渗透尚不明确），且在上传分析时 58 款安全引擎全部未检出异常。
* **真实诱骗原话 / 界面文案**：原文未披露分发页面的具体诱骗话术（伪装依赖合法企业软件包装与免杀特性）。

![阶段 1 实景（报告原图）：OpenVPNConnect.pkg 在 VirusTotal 上传记录与 0/58 零检出状态](../../assets/report_screenshots/p1_perm/securelist-com-7e8ac50b7d_6b0068ae.png)

#### 阶段 2：正版客户端掩护运行与后台隐蔽拉起后门

* **行为序列与强迫交互**：
  1. 受害者安装并打开伪装后的应用包，系统依据 `Contents/Info.plist` 配置优先启动 `Contents/MacOS/exe` 包装脚本。
  2. `exe` 脚本在后台静默拉起 `Contents/MacOS/init` 后门进程的同时，随即正常打开内嵌的正版 `OpenVPN Connect`（199.6 MB）程序作为前台视觉掩护，使员工毫无察觉。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（由真实 VPN 图形界面承担掩护作用）。

![阶段 2 实景（报告原图）：伪装 OpenVPN Connect 应用包目录结构（含 exe、init 及正版客户端）](../../assets/report_screenshots/p1_perm/securelist-com-7e8ac50b7d_dcca1eb2.png)

#### 阶段 3：异或加密回连 C2 与局域网代理横向拓扑

* **行为序列与强迫交互**：
  1. `init` 后门启动后读取硬编码 IP 列表（多经由 `8081` 端口），发送 4 字节随机 `cookie` 初始化加密会话并发起回连。
  2. 部分样本直接指向局域网私有 IP 地址作为 C2，表明攻击者可能利用目标内网中先期失陷的主机充当代理中继向外部转发流量，借此隐藏本机异常外联并伺机横向移动。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：远程执行侦察脚本收割钉钉、微信明文敏感档案

* **行为序列与强迫交互**：
  1. 4 个活跃 C2 服务器向受控 macOS 终端下发远端 Shell 采集脚本，盘点系统完整性保护（SIP）状态、本地 IP、蓝牙设备、Wi-Fi 列表、硬件与存储配置、已装应用清单及 Google 密码管理器站点/用户名数据。
  2. 恶意脚本重点读取微信与钉钉未加密的本地存储文件，窃取受害者微信 ID、个人/工作邮箱、手机号及所属企业与部门组织架构信息，为后续定向情报刺探或钓鱼升级提供精准画像。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **跨平台同源封装与 C++ 符号特征**：macOS 版 `init` 后门使用 C++ 编写（64 位 x86_64 Mach-O），在结构上高度复刻了 2022 年 Windows 版功能，仅将下发载荷从 PowerShell 替换为 macOS Shell 脚本，且保留了调试符号信息（可直观识别 `Trojan` 载荷类）；其支持 4 项基础控制命令（`execute_cmdline`、`write_file`、`download_file`、`ping`），虽调查阶段尚未观测到文件读写指令的启用，但具备完整的双向远控基础。
* **轻量协议帧与明文办公数据盲区**：C2 通信全量采用固定单字节密钥 `0x42` 进行异或加密，每条消息采用“1 字节消息码 + 4 字节长度 + 载荷数据”的紧凑帧结构；窃密侧直接利用微信（`userinfo.data`）与钉钉（优先查询 `orgEmployeeModel`，缺失时回退检索 `sAlimailLoginEmail` 及 `<date>.holmes.mapping` 缓存文件）本地明文落盘的脆弱性完成免弹窗跨应用收割。
* **防御对抗要点**：企业侧应强制通过官方可信渠道或 MDM 统一分发带完整公证签名的 VPN 客户端，并对非聊天应用进程跨目录读取微信/钉钉本地数据文件的行为实施严格进程访问审计。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Kaspersky Securelist: HZ RAT Backdoor for macOS Attacks DingTalk & WeChat](https://securelist.com/hz-rat-attacks-wechat-and-dingtalk/113513)
  * [Kaspersky Press Release: HZ RAT macOS Backdoor](https://me-en.kaspersky.com/about/press-releases/kaspersky-uncovers-a-backdoor-targeting-macos-users-of-wechat-and-dingtalk)
