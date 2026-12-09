# [事件] Vidar Stealer 仿冒 DeepSeek 与伪签名膨胀加载器 Steam 隐蔽 C2 窃密

* **攻击类型**：ClickFix 命令诱导（高仿 DeepSeek 假合作伙伴注册与假 CAPTCHA 剪贴板注入）＋ 恶意搜索广告假软件破解包（伪代码签名、体积膨胀逃逸及 Steam / Telegram 隐蔽 C2 解析）
* **活跃时间与地区**：2025 年 1 月末至 2026 年 7 月（DeepSeek 仿冒域名注册于 2025-01-31；2026 年 4 月中下旬爆发波次，4 月 21–22 日单日样本峰值分别达 31 与 33 个） · 美国、欧盟个人与中小企业，以及全球 AI 工具与破解软件搜索用户 · 公开披露指标：Unit 42 于 2026 年 4 月波次首批捕获 43 个加载器与核心样本（含 27 个独立构建 UUID），并于 4 月 24 日追加发现 56 个变体 B 样本，合计 99 个载荷样本；Zscaler ThreatLabz 指出前一年利用新注册域名的加密攻击同比激增 400%+
* **涉事软件与样本**：
  * **恶意家族与构建器**：`Vidar Stealer`（2025 年波次 Botnet ID：`oomaino5`）、`XMRig` 门罗币挖矿木马（捆绑包代号 `X3D MINER`）、`Factory-v3` / `UpdateFactory` MaaS Go 构建器（共享于并发 Lumma Stealer 活动）
  * **伪装诱饵与仿冒实体**：高仿 DeepSeek 站点（`deepseekcaptcha[.]top`）、假冒破解软件密码保护 `.bin` 压缩包；伪造代码签名证书主体 `CN=justwatch[.]com`（JustWatch GmbH，签发者 `CN=WR3`，序列号 `2f:7e:f0:15:7d:17:62:5c:09:86:91:ce:f1:ff:7d:63`，有效期 `2026-03-09` 至 `2026-06-07`）与 `CN=*.bleacherreport[.]com`（仿冒签发者 `CN=GlobalSign Atlas R3 DV TLS CA 2026 Q1`）
  * **涉案域名、C2 与死信箱通道**：载荷投递 `http://book[.]rollingvideogames[.]com/temp/1.exe`；地理位置探测 `ip-api[.]com/json`；Steam 社区死信箱 `https://steamcommunity[.]com/profiles/76561199825403037`；Telegram 频道 `https://t[.]me/b4cha00`、`ci0iiif`；C2 服务器 IP `77.239.117[.]222`、`95.216.178[.]57`、`95.217.246[.]174`、`136.243.203[.]109`（443 端口 SSL SHA1：`ab92f731ab20774dfdb95664ee41a2fbafe2a284`）、`138.199.246[.]13`、`116.203.243[.]208`、`136.243.203[.]111`；矿池 `pool.supportxmr[.]com`
  * **落盘组件与关键样本哈希（SHA-256）**：
    * Vidar 初始样本 `1.exe`（2025-02 波次）
    * Vidar 核心载荷（Cluster D）：`7ed4a256e1d281cb4f194d13ff554fd4fb280dafde0a67a18115ea038ea6c87d`（imphash：`c10333c92889b65c3590ef2b3819b420`）
    * 落盘组件：`%TEMP%\MicrosoftUpdate.exe`（Vidar 组件）、`%AppData%\Roaming\Microsoft\Windows\Temp\MicrosoftEdgeUpdate.exe`（XMRig 启动器）、`libuv-1.dll`、`WinRing0x64.sys`（内核驱动）、`mgwthmc2.dat`（Monero 配置）、`NisSrv.exe`（伪装 Windows Defender 网络检查服务的持久化副本）、`%StartUp%\FEbJCNWOCKMJ.bat`
    * Cluster A（x64 体积膨胀 Go 加载器 26 例，imphash `d42595b695fc008ef2c56aabd8efd68e`）：`097a87cfa4a5186aba3bba096866692951bde59c6f0c2e8c1c4a599246d14da8`、`201594c9d173bba6cb509407ecba378c19b93da0a81a2182a913c480e6dbb54e`、`f0dcb7e407de85d8de8e2221df8dddecac8aec88af8975c9f07e14100f6edb88` 等（完整 26 例见 Unit 42 原报告）
    * Cluster B（x64 伪造 `MpClient.dll` 侧载加载器 13 例，imphash `d8b31f8c03e0c76ff245ed05a15ffe6c`）：`0a6a67a2fc4d79ec1cd8afc5b8b7a5e69a406e53d57a7334e097c5d0644de5f6`、`488d941b7b4428b0f4a0e5495e3857b9b96215fb3e7f164b06640d59096425e6`、`e9e5e748ec5c0b811c8e60b0e55059edb4d2df86ff3ca45969e57d5fecb11a38` 等（完整 13 例见 Unit 42 原报告）
    * Cluster C（x86 Go 加载器 3 例，imphash `1aae8bf580c846f39c71c05898e57e88`）：`03e6f4f49cec3af38bbec9ed64c195c7a85a630ec989efb3669f04a2993c1dd7`、`914c18a04a2727bba9cecab78a1d516ec3c7a3f667e0e5a6081aa0e9206a69fe`、`d78082dc33c6dca98316e865efa9829c6eb5a97c2ca3cd4ea6c2123a5f6ae45b`
    * 变体 B（56 例伪造 BleacherReport 签名加载器）：`15489bcd6e4602b41c9a787ec8d7ab027d5e45d400938048bb1c702ad5937980` 至 `f760bc16a585325ba9d74917f9e0994d3a4164c1141158c799b619d2c823e818`（完整 56 例见 Unit 42 原报告）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（仿冒 DeepSeek 站点与恶意搜索广告假破解包）

* **行为序列与强迫交互**：
  1. **分支 A（DeepSeek 仿冒 ClickFix 诱饵，2025-02）**：攻击者在 DeepSeek 聊天机器人爆火后迅速于 2025 年 1 月 31 日抢注形近域名 `deepseekcaptcha[.]top`，高仿 DeepSeek 品牌界面，引导访客完成所谓“合作伙伴注册”（partner registration）与“安全验证”，点击验证按钮后跳转到虚假 CAPTCHA 人机校验页面。
  2. **分支 B（恶意广告假破解软件诱饵，2026-04）**：攻击者通过恶意搜索引擎广告（malvertising）吸引搜索正版软件破解版或通用安装包的消费级与中小企业用户，诱导其下载带密码保护且伪装成 `.bin` 扩展名的压缩包，以此绕过邮件网关与无密码自动化沙箱检测。
* **真实诱骗原话 / 界面文案**：

> **【DeepSeek 仿冒页交互标签（Zscaler ThreatLabz 报告）】**
> * 确认按钮文案：`"I’m not a robot"`（「我不是机器人」）
>
> **【原文转述话术（Zscaler ThreatLabz / Unit 42 报告）】**
> * `deepseekcaptcha[.]top` 网页敦促访客完成“验证”（verification）流程并提示进行“合作伙伴注册”（partner registration）；Unit 42 捕获的恶意广告着陆页则将带密码 `.bin` 压缩包及内部二进制文件伪装成受版权保护热门软件的破解版或通用安装程序。

#### 阶段 2：剪贴板命令注入 / 伪签名与膨胀文件诱导放行

* **行为序列与强迫交互**：
  1. **分支 A（ClickFix 剪贴板注入）**：用户在仿冒 DeepSeek 的假 CAPTCHA 页面点击 `"I’m not a robot"` 后，页面内嵌 JavaScript 自动将混淆后的多步终端执行命令静默写入系统剪贴板，并在屏幕弹出指引要求打开 Windows 运行对话框（`Win+R`）粘贴执行。注入命令末尾特意附带注释性伪装文字，掩盖前方添加 Defender 排除路径及从 `book[.]rollingvideogames[.]com/temp/1.exe` 下载运行 Vidar 的真实意图。
  2. **分支 B（伪造品牌代码签名与体积膨胀放行）**：在假破解包路径中，用户解压密码压缩包后获得的加载器刻意携带伪造自知名媒体/流媒体品牌（`CN=justwatch[.]com` 或 `CN=*.bleacherreport[.]com`）的 Authenticode 签名；尽管因未链接至受信任根证书会被 SmartScreen 提示未受信任，但签名属性框中出现可识别品牌名称足以诱使部分受害者手动放行执行。同时，加载器被填充至最高 491 MB 使其超出常规 50–100 MB 云端沙箱体积上限而免遭静态/动态拦截。
* **真实诱骗原话 / 界面文案**：

> **【剪贴板命令尾部伪装注释（Zscaler ThreatLabz 报告）】**
> * `# ✅ ''I am not a robot - reCAPTCHA Verification ID: 1212''`（「# ✅ ''我不是机器人 - reCAPTCHA 验证编号：1212''」）

#### 阶段 3：Steam / Telegram 死信箱解析与 AMSI 内存绕过

* **行为序列与强迫交互**：
  1. **C2 死信箱（Dead-Drop）隐蔽解析**：Vidar 核心载荷运行后不直接硬编码单一长期域名，而是首先访问公开托管的 **Steam 社区个人资料页**（`steamcommunity[.]com/profiles/76561199825403037`）或 **Telegram 频道**（`t[.]me/b4cha00`、`ci0iiif`）动态读取当前活跃 C2 IP 地址（如 `136.243.203[.]109` 等），规避传统域名与 IP 封禁策略。
  2. **环境探测与 AMSI 失效**：执行窃密前，载荷先枚举进程并向 `ip-api[.]com/json` 发起 GET 请求获取受害者公网 IP 与国家信息，随后在内存中将 `amsi.dll` 的 `AmsiScanBuffer` 函数前 6 字节覆写为直接返回 `E_INVALIDARG`（`0x80070057`），削弱系统脚本与内存扫描防护，同时以 Registry Run 键（`SystemAgentService`）、登录触发计划任务及 Startup 批处理建立三重持久化（主副本伪装为 Defender 进程名 `NisSrv.exe`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的交互话术。

#### 阶段 4：全量窃密、门罗币挖矿与双通道商业收割

* **行为序列与强迫交互**：
  1. **Vidar 浏览器与加密资产收割**：核心进程将窃密组件写入 `%TEMP%\MicrosoftUpdate.exe` 并启动，按 C2 下发的通配规则定向扫描并打包以下资产，打包为 ZIP 上传至 `136.243.203[.]109:443`：
     * **浏览器数据**：Chrome、Edge、Edge Beta/Dev/SxS、Brave、Opera/Opera GX/Opera Crypto、Vivaldi、Firefox、360Browser、QQBrowser、Thunderbird 等 20 余款浏览器的登录凭据、Cookie 与自动填充数据；
     * **加密钱包扩展与本地密钥文件**：覆盖 MetaMask、Phantom、OKX Web3、Trust Wallet、Bitget Wallet、Solflare、Exodus、Ronin、Keplr、Rabby、Bitwarden、KeePassXC-Browser 等 70 余款扩展，以及磁盘上匹配 `*wallet*`、`*seed*`、`*private*`、`*2fa*`、`*ledger*`、`*trezor*`、`*recovery*` 等关键词的文本/密钥文件。
  2. **XMRig 同步挖矿与 Telegram 战报回传**：同源包将 `MicrosoftEdgeUpdate.exe`、`libuv-1.dll`、`WinRing0x64.sys` 与内存解密生成的 `mgwthmc2.dat` 落地，以受害者 C 盘卷序列号哈希生成 8 位 HWID 附加至 `auth_token`，连接 `pool.supportxmr[.]com` 劫持 CPU 算力挖掘门罗币（Monero）；同时向操作员 Telegram 频道发送标注 `"X3D MINER • NEW LOG"` 的感染与窃密通知，实现“黑市售卖日志 + 算力挖矿”双重变现。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的诱骗话术（注：`"X3D MINER • NEW LOG"` 为攻击者后台 Telegram 运营通知标签）。

---

### 真实样本静态逆向与代码对抗特征

* **Factory-v3 / UpdateFactory Go 构建器与反取证特征**：Unit 42 分析的 43 个样本均包含 Go 1.25.9（定制预发布工具链）构建路径元数据 `C:\Users\Administrator\Desktop\UpdateFactory\compiler\1.25.9\go\src\runtime\cgo`，共衍生 27 个独立构建 UUID 规避哈希查杀；统一清零 PE `TimeDateStamp`、剥离 PE 版本信息、将 DLL 导入表精简至仅依赖 `kernel32.dll`，并将用户自定义类型名混淆为 `V######` 模式。
* **伪造 Authenticode 证书签名仿冒**：变体 A 使用自签根 CA `WR3` 伪造 `CN=justwatch[.]com`；2026 年 4 月 24 日演进的变体 B 将主体替换为 `CN=*.bleacherreport[.]com` 并克隆 `GlobalSign Atlas R3 DV TLS CA 2026 Q1` 签发者名称以增强视觉欺骗性（两家被仿冒企业均未被入侵）。
* **491 MB 空字节体积膨胀（File-Size Inflation）**：Cluster A/C 加载器在最后一个 PE 节尾部追加数百 MB 空字节（`0x00`），最大样本达 491 MB，而实际有效恶意代码仅 2.3 MB（压缩后约 2.4 MB），专门触发安全网关及云端沙箱 50–100 MB 的体积跳过阈值。
* **Windows Defender `MpClient.dll` 搜索顺序劫持**：Cluster B 的 13 个 x64 DLL 样本仿冒导出 `MpAllocMemory`、`MpClientUtilExportFunctions`、`MpConfigOpen`、`MpFreeMemory` 等 13 个 Windows Defender API 函数，用于在高优先级路径劫持合法组件加载流程。
* **多层 XOR 字符串解密与 AMSI 内存补丁**：核心载荷 `7ed4a256...` 使用单字节密钥 `0x05` 混淆 `amsi.dll`（`dhvl+aii`）与 `AmsiScanBuffer`（`DhvlVfdkGpcc\`w`）字符串，在内存中向 `AmsiScanBuffer` 起始位置写入返回 `0x80070057`（`E_INVALIDARG`）的补丁指令；另采用 32 字节循环 XOR 密钥（`69946018ddda1058ce5c2a556c78a747838865c47074dcb165effb0840cb1cf5`）加密存储 Telegram Bot Token、门罗币钱包地址及矿池域名。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Zscaler ThreatLabz: DeepSeek Lure Using CAPTCHAs to Spread Vidar Malware (2025-02)](https://www.zscaler.com/jp/blogs/security-research/deepseek-lure-using-captchas-spread-malware)
  * [Palo Alto Unit 42: Vidar Stealer Unmasked — Code Signing Abuse, Go Loaders & File Inflation (2026)](https://unit42.paloaltonetworks.com/vidar-stealer-xmrig-miner-campaign-analysis)
