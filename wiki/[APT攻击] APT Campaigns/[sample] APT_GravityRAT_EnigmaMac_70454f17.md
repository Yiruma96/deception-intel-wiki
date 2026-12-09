# [sample] APT_GravityRAT_EnigmaMac_70454f17（区域 APT GravityRAT 伪装 Enigma 安全聊天工具 macOS 窃密木马实样）

* **攻击类型**：APT 伪装合法客户端与 TCC 权限诱导（macOS Tkinter 伪造加密聊天界面 + 完整磁盘访问权限诱导 + 加密回传窃密）
* **活跃时间与地区**：Historical / LocalPool 归档样本 · 南亚方向（GravityRAT 区域 APT 活动） · 归档包体积 17,006,974 字节（内含 3 个成员，核心被审反编译源码 `Enigma.py` 94,535 字节）
* **涉事软件与样本**：恶意家族 `GravityRAT`；伪装应用 `Enigma`（加密聊天工具）；C2 端点 `hxxps://download[.]enigma[.]net[.]in/90954349[.]php` 与 `hxxps://download[.]enigma[.]net[.]in/share/`；定制 User-Agent `M_22CE2F63F5FF02F6B9754242E4BEE237`；关联母事件档案 `[APT] FinSpy与GravityRAT商业及区域APT跨平台macOS监控与伪装聊天木马`；解包核心源码 `6b2ff7ae_Enigma.py` SHA-256 `6b2ff7ae79caf306c381a55409c6b969c04b20c8fda25e6d590e0dadfcf452de`（原归档 `GravityRAT.zip` SHA-256 `238458ac297a29807c39d94e4dc2536e57269726e71f664b2d62c44344466a18`，原主载荷引用标识 `70454f1794ee4626a9d70f58aa570bca14da1c40432a2dd1bec5f51b0efcc13f`；样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/GravityRAT_6b2ff7ae79ca_GravityRAT.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/GravityRAT_6b2ff7ae79caf306.py`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装 Enigma 加密聊天客户端投递与启动

* **行为序列与强迫交互**：
  1. 归档包 `GravityRAT.zip` 内含 `GravityRAT/Enigma/Enigma`、`GravityRAT/Enigma/Enigma.py`（94,535 字节）及溯源说明 `GravityRAT/readMe.txt`。
  2. 木马伪装成名为 `Enigma` 的安全聊天软件，运行后通过 `Tkinter` 构建带消息交互区和文件选择器（`tkFileDialog`）的桌面图形界面以降低受害者戒备。
* **真实诱骗原话 / 界面文案**：原文未披露聊天窗口按钮与完整标题的未截断文案。

#### 阶段 2：借操作受阻弹窗诱导授予完整磁盘访问权限（FDA）

* **行为序列与强迫交互**：
  1. 当程序在 macOS TCC 沙箱限制下访问受保护目录失败时，主动调用 `tkMessageBox.showerror` 弹出错误提示框。
  2. 弹窗以“操作不被允许”为由，明确指引受害者打开“系统偏好设置 > 安全性与隐私”手动为 `Enigma` 授予完整磁盘访问（Full Disk Access）权限。
* **真实诱骗原话 / 界面文案**：

> **【Tkinter 报错诱导弹窗原文（源码字面截取）】**
> * 弹窗标题：`'Enigma: Operation Not Permitted.'`（Enigma：操作不被允许。）
> * 弹窗正文：`'Go to System Preferences > Security & Privacy and give Ful...'`（前往“系统偏好设置 > 安全性与隐私”并授予完整……）

#### 阶段 3：本地目录探测、持久化配置与数据采集

* **行为序列与强迫交互**：
  1. 源码导入 `subprocess`、`sqlite3`、`glob`、`hashlib` 等模块用于本地信息收集与命令执行，并直接通过 `os.popen('ls ~/Library/Safari')` 探测 Safari 浏览器配置目录。
  2. 程序调用 `sudo crontab` 配置每两分钟触发一次的定时持久化任务，确保重启或退出后仍保持驻留。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：混合加密通道建立与 C2 外传

* **行为序列与强迫交互**：
  1. 通过 `requests` 会话设置定制 HTTP 头 `User-Agent: M_22CE2F63F5FF02F6B9754242E4BEE237`，避开常规脚本默认 UA 特征。
  2. 使用 `AES` 与 `PKCS1_OAEP`（RSA）混合加密保护通信载荷，并通过 `Elog` 类以 Base64 表单 POST 方式将日志与采集数据回传至 `hxxps://download[.]enigma[.]net[.]in/90954349[.]php` 与 `hxxps://download[.]enigma[.]net[.]in/share/`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **反编译源码身份验证**：被核验内层样本 `6b2ff7ae_Enigma.py` 首字节魔数为 `# uncomp`，系 `uncompyle6` 反编译得到的 Python 2.7 源码（内嵌原始文件名 `Embedded file name: Enigma.py`）。
* **GUI 载体与诱导接口**：源码导入 `Tkinter as tk, ttk, tkFont as tkfont, tkFileDialog, tkMessageBox`，依托真实可用的窗口界面与文件对话框架掩护恶意窃密逻辑，并在权限受限分支触发 `tkMessageBox.showerror` 引导 TCC 授权。
* **通信与加密特征**：硬编码端点 `dURL = 'hxxps://download[.]enigma[.]net[.]in/90954349[.]php'` 及 `/share/` 路径；通过 `SSN.headers.update({'User-Agent': 'M_22CE2F63F5FF02F6B9754242E4BEE237'})` 定制流量指纹；结合 `Crypto.Cipher`（`AES`、`PKCS1_OAEP`）及 `SHA256` 加密封装回传内容，`Elog` 类使用 `K=vErr/vLog` 表单键上传运行日志。
* **本地探测与持久化锚点**：源码存在 `os.popen('ls ~/Library/Safari')` 目录枚举、`sqlite3` 导入以及基于 `sudo crontab` 的 `*/2 * * * *` 周期调度命令字符串。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为本地归档实样逆向档案，无独立外部网页报告 URL（样本来源池：`ObjectiveSee_Local` / `live_malwarebazaar`；关联母事件：`wiki/[APT攻击] APT Campaigns/[APT] FinSpy与GravityRAT商业及区域APT跨平台macOS监控与伪装聊天木马.md`）。
* **真实下载样本**：
  * 核心解包源码 `6b2ff7ae_Enigma.py` SHA-256：`6b2ff7ae79caf306c381a55409c6b969c04b20c8fda25e6d590e0dadfcf452de`（原归档 `GravityRAT.zip` SHA-256：`238458ac297a29807c39d94e4dc2536e57269726e71f664b2d62c44344466a18`）
  * 样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/GravityRAT_6b2ff7ae79ca_GravityRAT.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/GravityRAT_6b2ff7ae79caf306.py`
  * 本地语料解包与归档路径：[6b2ff7ae_Enigma.py](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/70454f1794ee4626/inner_extracted/6b2ff7ae_Enigma.py)、[GravityRAT.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/GravityRAT.zip)
