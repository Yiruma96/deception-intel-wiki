# [事件] WhiteSnake Stealer 恶意 PyPI 包与 Tor C2 跨平台窃密木马

* **攻击类型**：开发者供应链投毒与恶意软件分发（恶意 PyPI 包 `setup.py` 安装期执行 ＋ 破解软件诱饵投递 WhiteSnake Stealer 跨平台窃密木马与远控终端）
* **活跃时间与地区**：2023 年至 2025 年 · 全球开发者与 Windows / Linux 用户 · 公开披露指标：SonicWall Capture Labs 依托覆盖近 200 个国家和地区超 100 万安全传感器的威胁网络捕获该新版变体（本篇未披露单波次具体感染总数或涉案金额）
* **涉事软件与样本**：
  * **恶意家族与投毒载体**：`WhiteSnake Stealer`（MaaS）；原汇总关联恶意 PyPI 包 `nigpal`、`figflix`；Windows 持久化伪装目录 `%LocalAppData%\RobloxSecurity\WhiteSnake_Stealer.exe`（计划任务名 `WhiteSnake_Stealer`）
  * **涉案 C2 与回传通道**：HTTP C2 `hxxp://45[.]61[.]137[.]41:8080/sendData`；Telegram Bot 通知接口 `hxxps://api[.]telegram[.]org/bot6889064496:AAHoMJK9ptSrhXHFUPG4rXCObxc34Q3oqzY/sendMessage?chat_id=1914807690`；原汇总关联 Tor 匿名隐藏服务 C2 通道
  * **样本哈希（SHA-256）**：`94048358360fd46766cdf1d4f487c1c61a391f97ebc10704c388170ae4e66b88`（SonicWall Capture Labs 披露新版 Windows 样本）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（PyPI 投毒包与伪装软件诱饵）

* **行为序列与强迫交互**：
  1. **开发者供应链路径（原汇总档案记录）**：攻击者在 PyPI 官方仓库发布仿冒或伪装工具包（如 `nigpal`、`figflix`），诱使开发者在终端执行 `pip install` 拉取依赖。
  2. **终端用户软件诱饵路径（原汇总档案及样本特征）**：面向普通 Windows/Linux 用户，将木马捆绑为破解软件或伪装安装程序（配置中内嵌 `RobloxSecurity` 等伪装目录名）诱导运行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体诱骗话术。

#### 阶段 2：安装期执行与跨平台环境适配

* **行为序列与强迫交互**：
  1. **跨平台载荷释放**：PyPI 路径在 `setup.py` 安装阶段即自动触发恶意脚本，按宿主操作系统分流——Linux 环境运行 Python 窃密脚本，Windows 环境释放并执行 WhiteSnake Stealer 主程序。
  2. **互斥锁与可选反虚拟机自检**：SonicWall 分析的新版 Windows 样本首先检测配置中的互斥锁（Mutex），若检测到已存在实例则立即退出；若配置开启 AntiVM 标志（新版默认设为 `0`，开启时设为 `1`），则通过 WMI 查询 `Win32_ComputerSystem` 的 `Model` 与 `Manufacturer` 属性，匹配 `virtual`、`vmbox`、`vmware`、`thinapp`、`VMXh`、`innotek gmbh`、`tpvcgateway`、`tpautoconnsvc`、`vbox`、`kvm`、`red hat`、`qemu` 等关键字，命中即中止运行。
  3. **可选持久化与自删除（配置开关控制）**：当持久化开关启用时，木马将自身复制至配置指定的 `%AppData%`/`%LocalAppData%\RobloxSecurity\WhiteSnake_Stealer.exe`，创建每分钟执行一次的计划任务 `WhiteSnake_Stealer`，随后删除桌面原始可执行文件并从新路径拉起。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：端内广谱资产窃密与远控终端驻留

* **行为序列与强迫交互**：
  1. **浏览器与邮箱客户端窃取**：通过 `Create()` 调起 `ProcessCommands()`，定向扫描 Firefox、Thunderbird、Chrome、Edge、Brave、Opera、OperaGX、Vivaldi、YandexBrowser、CocCoc、CentBrowser、Chromium 等 12 款浏览器的 `Cookies`、`Autofills`、`Login Data`、`History`、`Network\Cookies` 与 `Web Data`，并同步采集 Outlook、Foxmail 等邮件客户端及 Telegram 会话数据。
  2. **加密钱包与扩展全覆盖**：扫描 14 款桌面钱包本地目录（Ledger Live、Atomic、WalletWasabi、Binance、Guarda、Coinomi、Bitcoin、Electrum、Electrum-LTC、Zcash、Exodus、JaxxLiberty、JaxxClassic、Monero）及 5 款浏览器钱包扩展（MetaMask `nkbihfbeogaeaoehlefnkodbefgpgknn`、Ronin `fnjhmkhhmkbjkkabndcnnogagogbneec`、BinanceChain `fhbohimaelbohpjbbldcngcnapndodjp`、TronLink `ibnejdfjmmkpcnlpebklmnkoeoihofec`、Phantom `bfnaelmomeimhlpmgjnjophhpkkoljpa`）。
  3. **多模态监控与远程控制指令**：内置屏幕截图采集、WMI 探测并录制麦克风（`Win32_SoundDevice`）与摄像头 PNG 画面（`Win32_PnPEntity`）、动态加载键盘钩子（`KEYLOGGER` 指令，默认关闭）以及 Wi-Fi 凭据与周边 BSSID 探测（分别保存为 `Apps\WifiCredentials.txt` 与 `Apps\WifiNearby.txt`）；同时支持远程终端下发 `UNINSTALL`、`PING`、`REFRESH`、`SCREENSHOT`、`DPAPI`、`WEBCAM`、`MICROPHONE`、`COMPRESS`、`DECOMPRESS`、`TRANSFER`、`GET_FILE`、`LIST_FILES`、`LIST_PROCESSES`、`PROXY_SETUP`、`KEYLOGGER`、`LOADEXEC` 等 16 项远控指令。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：XML 序列化加密与多通道数据回传

* **行为序列与强迫交互**：
  1. **系统指纹采集与混合加密打包**：木马通过 WMI 收集处理器、显卡、物理内存、磁盘、机型信息，并读取注册表 `SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall` 枚举已安装软件、运行进程与已加载 DLL 模块；随后使用 `XmlSerializer` 将窃密数据序列化为 XML，经压缩后使用 `RNGCryptoServiceProvider()` 生成随机 RC4 密钥加密，默认启用 RC4 + RSA 双层加密（内置 RSA 公钥加密 RC4 会话密钥）。
  2. **HTTP 回传、`.wsr` 备选外传与 Telegram 告警**：优先尝试通过 `SendC2()` 将 Base64 编码的受害者标签、用户名、主机名与国家参数拼接至配置 C2 URL（如 `45[.]61[.]137[.]41:8080/sendData`）；若主 C2 不可达，则生成 `<5位随机字符>_<username>@<computername>_report.wsr` 日志文件（如 `fTdXL_administrator@WIN-K973GNOQK0A_report.wsr`），轮询备选 IP 列表并通过 HTTP `PUT` 上传（或经 Tor 隐藏服务回传），成功后立即调用 Telegram Bot API 向指定 `chat_id` 发送含系统版本、国家、用户与回传包大小的通知。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **新版去混淆策略与配置开关化**：SonicWall 分析的样本 `94048358360fd46766cdf1d4f487c1c61a391f97ebc10704c388170ae4e66b88` 移除了早期版本中的字符串解密层，核心模块名与功能逻辑以较明晰的 .NET 结构呈现，并将 AntiVM、Persistence 与 Keylogging 设为配置文件中的布尔开关，支持操作员按需启用或通过远控指令按需触发。
* **动态运行时 API 解析与 WMI 硬件感知**：键盘记录模块在运行时按需加载 `UnhookWindowsHookEx`、`CallNextHookEx`、`GetKeyState`、`GetKeyboardState`、`GetKeyboardLayout`、`ToUnicodeEx`、`MapVirtualKeyA` 等 Windows Hook API；外设窃密模块则先通过 WMI 查询确认麦克风或摄像头数量后再执行采样，避免在无外设的沙箱环境中触发异常。
* **WSR 归档容灾与 RC4+RSA 混合加密**：当 `SendC2()` GET 请求失败时自动退避为本地生成 `.wsr` 加密包并轮询备用服务器列表执行 `PUT` 传输，有效保证断网重连或单点 C2 失效后的数据回传稳定性。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [WhiteSnake Stealer: Unveiling the Latest Version — Less Obfuscated, More Dangerous - SonicWall](https://www.sonicwall.com/blog/whitesnake-stealer-unveiling-the-latest-version-less-obfuscated-more-dangerous)
