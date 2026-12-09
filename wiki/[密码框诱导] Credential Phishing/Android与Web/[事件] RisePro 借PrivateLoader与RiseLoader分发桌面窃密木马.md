# [事件] RisePro 借PrivateLoader与RiseLoader分发桌面窃密木马

* **攻击类型**：付费安装（PPI）加载器与信息窃密生态 · 自定义二进制协议多阶段投递（窃密木马、挖矿程序与代理木马）
* **活跃时间与地区**：2023 年 – 2024 年 6 月（RisePro 原作者在 Telegram 宣布停止开发）→ 2024 年 10 月起（关联新型加载器 RiseLoader 现身并持续活跃） · 面向全球 Windows 个人与企业终端；广泛针对全球主流加密货币交易所站点（200 余个平台域名）、10 款桌面加密货币钱包软件及 12 款钱包浏览器扩展
* **涉事软件与样本**：关联家族为 **RisePro**、**PrivateLoader** 与 **RiseLoader**（Zscaler ThreatLabz 评估三者背后极可能为同一威胁团伙）；RiseLoader 后续投递的第二阶段载荷涵盖 **Vidar**、**Lumma Stealer**、**StealC**、**XMRig** 与 **Socks5Systemz**；RiseLoader 样本多采用 VMProtect 加壳，代表性 SHA-256 包括 `e4cbf31ac0aacb712219b080af8ccbc11899cc1e7a695077b61df5317ffc3a1d`、`3834d3be235ebc488832a35dbd98d301c33281f9062a2cb16a681b77b3480044`、`5731851703e6ca1dd31c4ba3455a4e961621aab904d53ff5d747f811d3dee1b0`；投递出的窃密木马代表性 SHA-256 包括 StealC（`c0cdd15f9913c6e88d7e124cbcba7ea981f12a856f473d0e96a94d8835d9ecf3`）、Lumma Stealer（`86c4e141ec49a5bb2646d39efec6207f01f9f9cfdff552715fcef860ec7d0b2d`）与 Vidar（`54bc5a6ed4cca0770ced899f55b18a9e4d7ba7c6b0136f3291c43a5112ef0800`）；RiseLoader C2 服务器位于 `41.216.183[.]36:3306`、`185.209.21[.]88:3306`、`147.45.44[.]166:3306`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：初始投递与 PPI 生态衔接

* **行为序列与强迫交互**：
  1. 原生 RisePro 窃密木马于 2024 年 6 月由卖家在 Telegram 公开宣布停更后，关联团伙于 2024 年 10 月起转向推广专注第二阶段载荷分发的专用加载器 **RiseLoader**。
  2. RiseLoader 沿袭了 PrivateLoader 等按安装付费（PPI）生态的投递目标与下游载荷分发模式，作为前置桥梁接入目标 Windows 终端并启动多阶段加载。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：端侧互斥检测、反分析标识与环境探测

* **行为序列与强迫交互**：
  1. 样本运行后首先创建由固定前缀、`campaign_id` 与后缀拼接而成的互斥体（如 `winrar8PROMEMEKGAmaV3_2_8`），若检测到实例已存在则直接退出。
  2. 读取特定注册表感染标记判断终端是否曾被感染，随后从硬编码列表中随机选择 C2 节点建立 TCP 连接（最多重试 10 次）并接收会话密钥。
  3. 建连成功后，样本立即扫描本地文件系统，探测受害主机上的加密货币钱包客户端（如 Electrum、Exodus、MetaMask、Monero 等）、相关浏览器扩展 ID 以及目标交易所访问痕迹，并连同系统版本信息一并上报。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：二阶段窃密木马动态拉取与执行

* **行为序列与强迫交互**：
  1. C2 服务器根据上报的环境与加密货币资产画像，下发包含多组任务数组的载荷指令（含目标 URL、落地文件名、执行参数与延迟设置）。
  2. RiseLoader 在用户临时目录下创建随机名称文件夹，通过 `libcurl` 下载第二阶段恶意程序（涵盖 Vidar、Lumma Stealer、StealC 等桌面窃密木马，以及 XMRig 挖矿与 Socks5Systemz 代理组件）。
  3. 依据载荷类型分别启动执行（可执行文件直接拉起新进程，DLL 则通过 `rundll32` 加载），并按需写入感染标记注册表键值及请求追踪用 1×1 像素图片链接。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：下游凭据收割与链路退场

* **行为序列与强迫交互**：
  1. 所有下发载荷启动完毕后，RiseLoader 本身即结束进程且默认不驻留持久化，将终端凭据与加密资产收割交由下游窃密木马（Vidar、Lumma、StealC 等）完成。
  2. 下游窃密木马继续搜刮浏览器保存的登录凭据、Cookie、银行卡信息及加密钱包密钥并回传，最终流入暗网凭据交易渠道变现。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **协议与静态结构特征**：
  * **同源二进制通信协议**：Zscaler ThreatLabz 对比发现，RiseLoader 与 RisePro 共用高度相似的自定义 TCP 二进制协议（消息头包含固定魔数 `0x00020001`、4 字节数据长度与 4 字节指令类型），并在会话初始化阶段由服务端下发单字节 XOR 密钥对 JSON 格式载荷进行加密传输，且 C2 端口均伪装复用 `3306`。
  * **加壳与反分析特征**：多数分析样本采用 **VMProtect** 加壳保护，并在全局数组中预置了 35 个常见调试器与监控工具进程名（如 `ollydbg.exe`、`ida64.exe`、`x64dbg.exe`、`wireshark.exe` 等，当前版本尚未激活调用，推测用于后续扩展反调试能力）。
  * **端侧状态标记**：通过注册表路径 `HKEY_CURRENT_USER\SOFTWARE\dmdsaodgmarksmdkgsa` 下的 `var1` 键值标记感染状态，区分首次感染与重复回连请求。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Technical Analysis of RiseLoader (RisePro) - Zscaler ThreatLabz](https://www.zscaler.com/blogs/security-research/technical-analysis-riseloader)
