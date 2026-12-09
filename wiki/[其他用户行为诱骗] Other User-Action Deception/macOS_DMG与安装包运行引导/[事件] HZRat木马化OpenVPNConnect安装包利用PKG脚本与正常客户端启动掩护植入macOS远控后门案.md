# [事件] HZRat木马化OpenVPNConnect安装包利用PKG脚本与正常客户端启动掩护植入macOS远控后门案

* **攻击类型**：macOS 远控木马（RAT / 后门）· 伪装企业合法软件安装包（`OpenVPNConnect.pkg`）捆绑隐藏可执行文件 + 正常客户端启动掩护激活后台远控
* **活跃时间与地区**：2024 年 8 月–9 月披露（PCrisk 于 `2024-09-05` 发布威胁分析） · 主要针对 macOS 端钉钉（DingTalk）与微信（WeChat）用户（同时存在 Windows 变体） · 样本在 VirusTotal 检出率为 `24/67`（Mach-O 64 位样本大小 `56.48 KB`）
* **涉事软件与样本**：
  * **恶意家族与检出名称**：`HZ RAT` / `OSX/HZRat`（ESET-NOD32：`OSX/HZRat.A`；Kaspersky：`HEUR:Backdoor.OSX.HZRat.gen`；Avast：`MacOS:Agent-ANR [Trj]`；Fortinet：`OSX/HZRat.A!tr`；Combo Cleaner：`Gen:Variant.Trojan.MAC.HZRat.1`）
  * **伪装载体与安装包**：仿冒 `OpenVPN Connect` 安装包（`OpenVPNConnect.pkg`）
  * **C2 通信机制**：木马内置硬编码 IP 地址列表作为命令与控制（C2）服务端
  * **样本 SHA-256 哈希**（报告 VirusTotal 实景截图披露）：`f39aafb9489b9b60b34e3d4e78cd9720446b6247531b81cbd4877804b065a25f`（64 位 Mach-O 可执行文件）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借误导性弹窗与仿冒安装包分发载荷

* **行为序列与强迫交互**：
  1. 攻击者通过误导性弹窗广告、软件捆绑（bundling）、破解工具、恶意邮件或仿冒安装包等渠道分发伪装成合法软件的安装包（如 `OpenVPNConnect.pkg`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体社工诱导话术，仅载明安装包以合法应用名义伪装（如 `OpenVPNConnect.pkg`）。

#### 阶段 2：诱导安装看似正常的 OpenVPN Connect 客户端

* **行为序列与强迫交互**：
  1. 受害者运行 `OpenVPNConnect.pkg` 安装包时，其外在表现与合法 `OpenVPN Connect` 客户端一致，降低受害者戒备心理并完成应用部署。
  2. 安装包在 `/Applications/OpenVPN Connect/Contents/MacOS/` 目录中除放置主程序与图标外，还额外捆绑写入了隐藏恶意可执行组件（`exe` 与 `init`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面文案。

![阶段 2 实景（报告原图）：仿冒 OpenVPN Connect 应用包 Contents/MacOS 目录内捆绑额外可执行文件 exe 与 init](../../assets/report_screenshots/p1_perm/www-pcrisk-es-196ee6dcaf_c6f6cc78.png)

#### 阶段 3：启动正常应用触发捆绑后门激活

* **行为序列与强迫交互**：
  1. 受害者首次启动 `OpenVPN Connect` 时，系统同步执行安装包内附带的隐藏组件，在无明显异常提示下静默激活 `HZ RAT` 后门并连接内置硬编码 C2 IP。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体弹窗或提示文案。

#### 阶段 4：隐私数据收集与远程指令控制

* **行为序列与强迫交互**：
  1. `HZ RAT` 采集主机 IP（含内网私有 IP）、硬件规格、已安装应用列表及 Google Password Manager 数据。
  2. 重点提取微信账号信息（微信号、邮箱、手机号）与钉钉组织架构及个人数据（公司名、部门、用户名、企业邮箱、手机号）。
  3. 依据 C2 下发的四类核心远控指令（执行 Shell 命令、写入磁盘文件、外传文件至远端、检测受害机在线状态）实施监控，并具备投递勒索软件或挖矿程序等二阶段载荷的能力。
* **真实诱骗原话 / 界面文案**：本阶段在后台静默运行，无前端诱导文案。

---

### 真实样本静态逆向与代码对抗特征

* **打包结构特征**：伪装应用目录 `OpenVPN Connect.app/Contents/MacOS/` 中并存正常程序 `OpenVPN Connect` 与附加二进制 `exe`、`init`（修改时间均集中于 `2023-07-04 05:13–05:14`），利用合法应用外壳掩盖后门组件。
* **载荷形式与通信机制**：VirusTotal 样本实景（见下图）确认其核心载荷为 `56.48 KB` 的 64 位 Mach-O 文件（SHA-256：`f39aafb9489b9b60b34e3d4e78cd9720446b6247531b81cbd4877804b065a25f`），内置静态 C2 IP 列表并支持精简的四指令远程控制协议。

![样本检测实景（报告原图）：VirusTotal 对 HZRat 64 位 Mach-O 样本的静态识别与多引擎检出详情](../../assets/report_screenshots/p1_perm/www-pcrisk-es-196ee6dcaf_832067cc.png)

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [OSX/HZRat Distributed via Deceptive OpenVPNConnect.pkg macOS Installers - PCrisk Threat Analysis](https://www.pcrisk.es/guias-de-desinfeccion/12975-hz-rat-mac)
