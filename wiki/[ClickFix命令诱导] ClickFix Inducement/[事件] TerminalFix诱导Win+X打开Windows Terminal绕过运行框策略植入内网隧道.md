# [事件] TerminalFix 诱导 Win+X 打开 Windows Terminal 绕过运行框策略植入内网隧道

* **攻击类型**：ClickFix 命令诱导（TerminalFix 变种：假 Cloudflare Turnstile 覆盖层诱导 `Win+X` 打开 Windows Terminal / PowerShell + DLL 侧载 + PNG 像素隐写 + Python 反向 WebSocket 隧道）
* **活跃时间与地区**：2026 年 8 月披露（结合 H2 2026 生态监测） · 全球（跨多行业企业环境；载荷侦察脚本内置英语、西班牙语与德语多语种过滤规则） · 公开披露指标：Push Security 统计 2026 年 Q2 ClickFix 类威胁占其检出总量的 52%，至 8 月升至 67%（其中 `ERRTRAFFIC`、`TURNTIP`、`NOCHAIN` 三大套件占 73%，`ERRTRAFFIC` 单月占 34%，月租 300–380 美元、已确认 11+ 威胁团伙采用）；同期观察到 84 种不同命令形态（20+ LOLBin 轮换）与约 3,000 个 CPaaS 动态混淆载荷，4/5 的 ClickFix 载荷经 Google/Bing 搜索（被黑站点、恶意广告、SEO 投毒）触发；另有多起大规模被黑站点链条（5,400+ 中小企业站点跨 2,200+ 组织通过 EtherHiding 分发、1,509 个 WordPress 站点及 700+ 个 Ghost CMS 站点）
* **涉事软件与样本**：
  * **被利用系统合法程序与诱饵**：合法签名程序 `LockScreenContentServer.exe`（Windows 锁屏组件）、合法便携式 Python 3.14.5 运行时（`pythonw.exe`）；伪造 Cloudflare Turnstile 验证覆盖层及 `ERRTRAFFIC`、`CLEARFAKE`、`NOCHAIN`、`TURNTIP` 等套件
  * **恶意组件与家族**：`Trojan:Win32/ClickFix.*`、`Trojan:Win32/TermFix.*`、`Trojan:Win32/Posilod.*`、`Trojan:Win64/DLLHijack.DAB!MTB`、`Trojan:Python/Indigo.SA`；伪装“Windows DirectUI Engine”的恶意 `dui70.dll`（未签名，伪造编译时间戳 `2104`）；自定义反向隧道植入体 `client.py`（Indigo）；持久化命名 `LockScreenContentServer_MuODG5yBM`
  * **涉案域名与被黑站点**：反向隧道 C2 `gitnow[.]dev`（443 端口）；隐写 PNG 托管与容灾域名 `bestsocialmedianewspapper[.]com`、`offlineupdater[.]com`；被黑站点示例 `hxxps://linked-log[.]com/`
  * **样本哈希（SHA-256）**：
    * 初始压缩包 `verify_pkg.zip`：`18c2090e8a0ae0568af9b87e59eaf8270f23d2909600ed9db91a9444fd8b278f`
    * 自定义隧道植入体 `client.py`：`b8d107800403b9197e5b7609ceacd8e4cac1b0f9a1d156e6dacd6c3f7794b36a`
    * 恶意侧载 DLL `dui70.dll`（9 个变体）：`ba77feed86bcda49308746421bdc684a432dd5d68c363975b2a3c6831bda3f07`、`026478003fe354134c03acf6890e7d3b153ba08a836eca42350db48f213872ab`、`032b529fac61e550f5dc9489686f519b82d64625fa05a8d9ecf8ba8be9b2ad22`、`df8221a933b38284ebdcb8bffc2df62123c9f5b5f421dd0b070e13e668b3eabf`、`eb1b4be34d05b394fb74efdeb95faecd1d1963be6ecc1b9db2b4757b491f01f0`、`5d43abf5c36ea203176d3300ff14af27b4be81810ad2679b3a62b255e3d6e1c8`、`9a7b4dcd51d9251c177d323d6aaecdfc86674f69bc1af048dc872926d22aaa24`、`342df92235c9dec81203b837addaa38bb85b64b4a48fe71b5303ca86d991991e`、`ededeacf30e493dd632d477fe770ba419aa2848f685ea049381a0a8d2cc3e84d`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（被黑网站与假 Cloudflare Turnstile 覆盖层）

* **行为序列与强迫交互**：
  1. 受害员工访问被入侵的合法网站（如 `hxxps://linked-log[.]com/`），原始网页先短暂加载显示，随即被全屏或局部高仿 Cloudflare Turnstile 人机验证覆盖层遮盖。
  2. 覆盖层完整仿冒 Cloudflare 徽标、勾选框与旋转加载动画，使受害者误以为必须完成网站安全检查才能浏览正常页面；同一生态下的 `ERRTRAFFIC` 等商业套件还支持根据访客操作系统动态切换假蓝屏、缺少字体提示或 `Win+X` 后按 `I` 打开管理员级 PowerShell/Terminal 的交互引导。
* **真实诱骗原话 / 界面文案**：

> **【假 Cloudflare 验证框界面文案（Microsoft / Push Security 报告）】**
> * `"Verify you are human"`（「验证您是人类」）
> * `"Verifying you are human"`（「正在验证您是人类」）

![阶段 1 实景（报告原图）：Microsoft 披露的 TerminalFix 九步完整攻击链总览图（涵盖假 Turnstile 覆盖层、DLL 侧载、PNG 隐写、AD 域侦察与反向隧道）](../assets/report_screenshots/p4_cf/www-microsoft-com-dd7e776156_b062b046.png)

#### 阶段 2：诱导打开 Windows Terminal 绕过运行框限制（剪贴板注入）

* **行为序列与强迫交互**：
  1. 受害者点击假验证框或按页面提示交互后，恶意脚本静默向系统剪贴板写入多行 PowerShell 命令。
  2. 为绕过企业针对传统 ClickFix 广泛部署的“禁用 `Win+R` 运行框”组策略，TerminalFix 页面专门指导用户使用 `Win+X` 快捷菜单（或通过开始菜单搜索、文件资源管理器地址栏等路径）直接打开 **Windows Terminal** 或 **PowerShell** 并粘贴执行，大幅提升复杂多行脚本的成功执行率。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（Microsoft Security Blog）】**
> * 屏幕指引文字要求用户“复制并粘贴一条‘验证’命令”（copy and paste a "verification" command），具体指导用户“打开 Windows Terminal 或 PowerShell 并粘贴命令”（open Windows Terminal or PowerShell and paste the command）。

#### 阶段 3：伪装终端反馈与 DLL 侧载落地

* **行为序列与强迫交互**：
  1. 受害者在 Windows Terminal / PowerShell 中粘贴并执行命令后，脚本首先清屏并以青色字体打印伪造的 Cloudflare 验证启动状态，随后使用自定义 User-Agent 从攻击者基础设施下载压缩包（`verify_pkg.zip`），解压至隐藏工作目录 `C:\ProgramData\f47f2a8c21c9df4e`，并在后台静默拉起批处理脚本 `1.bat`。
  2. 执行收尾时，脚本在终端以绿色字体输出含唯一验证 ID 的“我不是机器人”成功回执，令受害者误以为验证已正常通过并继续等待页面响应。
  3. 与此同时，`1.bat` 启动同目录下的合法微软签名二进制 `LockScreenContentServer.exe`，利用 Windows 加载器优先检索当前目录的机制，强制侧载同目录下的未签名恶意 `dui70.dll`（冒充 Windows DirectUI Engine），在受信任签名进程上下文中隐蔽解码其资源节加密载荷并进入二阶段。
* **真实诱骗原话 / 界面文案**：

> **【终端伪装状态回执（Microsoft Security Blog）】**
> * 青色启动提示：`"Starting Cloudflare verification…"`（「正在启动 Cloudflare 验证…」）
> * 绿色成功确认：`"I am not a robot – Cloudflare ID: f47f2a8c21c9df4e"`（「我不是机器人 – Cloudflare ID：f47f2a8c21c9df4e」）

#### 阶段 4：PNG 隐写拉取、双重持久化、域内侦察与反向隧道建立

* **行为序列与强迫交互**：
  1. **PNG 像素隐写投递**：侧载后的 `dui70.dll` 拉起二阶段 PowerShell 脚本，按故障切换顺序向 `bestsocialmedianewspapper[.]com` 与 `offlineupdater[.]com` 发送 POST 请求下载 3 张 PNG 图片；脚本从像素 RGBA 通道提取隐藏二进制（首张还原可执行程序，第 2、3 张拼接还原拆分的 DLL），重组装落盘后删除原始 PNG 以清除取证痕迹。
  2. **双重持久化与目录隐藏**：投放的批处理脚本校验载荷存在后，以伪装名 `LockScreenContentServer_MuODG5yBM` 同时写入 `HKCU\…\Run` 注册表自启项与每 60 分钟轮询一次的计划任务，并通过系统与隐藏属性隐藏载荷目录。
  3. **多语种域内侦察与异步文件 C2**：脚本采集英语、西班牙语、德语本地化系统信息，枚举域信任关系、Domain Admins 组成员、AD 用户描述与服务器对象并执行定向 ping 探测（覆盖域控、数据库、备份、网关与邮件服务器），同时部署基于本地文件监视的 PowerShell 异步命令执行循环。
  4. **Python 反向隧道枢纽**：脚本拉取官方签名的便携式 Python 3.14.5 运行时与自定义植入体 `client.py`，通过无窗口的 `pythonw.exe` 后台静默启动，向 `gitnow[.]dev:443` 发起加密 WebSocket 反向隧道，将受害企业主机变为可穿透内网任意 TCP 主机与端口的 SOCKS 级跳板节点。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的新增诱骗话术。

---

### 真实样本静态逆向与代码对抗特征

* **Win+X 策略绕过机制**：企业常规组策略仅屏蔽 `Win+R` 运行框，而 Windows 针对 `Win+X` 超级用户菜单缺乏内置禁用策略，且终端入口还可通过资源管理器地址栏、任务管理器“运行新任务”或文件夹右键菜单触达；TerminalFix 利用终端原生支持多行脚本的特性承载更复杂的下载与伪装逻辑。
* **签名宿主 DLL 侧载与伪造时间戳**：`LockScreenContentServer.exe` 对 `dui70.dll` 存在静态导入依赖，攻击者利用加载顺序劫持在受信任签名进程内运行代码，并向未签名恶意 `dui70.dll` 写入 `2104` 年的伪造未来编译时间戳，核心载荷加密藏于 PE 资源节中并在内存完成解密。
* **RGBA 像素隐写与拆分载荷传输**：`Extract-RawFileFromImage` 读取 PNG 像素 RGBA 通道字节流，前 8 字节定义为 64 位整数载荷长度，其余为载荷本体；二阶段将单个 DLL 拆分为两半分别嵌入两张 PNG，使网络传输层完全无法直接识别 PE 文件头特征。
* **合法 Python 运行时自带（BYOI）与多路复用 WebSocket 隧道**：攻击者直接从 python.org 下载未修改的签名便携式 Python 3.14.5 配合 `pythonw.exe` 静默拉起（默认 `DEBUG = False`），彻底规避可执行文件签名缺失告警；`client.py` 在 `/tunnel` 端点升级 TLS WebSocket 连接（强制禁用证书校验 `CERT_NONE`），在 Chrome/Firefox/Safari 等 4 组浏览器 UA 间随机轮换，并通过自定义 7 字节二进制协议头（类型 + 流 ID + 长度，共 8 种控制消息）在单一 TLS 通道内多路复用任意 SOCKS5 风格内网 TCP 代理流量及远程 `os._exit()` 销毁指令。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [TerminalFix campaign deploys a reverse tunnel through multistage intrusion - Microsoft Security Blog](https://www.microsoft.com/en-us/security/blog/2026/08/28/terminalfix-campaign-deploys-reverse-tunnel-through-multistage-intrusion)
  * [The numbers behind ClickFix attacks in H2 2026 - Push Security](https://pushsecurity.com/blog/the-state-of-clickfix-by-detection-data)
