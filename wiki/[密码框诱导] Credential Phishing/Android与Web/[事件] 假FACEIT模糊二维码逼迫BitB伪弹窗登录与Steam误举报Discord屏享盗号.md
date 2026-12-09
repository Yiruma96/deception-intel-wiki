# [事件] 假FACEIT模糊二维码逼迫BitB伪弹窗登录与Steam误举报Discord屏享盗号

* **攻击类型**：密码框诱导 · 浏览器内嵌伪弹窗（BitB）/ 浏览器中间人 DOM 流式代理（BitM）结合社交平台“误举报”恐吓及木马化安装包投放
* **活跃时间与地区**：2024-06 至 2026-07（2024-06 首次出现依托 `pages[.]dev` 针对 Steam 的 BitB 活动；2025-01 至 2025-03 冒充 Navi 战队活动；2025-06 起 UAT-11795 活跃；2025-11 Sneaky2FA 集成 BitB；2026-02 Discord 误举报骗局活跃；2026-06 假 FACEIT 模糊二维码 BitB 与 Bluekit 规模化运行） · 全球（以 PC 游戏玩家、Counter-Strike 2 玩家、Discord 用户/内容创作者及企业 SSO 用户为主；UAT-11795 遥测主要集中于美国，并波及德国、罗马尼亚与委内瑞拉） · 定量指标：Silent Push 搜索 HTML 标题 `"Navi Roulette"` 命中数百个可疑站点，其 YouTube 推广视频获超 600 次点赞，高价值 Steam 账号在地下或转售市场（如 `playerauctions[.]com`）标价可达数万美元；Netcraft 在 2026 年 6 月单周内检测到约 70 个活跃 `Bluekit` 主机名
* **涉事软件与样本**：
  * **仿冒品牌与平台**：`FACEIT`（官方域名 `faceit.com`）、`Steam`（`steamcommunity.com` / `steampowered.com`）、职业电竞战队 `Navi`（`cs.money × NAVI` 联名伪装）、`Discord`、`Adobe Acrobat Reader`、`Microsoft`、`Cloudflare`；UAT-11795 亦木马化伪装 `FaceitInstaller_x64.exe`、`MobaXterm_v26.1.exe`、`WebEx_Client.exe`、Zoom 安装包与 `dbeaver-ce-windows-x86_64.exe`
  * **涉诈与钓鱼域名 / 基础设施**：假 FACEIT 域名 `faceit-discord.com`、`faceit-clubs-verify.com`、`faceit-verification-clubs.com`；假 Navi 抽奖域名 `caserevs[.]com`、`caseneos[.]com`、`caseneiv[.]com`、`casenaps[.]com`、`caseners[.]com`、`simplegive[.]cn`、`caseneus[.]cfd`（专用主机 IP `77.105.161[.]50`）；`Sneaky2FA` 观测域名 `previewdoc[.]us` 及其子域（另含 `Raccoon0365` 的 `"BITB mini-panel"`）；`Bluekit` PhaaS（基于 `rrweb` 实现 BitM）；UAT-11795 载荷暂存与 C2 域名 `zynaris[.]io`、`web-devtools[.]com`、`eorthopaedics[.]com`、`sastoro[.]com`、`windowscreenrepairnearme[.]com`、`aipythondevs[.]com`、Polygon 备用 C2 智能合约 `0x6ae382ed2154cc84c6672e4e908cd2c69c1b35ba`、Telegram 机器人 `8384531459`（`skuefq_bot`）与 `7993597060`（`komandastuk_bot`）及频道 `stuk komanda`
  * **关联家族与旧档记录哈希**：`Starland RAT`（Python 内存远控，旧档所附 Talos IOC 记录：`162e436f18fe6099c57855c8d63fd747493624e87702dc749b242eb9a6b758ca`）、`FaceitInstaller_x64.exe`（旧档记录：`1a01ad25712d306f27f526332fdccf959f2de53207b54e4e80f60faa804d6cb6`）、`CastleStealer`（.NET 窃密木马，旧档记录：`896185a89bd7eb0520b03fdcfb8db0be98b43cf15f14041d73b23d3988c1bcab`）、`WLDR`（PowerShell 内存 C2 后门）、`Remcos RAT`（无本地样本总库路径）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：多渠道社区引流与“误举报”恐吓触达（接触与引流）

* **行为序列与强迫交互**：
  1. **支线 A（假 Navi 免费开箱与假 FACEIT 身份验证引流）**：攻击者在社区论坛、聊天服务器、YouTube 视频推广（如 2025 年 1 月推广 `caserevs[.]com` 的视频获得逾 600 个疑似刷量点赞）、社交媒体帖文及私信中投放钓鱼链接。假 Navi 页面（如 `caseneus[.]cfd` 与中文站点 `simplegive[.]cn`）以“免费开箱”赠送 CS2 饰品为饵；假 FACEIT 页面（`faceit-clubs-verify.com` 等）则以“免费可选实名验证以共建可信社区”或声称“CS2 账号存在异常，需更新信息证明非作弊或非小号（smurf account）”为由诱导访问，页面完整复制官方视觉并保留指向真实 FACEIT 博客与支持页面的外链（偶见同时出现 `"Copyright 2024"` 与 `"Copyright 2025"` 等破绽）。
  2. **支线 B（Discord “误举报”恐吓引流）**：Bitdefender 披露，陌生人通过共同服务器向目标发送好友请求，先进行日常寒暄甚至长达数月的信任铺垫；随后某天突然声称自己不慎因欺诈或非法购买等原因“误举报”了受害者账号，并威胁称官方已发出警告、受害者账号与 IP 地址即将被封禁，常附上伪造的支持邮件截图以制造恐慌，继而要求受害者联系所谓的“Discord 官方支持代表”。
  3. **支线 C（企业级 BitB/BitM 套件引流）**：在 `Sneaky2FA` 与 `Bluekit` 等 PhaaS 套件支撑的企业级变体中，攻击者利用老旧或被攻陷的正常外观域名构造长达约 150 个随机字符的路径（如 `previewdoc[.]us`），并在文档阅读或单点登录场景中投递钓鱼链接。
  4. **支线 D（UAT-11795 疑似 ClickFix 与木马化安装包引流）**：Cisco Talos 指出，俄罗斯语系逐利威胁组织 `UAT-11795` 疑似利用 `ClickFix` 社工手法诱导受害者在本地执行命令，从而下载执行托管于 `zynaris[.]io` 的远程 HTA 脚本，或直接诱骗玩家下载木马化的 `FaceitInstaller_x64.exe`（以及 `MobaXterm_v26.1.exe`、`WebEx_Client.exe` 等工具安装包）。
* **真实诱骗原话 / 界面文案**：

> **【假 Navi 免费开箱页界面文案】**
> * `"Counter-Strike 2 team"` / `"PLAY LIKE NAVI"` / `"TRY YOUR LUCK AT ROULETTE"` / `"OPEN FREE CASE"`（《反恐精英2》战队 / 像 NAVI 一样玩 / 在轮盘试试运气 / 打开免费箱子）
> * 中文钓鱼站 `simplegive[.]cn` 页面文案：「像SIMPLE一样玩」、「打开免费箱子」（底部附 `cs.money × NAVI` 伪造联名标识）
>
> **【Discord“误举报”恐吓原话与转述】**
> * `"I accidentally reported you"`（我不小心举报了你）
> * **【原文转述话术】**：施害方谎称已因欺诈或违规购买误举报受害者账号，声称平台已发出警告且其账号与 IP 地址即将遭到封禁，同时附上伪造客服邮件截图并催促联系所谓“官方支持账号”。
>
> **【假 FACEIT 验证页转述话术】**
> * **【原文转述话术】**：页面首先推销“免费、可选的身份验证以共建可信社区”，随后宣称受害者的 CS2 账号存在问题，要求立即更新账户信息以自证并非作弊者或使用小号。

![阶段 1 实景（报告原图）：Silent Push 披露的英文假 Navi 轮盘抽奖钓鱼页 `caseneus.cfd`（含 `"PLAY LIKE NAVI"` 与 `"OPEN FREE CASE"` 按钮）](../../assets/report_screenshots/p2_cred/www-silentpush-com-a50bbe979d_a0cec06f.png)

![阶段 1 实景（报告原图）：Silent Push 披露的中文假 Navi 抽奖钓鱼页 `simplegive.cn`（「像SIMPLE一样玩」与「打开免费箱子」按钮，浏览器已标示 Dangerous）](../../assets/report_screenshots/p2_cred/www-silentpush-com-a50bbe979d_7cf6b400.png)

#### 阶段 2：模糊二维码逼迫回退账密、人机门控与载荷落地（诱导进入与下载）

* **行为序列与强迫交互**：
  1. **故意模糊二维码强制引导**：在假 FACEIT 验证页中，页面展示的 Steam 手机扫码登录二维码被攻击者刻意做模糊处理，导致玩家反复扫码无法识别；在多次失败后，受害者被迫放弃扫码，转而点击旁边显眼且看似更便捷的 `"Sign in through Steam"` 按钮。
  2. **人机验证与条件加载过滤分析器**：`Sneaky2FA` 访问 `previewdoc[.]us` 时先强制通过 `Cloudflare Turnstile` 人机校验，再跳转至伪装成 `Adobe Acrobat Reader` 的子域界面提示 `"Sign in with Microsoft"`；若未满足特定参数或检测到安全厂商 IP / VPN / 代理，页面会直接重定向至无害的 `wikibooks` 页面。`Bluekit` 则加载仿冒目标品牌或 Cloudflare 的自定义验证码，并在进入前通过 WebRTC STUN UDP 检测代理与真实出口 IP 是否一致、采集内存/CPU/分辨率等指纹以排除自动化扫描器。
  3. **木马化安装包释放（UAT-11795）**：ClickFix 诱导执行的远程 HTA 内嵌 VBScript，在用户临时目录落地批处理脚本，向 `zynaris[.]io` 拉取并运行封装了 `pythonw.exe` 与伪装为 `LICENSE.txt` 的恶意 Python 加载器的 NSIS 安装包（如 `FaceitInstaller_x64.exe`），并通过 Telegram 机器人 `8384531459` 回传执行成功通知。
* **真实诱骗原话 / 界面文案**：

> **【诱导回退账密与企业文档提示按钮】**
> * `"Sign in through Steam"`（通过 Steam 登录）
> * `"Sign in with Microsoft"`（使用 Microsoft 登录）

#### 阶段 3：BitB 伪弹窗、BitM 实时 DOM 流与假客服索取验证码（端内强迫交互与凭据输入）

* **行为序列与强迫交互**：
  1. **桌面端高仿 BitB 伪弹窗欺骗**：点击 `"Sign in through Steam"` 后，页面并不打开真实的独立浏览器窗口，而是在当前网页内部通过 HTML/CSS/JS 渲染出带有 Steam 徽标、账号密码输入框与可点击伪造 `steamcommunity.com` 地址栏的“浏览器窗口”。该伪弹窗专门针对桌面端大分辨率设计（未做移动端适配），表面看似与真实弹窗无异，但**无法最大化、最小化，也无法拖出父浏览器窗口边界**。受害者在伪框中输入用户名、密码及后续弹出的 `Steam Guard` 令牌后，数据直接提交至攻击者服务器。`Sneaky2FA` 与 `Raccoon0365` 亦采用类似机制，且 `Sneaky2FA` 会根据访客操作系统与浏览器（如 Windows/Edge 与 macOS/Safari）动态自适应窗口外观。
  2. **Bluekit BitM 实时 DOM 流式渲染**：与传统反向代理不同，`Bluekit` 在攻击者自己控制的远程浏览器中直接打开真实目标登录页（如 Microsoft），利用开源会话回放库 `rrweb` 通过 WebSocket 将实时 DOM 序列化流式传输至受害者浏览器进行原生交互渲染（图片/字体/样式表经代理 API 接口拉取），同时将受害者的键盘输入与鼠标操作回传至攻击者浏览器完成真实认证，操作员还可在管理后台面板实时旁观受害者操作视图。
  3. **Discord 假客服“验证”骗局**：在“误举报”支线中，受害者按指引联系假冒的 Discord 支持账号后，假客服以“核验身份/解除封禁”为由发起 `"verification"` 步骤，直接要求受害者交出邮箱收到的验证码或按其指令修改账号绑定信息。
* **真实诱骗原话 / 界面文案**：

> **【假客服与假弹窗诱导文案】**
> * `"verification"`（验证）
> * 伪弹窗地址栏欺骗展示文本：`"steamcommunity.com"`（假 FACEIT / 假 Navi 场景）；真实 Microsoft 登录域名（`Sneaky2FA` / `Bluekit` 场景）
> * **【原文转述话术】**：假冒 Discord 客服要求受害者提供发送至其邮箱的验证码，或指示其以“验证身份”为名自行修改账号安全设置。

#### 阶段 4：饰品骗转、账密与加密资产窃取及链式扩撒（窃密、盗刷与收割）

* **行为序列与强迫交互**：
  1. **Steam 账号与高价 CS2 饰品洗劫**：攻击者利用窃取的 Steam 凭据与 Steam Guard 令牌接管账号；Malwarebytes 指出，部分受害者还会被进一步欺骗，误以为需要通过将 CS2 饰品转移至“好友或备用账号”来“保护资产”，结果亲手把高价皮肤转入诈骗者控制账号；同时攻击者可盗用钱包余额、篡改 Steam API Key、窃取海量已购游戏库并将高价值账号挂至如 `playerauctions[.]com` 等平台转售，以及冒用受害者身份向好友列表群发诈骗链接。
  2. **Discord 账号接管与敲诈勒索**：一旦受害者交出验证码，攻击者立即重置密码将原号主永久锁出，继而以 `"remove"`（消除）虚构欺诈举报为条件勒索钱财；若受害者为内容创作者或服务器管理员，甚至会直接遭其敲诈要挟；同时滥用保存的支付信息、Nitro 订阅权限、出售高龄/稀有用户名账号，并借由被盗账号的信任关系向好友列表呈指数级扩散骗局。
  3. **企业会话劫持与设备端点深层收割**：`Bluekit` 因认证自始至终在攻击者侧同一浏览器完成，可规避传统 AitM 的浏览器指纹不一致检测及部分设备绑定会话凭据（`DBSC`）防护；而在 `UAT-11795` 感染链中，`Starland RAT` 与后续投放的 `CastleStealer` 系统性收割超过 40 种桌面及浏览器扩展加密钱包、Chromium/Firefox 浏览器凭据、Discord 与 Telegram 会话文件以及 Steam 账号凭据，并可进一步植入 `WLDR` 内存后门或 `Remcos RAT` 实现长期远控。
* **真实诱骗原话 / 界面文案**：

> **【假客服勒索与饰品诱导转述话术】**
> * `"remove"`（消除 / 撤销所谓欺诈举报）
> * **【原文转述话术】**：在部分变体中，攻击者要求受害者支付款项以“消除”虚构的欺诈举报记录；在假 FACEIT 场景中，部分受害者在账号被控后被诱导将高价饰品转移至所谓“好友或备用账号”以“保护物品”。

---

### 真实样本静态逆向与代码对抗特征

* **Web 端钓鱼套件反分析与指纹对抗**：
  * **Silent Push 观测指纹**：假 Navi 家族多个站点共用同一套 JavaScript 模板（Web Scanner 特征哈希 `body_analysis.SHV = "ece6e86b76285b0373fd5806c4"`）及固定 HTML 标题 `"Navi Roulette"`。
  * **Sneaky2FA 混淆与反调试**：利用空 HTML 标签（invisible tags）切分敏感界面文本、将背景与界面元素编码为图片规避关键字检索，并部署禁用浏览器开发者工具脚本及条件加载逻辑（不合规访客跳转 `wikibooks`）。
  * **Bluekit 对抗细节**：顶层 `html` 元素每次加载均应用随机化 CSS 滤镜（饱和度、色相、亮度、对比度）以破坏截图像素哈希识别；主 JS 脚本体积超 1MB 且定期轮换；通过 WebRTC 连接 UDP STUN 服务器比对代理出口与真实公网 IP。
* **UAT-11795 多阶段木马与代码特征（Cisco Talos 披露）**：
  * **HTA 持久化与语言特征**：远程 HTA 内 VBScript 含俄语开发者注释 `"Добавление команды в автозапуск для текущего пользователя"`，并通过注册表 `HKCU\Software\Microsoft\Windows\CurrentVersion\Run` 写入键名 `MyApp` 指向 `mshta.exe` 维持驻留。
  * **NSIS + Python 加载器**：安装包将字节码编译的 Python 加载器伪装为 `LICENSE.txt` 随 `pythonw.exe` 打包，内部填充大量随机算术与随机打印垃圾函数，核心仅用单字节异或密钥 `0xC6`（十进制 `198`）在内存中解密执行 `Starland RAT`。
  * **Starland RAT（Python）对抗与 C2 弹性机制**：通过 Python `ctypes` 动态绑定 `kernel32.dll`（`VirtualAllocEx`、`WriteProcessMemory`、`CreateRemoteThread`、`QueueUserAPC` 等）；启动前比对硬编码沙箱用户名（如 `WDAGUtilityAccount`）及主机名清单（Cuckoo、Any.Run、Joe Sandbox、Hybrid Analysis），并校验下载目录安装包的 `Zone.Identifier` 备用数据流；通过 PowerShell `New-ScheduledTask` 创建 `PythonLauncher-{3位随机字符}` 计划任务及启动目录 LNK 快捷方式，并尝试 `ShellExecuteW` (`runas`) 提权；采集桌面 PNG 截图（Base64 编码后删原图）及 40 余种加密钱包清单，使用 5 字节异或密钥 `"helo1"` 加 Base64 经 HTTP POST 注册至主 C2，若主 C2 失败则通过 `polygon-rpc[.]com` 调用 Polygon 智能合约 `0x6ae382ed2154cc84c6672e4e908cd2c69c1b35ba`（选择器 `0xc659f3b8`）并用密钥 `"$m7*rYpry3"` 解密备用域名；C2 返回 HTTP `403` 时触发自删除终止。
  * **WLDR C2 内存植入体与 Shellcode 加载器**：`WLDR` 绑定受害者 C 盘卷序列号衍生 HWID，使用硬编码口令 `"odg5t8mvssvh"` 配合服务端返回盐值通过 `PBKDF2-SHA256`（5,000 次迭代）及 `AES-256-CBC` + `HMAC-SHA256`（协议标签 `WSv1`）加密通信，互斥体为 `f2j398fj239d8j23dkkskskkkkkkkkk`，借助 10 线程 `RunspacePool` 实时流式回传输出；配套 x64/x32 shellcode 加载器通过导出表哈希解析 API，在内存中对 `amsi.dll`（`AmsiScanBuffer`）与 `ntdll.dll`（`EtwEventWrite`）实施字节覆盖以绕过检测，随后经 LZX 解压并通过反射式 PE 注入或 `.NET` `ICorRuntimeHost` 加载 `CastleStealer`（含俄语区排除与编译过期时间校验）及 `Remcos RAT`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Silent Push: Browser-in-the-Browser Attacks Target Counter-Strike 2 Players (2025-03-24)](https://www.silentpush.com/blog/browser-in-the-browser-attacks)
  * [Push Security: Analyzing the latest Sneaky2FA BITB phishing page (2025-11-18)](https://pushsecurity.com/blog/analyzing-the-latest-sneaky2fa-phishing-page)
  * [Bitdefender: Discord 'Accidentally Reported Your Steam Account' Scam Analysis (2026-02)](https://www.bitdefender.com/en-us/blog/hotforsecurity/discord-scam-accidentally-reported)
  * [Malwarebytes: Fake FACEIT verification pages with blurred QR codes steal Steam accounts (2026-06-12)](https://www.malwarebytes.com/blog/threat-intel/2026/06/fake-verification-pages-are-stealing-steam-accounts-from-players)
  * [Netcraft: Bluekit Phishing-as-a-Service BitM DOM Streaming Threat (2026-06)](https://www.netcraft.com/blog/bluekit-phishing-as-a-service-threat)
  * [Cisco Talos: UAT-11795 Deploys Starland RAT & CastleStealer via Fake FaceitInstaller (2026-07)](https://blog.talosintelligence.com/uat-11795-deploys-novel-starland-rat-and-bespoke-wldr-c2-implant-in-financially-motivated-campaign)
