# [APT] UNC4990利用U盘隐藏真目录并展示Windows驱动器图标LNK诱导双击加载EMPTYSPACE

* **攻击类型**：可移动介质（USB 闪存盘）视觉图标伪装快捷方式（LNK）诱导执行，结合合法第三方平台加密托管与模块化后门窃密
* **活跃时间与地区**：至少自 2020 年起持续活跃（2022 年 1 月观测到早期收款地址活动，2023 年 3 月切换至 Vimeo，2023 年 11 月 27 日切换至 Ars Technica，2024 年 1 月 30 日 Mandiant 披露） · 主要针对意大利（及位于欧洲、美国的医疗、交通、建筑与物流机构） · 定量指标：截至 2023 年 1 月 29 日关联加密货币钱包累计资产约 \$55,837.44（Bitcoin 约 \$50,042.15、Ethereum 约 \$5,571.20、Dogecoin 约 \$224.09）
* **涉事软件与样本**：
  * 伪装载体：U 盘根目录以“厂商/盘符 + 容量”命名的 `.lnk` 快捷方式（如 `KINGSTON (32GB).lnk`、`D (32GB).lnk`，使用 Windows 默认驱动器图标）；真实目录隐藏于韩文填充符（`U+3164` / UTF-8 `E3 85 A4`）命名的空白视觉文件夹中
  * 恶意组件与家族：`explorer.ps1`（PowerShell 引导脚本，记录 `%APPDATA%\from_machine_uuid.dat`）、`EMPTYSPACE`（又名 `VETTA Loader`、`BrokerLoader`，含 Node.js、.NET、Python 编译字节码 `bootstrap.pyc` 及 Go 变体，常伪装为 `%TEMP%\Runtime Broker.exe`、`C:\Windows\RuntimeBroker .exe`）、`QUIETBOARD`（`Program.pyz` 模块化 Python 后门）及门罗币等开源挖矿载荷
  * 滥用合法平台与 C2：GitHub（`hxxps://eldi8.github[.]io/src.txt`）、GitLab（`hxxps://evh001.gitlab[.]io/src.txt`）、Vimeo（`hxxps://vimeo[.]com/api/v2/video/804838895.json`）、Ars Technica（`hxxps://arstechnica[.]com/civis/members/frncbf22.1062014/about/`，用户 `frncbf2`），以及 `bobsmith.apiworld[.]cf/license.php`、`evinfeoptasw.dedyn[.]io/updater.php`、`wjecpujpanmwm[.]tk/updater.php`、`luke.compeyson.eu[.]org`、`eu1.microtunnel[.]it/c0s1ta/index.php` 等 C2 节点
  * 代表性 SHA-256 哈希：`explorer.ps1`（`72f1ba6309c98cd52ffc99dd15c45698dfca2d6ce1ef0bf262433b5dfff084be`、`6fb4945bb73ac3f447fb7af6bd2937395a067a6e0c0900886095436114a17443` 等）；`EMPTYSPACE` Node.js 变体（`a4f20b60a50345ddf3ac71b6e8c5ebcb9d069721b0b0edc822ed2e7569a0bb40`）、.NET 变体（`8a492973b12f84f49c52216d8c29755597f0b92a02311286b1f75ef5c265c30d`）、Python 变体 V1–V4（`060882f97ace7cb6238e714fd48b3448939699e9f085418af351c42b401a1227` 等）；`QUIETBOARD`（`15d977dae1726c2944b0b4965980a92d8e8616da20e4d47d74120073cbc701b3`、`26d93501cb9d85b34f2e14d7d2f3c94501f0aaa518fed97ce2e8d9347990decf`、`26e943db620c024b5e87462c147514c990f380a4861d3025cf8fc1d80a74059a`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：USB 移动介质物理摆渡与目录隐藏（接触与引流）

* **行为序列与强迫交互**：
  1. 已被感染的主机通过 QUIETBOARD 的 `coronausb` 模块监控新接入的可移动磁盘，在 U 盘根目录创建以不可见 Unicode 韩文填充符（`U+3164`）命名的隐藏目录，并将用户原有文件全部移入其中。
  2. 恶意程序在 U 盘根目录生成以品牌或盘符加存储容量命名的 `.lnk` 快捷方式（如 `KINGSTON (32GB).lnk`、`D (32GB).lnk`），并将其图标设为 Windows 默认驱动器图标，制造“打开整个 U 盘分区”的视觉假象。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段对话文案，主要依靠资源管理器中的伪装文件名 `KINGSTON (32GB).lnk`、`D (32GB).lnk` 及 Windows 默认磁盘图标实施视觉诱骗。

#### 阶段 2：误认驱动器分区双击触发与前台掩护（诱导交互）

* **行为序列与强迫交互**：
  1. 受害者插入 U 盘后在资源管理器中双击该“驱动器图标”快捷方式，系统随即打开隐藏目录中的真实文件以麻痹用户，同时在隐藏窗口下执行 U 盘内的 PowerShell 脚本 `explorer.ps1`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：借合法第三方平台隐写/加密配置拉取 EMPTYSPACE（多级加载）

* **行为序列与强迫交互**：
  1. `explorer.ps1` 校验隐藏目录存在后，根据版本差异从硬编码 URL、GitHub/GitLab 空白字符编码文本（`src.txt`），或后续升级的 Vimeo 视频描述 JSON 与 Ars Technica 论坛用户主页简介中提取中间配置，经 Base64 与 AES-256-CBC 解密还原最终载荷地址（部分新变体附加感染主机 UUID 以追踪传播来源）。
  2. 脚本下载伪装名为 `Runtime Broker.exe` 的 EMPTYSPACE 下载器（涵 Node.js、.NET、Python 字节码 `bootstrap.pyc` 等多语言版本），Node.js/.NET 变体检测权限状态与注册表自启动项，向 C2 发送主机指纹并轮询任务指令。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：部署 QUIETBOARD 后门、USB 蠕虫扩散与加密劫持（控制与收割）

* **行为序列与强迫交互**：
  1. EMPTYSPACE 下载并运行模块化 Python 后门 QUIETBOARD（`Program.pyz`），通过 `start` 编排器并行启动多个功能模块。
  2. `coronausb` 持续感染新插入的 U 盘并升级旧版 `explorer.ps1`；`cboard` 持续监控并篡改剪贴板中的 Monero、Ethereum、Dogecoin 与 Bitcoin 钱包地址；`info`、`runservice` 与 `connection` 采集硬件规格、Wi-Fi SSID/BSSID、地理位置及屏幕截图回传 C2 并动态执行下发的 Python 代码；部分长期潜伏节点后期还被投放开源加密货币挖矿程序。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **文件系统与进程视觉混淆**：利用韩文填充符（`U+3164`，UTF-8 `E3 85 A4`）绕过 Windows 空白目录名限制以隐藏真实内容，并结合默认磁盘图标 `.lnk` 诱导双击；落盘可执行文件则通过插入内部空格或尾部空格（`Runtime Broker.exe` 与 `C:\Windows\RuntimeBroker .exe`）模仿系统进程 `RuntimeBroker.exe`。
* **多阶段配置托管与隐写演进**：早期使用 Tab（`0x09`）、Space（`0x20`）与换行符（`0x0A`）在 `src.txt` 中编码二进制比特串；后期将经 Base64 与 AES-256-CBC 加密的中间地址嵌入 Vimeo 或 Ars Technica 合法网页文本的 `::??` 与 `?:?:` 定界符内，规避直接域名封锁。
* **检测与防御高层次要点**：围绕初始执行（资源管理器进程拉起隐藏窗口 PowerShell 脚本）、可疑外联（脚本进程访问视频/论坛接口及动态域名）与异常文件落盘（含额外空格的 `RuntimeBroker` 变体及自启动注册表项）建立行为关联检测。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Google Cloud Mandiant: Evolution of UNC4990 USB Malware EMPTYSPACE](https://cloud.google.com/blog/topics/threat-intelligence/unc4990-evolution-usb-malware)
