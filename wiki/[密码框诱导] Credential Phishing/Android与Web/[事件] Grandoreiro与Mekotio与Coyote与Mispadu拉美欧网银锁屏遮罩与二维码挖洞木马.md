# [事件] Grandoreiro与Mekotio与Coyote与Mispadu拉美欧网银锁屏遮罩与二维码挖洞木马

* **攻击类型**：密码框诱导 / 桌面银行木马多家族协同集群（政务税务/罚单邮件钓鱼 + WhatsApp 蠕虫自传播 + 多阶段加载与白利用 + 锁屏遮罩/透明挖洞/假密码弹窗 + 远程会话接管）
* **活跃时间与地区**：2016 – 2025-12（`Grandoreiro` 自 2016/2017 年起活跃，2024-01 遭巴西联邦警察与 INTERPOL 联合打击后残余分支持续运作至 2025-06；`Astaroth`/`Mekotio`/`Ousaban`/`BBTok` 活跃于 2023-09 – 2024-09；`Coyote` 于 2024-02 披露；`Maverick` 于 2025-10 披露；`Water Saci` 于 2025-12 披露） · 覆盖巴西、墨西哥、阿根廷、智利、哥伦比亚、秘鲁、西班牙、葡萄牙等全球 45 个国家与地区 · 权威报告披露定量指标：
  * `Grandoreiro`：2023 年针对 40 国 900 家银行，2024 年扩展至全球 45 个国家与地区的 **1,700 家金融机构与 276 个加密货币钱包**；2024 年 1 月至 10 月 Kaspersky 拦截超 **150,000 次**感染企图、波及超 **30,000 名**用户；ESET 追踪 C2 日均活跃独立主机 **551 台**（日均新增 **114 台**），仅在西班牙已造成保守估计 **350 万欧元**欺诈获利（多起未遂企图潜在涉案金额超 **1.1 亿欧元**）。
  * `Astaroth`：针对 15 个拉美国家超 **300 家**金融机构。
  * `Mekotio / BBTok`（2024-08 遥测）：受攻击行业分布为制造业 **26%**、零售业 **18%**、科技业 **16%**、金融服务业 **8%**。
  * `Coyote`：针对至少 **61 个**巴西本地金融应用/网站，高达 **90%** 感染源自巴西。
  * `Maverick`：监控 **26 家**巴西银行、**6 家**加密货币交易所与 **1 个**支付平台；2025 年 10 月前 10 天内仅在巴西即拦截 **62,000 次**恶意 LNK 感染尝试。
* **涉事软件与样本**：
  * **涉事家族集群**：`Grandoreiro`、`Mekotio`、`Astaroth`（又名 `Guildma`）、`Ousaban`、`BBTok`、`Coyote`、`Maverick`（复用 Coyote 代码并重构代理架构）、`Water Saci`（延续 `Casbaneiro`/`Metamorfo` 谱系）。
  * **伪装主体与滥用平台**：仿冒阿根廷税务机构 `AFIP`/`ARCA`（伪造邮箱 `serviciosarca@sfip.com`）、墨西哥电子税务发票 `CFDI`（SAT）、西班牙电信 `Movistar`、Adobe Reader 更新提示、商业账单与交警超速罚单；滥用 `Google Cloud Run`（`*.run[.]app`）、`Google Cloud Storage`（`storage[.]googleapis[.]com`）、`Ngrok`（`1[.]tcp[.]sa[.]ngrok[.]io:26885`）、`No-IP DDNS`（`freedynamicdns.org`、`zapto.org`）、`Squirrel` 安装器、`AutoIt3.exe`、`AutoHotKey.exe`、`MSBuild.exe`、`obs-browser-page.exe`（侧载 `libcef.dll`）、`WPPConnect` / `WA-JS`（劫持 `web.whatsapp[.]com`）、`terra.com.br` IMAP 邮箱，以及伪装 `ASUS` 驱动（`"ASUSTEK DRIVER ASSISTANTE"` 签名）与 `AMD` 驱动 `ATISSDDRIVER.EXE`（`"Advice informations"` 签名）。
  * **C2 与分发域名/IP**：
    * `Grandoreiro`：DGA 每日生成域名解析至 Azure/AWS/OVH/VDSina 等云网关 IP（如 `20.237.166[.]161`、`20.120.249[.]43`、`52.161.154[.]239`、`167.114.138[.]249`、`18.215.238[.]53`、`77.246.96[.]204` 等），分发 ZIP 示例 `JYN178047BRFJ-89S459#xbdk765209999302.zip`。
    * `Astaroth / Mekotio / Ousaban`：`arr-wd3463btrq-uc[.]a[.]run[.]app`、`portu-wd3463btrq-uc[.]a[.]run[.]app`、`factalia-ofh2cutija-uc[.]a[.]run[.]app`、`storage[.]googleapis[.]com/alele/FAT.1705617082.zip`、`storage[.]googleapis[.]com/alele/Fat.184949849.zip`、`w3iuwl[.]nextmax[.]my[.]id/?5/`、`wae4w[.]mariomanagement[.]biz[.]id`（IP `34[.]135[.]1[.]100`）、`1[.]tcp[.]sa[.]ngrok[.]io`。
    * `Coyote`：`atendesolucao[.]com`、`servicoasso[.]com`、`dowfinanceiro[.]com`、`centralsolucao[.]com`、`traktinves[.]com`、`diadaacaodegraca[.]com`、`segurancasys[.]com`。
    * `Maverick`：`sorvetenopote[.]com`（`77.111.101.169`，API 入口 `/api/v1/`）、`casadecampoamazonas[.]com`（`181.41.201.184:443`）。
    * `Water Saci`：`serverseistemasatu[.]com/data.php?recebe`（`User-Agent: DelphiApp`）。
  * **代表性样本哈希（SHA-256 / SHA-1 / MD5）**：
    * `Mekotio`（Talos）：`4fa9e718fca1fa299beab1b5fea500a0e63385b5fe6d4eb1b1001f2abd97a828`（MSI ZIP）、`ed9f268ba7acdcbaeedd40a5c538c6a2637fd41a546363ed7587a6c2e5cdf02b`（MSI）、`b8afd6640de8feed1774e8db3d428c0f1bca023324bb7de9a5eb99db2ea84e26`（MSI）、`b45d8630d54c8d39e3554e0c5a71003d818617e07953520a8638f0935f04dc85`（`Binary.tnqqhgm.dll`）、`6e1434e0f8cd402f8acb0aade942c86d6b62cd6aa3927053f25fdf57ed384b47`（`Binary.sknwvly.dll`）。
    * `Astaroth / Ousaban`（Talos）：`8d912a99076f0bdc4fcd6e76c51a1d598339c1502086a4381f5ef67520a0ddf2`（MSI ZIP）、`094e722972e6e4d2858dd2447d30c7025e7446f4ca60a7dc5a711f906ab5b1a0`（MSI）、`d972675774f28e7f5ad206f420470925c4fdbca681816a19aa91a6d054b8f55a`（`CustomAction.idt`）、`5c4a89c81be51e9e048cf3624d4a44fd4355cf6bf56a3c10217d3d3037410b55`（AutoIt 嵌入加载器）、`05ef393f6e6d3f8e1ba15eec63a1c2121744400d322a03c9c8e26c1ed58cb6a7`（`sdk.log`）、`7c7dc2065e295eb7ec60d1f8f552e455468e19e731ad20005833d71fa1371f50`（Ousaban 载荷）。
    * `Grandoreiro`：ESET SHA-1 `FB32344292AB36080F2D040294F17D39F8B4F3A8` / `08C7453BD36DE1B9E0D921D45AEF6D393659FDF5`（MSI）、`A99A72D323AB5911ADA7762FBC725665AE01FDF9`（`pcre.dll`）、`4CDF7883C8A0A83EB381E935CD95A288505AA8B8`（`iconv.dll`）；Kaspersky MD5 `f0243296c6988a3bce24f95035ab4885`、`dd2ea25752751c8fb44da2b23daf24a4`、`555856076fad10b2c0c155161fb9384b`、`49355fd0d152862e9c8e3ca3bbc55eb0`、`43eec7f0fecf58c71a9446f56def0240`、`150de04cb34fdc5fd131e342fe4df638`、`b979d79be32d99824ee31a43deccdb18`。
    * `Coyote`（MD5）：`03eacccb664d517772a33255dff96020`、`071b6efd6d3ace1ad23ee0d6d3eead76`、`276f14d432601003b6bf0caa8cd82fec`、`5134e6925ff1397fdda0f3b48afec87b`、`bf9c9cc94056bcdae6e579e724e8dbbd`。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（政务税务/罚单邮件钓鱼与 WhatsApp 熟人会话投递）

* **行为序列与强迫交互**：
  1. **电子邮件与恶广引流线（Grandoreiro / Mekotio / Astaroth / BBTok）**：
     * **税务与电子发票主题**：向阿根廷、墨西哥、西班牙等国受害者发送西班牙语或意大利语钓鱼邮件，冒充阿根廷税务机关（`AFIP`/`ARCA`，伪造发件域 `serviciosarca@sfip.com`）声称存在未缴罚款，或冒充墨西哥税务局 `SAT` 发送 `CFDI`（互联网数字税务凭证）通知；邮件中嵌入恶意超链接（如 `"Ver Documento Fiscal"`）或附带模糊 PDF（中间仅露出一处可点击按钮 `"Visualizar Documento"`），部分活动亦配合 Google Ads 恶意广告导流。
     * **商业交易与交通/司法传票主题**：Trend Micro 2024 年 9 月报告显示，Mekotio 与 BBTok 利用商业往来账单、交通超速罚单与刑事诉讼通知制造紧迫感，通过内嵌链接或 PDF/ZIP/ISO 附件诱导受害者点击下载。
     * **云服务中继投递**：Astaroth 与 Mekotio 自 2023 年 9 月起大量滥用 `Google Cloud Run`（`*.run[.]app`）作为跳转入口，直接下发 MSI 或以 `302` 重定向至同一 Google Cloud Storage 存储桶（`storage[.]googleapis[.]com/alele/...`）下载携带恶意 MSI 的 ZIP 压缩包。
  2. **WhatsApp 即时通讯蠕虫引流线（Maverick / Water Saci）**：
     * 受害者通过 WhatsApp 收到来自受感染熟人联系人发送的银行账单或业务文档消息，附带规避 WhatsApp 文件类型拦截的 `.zip` 压缩包（内含恶意 `.lnk` 快捷方式），或者声称需打开的 PDF 诱饵（配合模糊图片诱导更新 Adobe Reader），甚至直接从 `web.whatsapp[.]com` 下发 `A-{random}.hta` 脚本文件。
     * 为确保受害者在目标桌面环境（Windows）而非移动端打开载荷，消息正文专门叮嘱“仅限在电脑端查看”，并提前铺垫浏览器安全警告应对话术，指导用户在 Chrome 弹出危险文件拦截时点击“保留文件”。
* **真实诱骗原话 / 界面文案**：

> **【Grandoreiro 早期 PDF 附件诱导按钮与 AFIP 假税务邮件链接文案】**
> * `"Visualizar Documento"`（西班牙语：查看文档）
> * `"Ver Documento Fiscal"`（西班牙语：查看税务文件，2025-06 仿冒 AFIP/ARCA 邮件正文按钮）
>
> **【Maverick WhatsApp 钓鱼消息诱导原话（Kaspersky 英文转译文本）】**
> * `"Visualization allowed only in computers. In case you're using the Chrome browser, choose \"keep file\" because it's a zipped file"`（仅限在电脑上查看。如果您正在使用 Chrome 浏览器，由于这是一个压缩文件，请选择“保留文件”。）
>
> **【原文转述话术（Mekotio / BBTok / Water Saci 诱饵主题）】**
> * Mekotio 与 BBTok 邮件伪装成企业商业往来单据、执法部门发出的超速交通罚单（需联系执法机关结清罚款）或针对受害者的刑事投诉通知；Water Saci 的 WhatsApp 诱饵则通过模糊文档缩略图诱导用户“点击或更新 Adobe Reader 以正确查看 PDF 文档”。

![阶段 1 实景（报告原图）：ESET 遥测统计的 Grandoreiro 重点打击国家与地区热力分布图](../../assets/report_screenshots/p2_cred/www-welivesecurity-com-c25b237a4c_d82843d9.png)

#### 阶段 2：诱导下载、地理围栏过滤与多阶段隐蔽驻留

* **行为序列与强迫交互**：
  1. **IP 地理围栏、人机过滤与系统语言校验**：
     * 云端与下载器校验：Astaroth/Mekotio 的 Google Cloud Run 落地页使用 `geoplugin` 检测代理与爬虫，美国 IP 访问时重定向至 `google.com/?hl=US`、Outlook、Wikipedia 或 X，仅巴西等目标国 IP 返回恶意载荷；`Mekotio` 通过 `ipinfo` 判断地理位置（2024-09 新变体移除了硬编码国家比对以扩大攻击面）；`Grandoreiro` 通过 `http://ip-api.com/json` 检验地理归属并跳过英语系统语言，2024 年起还在下载器执行主载荷前加入反沙箱 CAPTCHA 关卡，且排查 80 余种分析/调试进程及沙箱主机名（如 `WIN-VUA6POUV5UP`、`JOHN-PC`）。
     * 本地强区域校验：`Maverick` 检查系统时区（UTC-5 至 UTC-2）、区域语言（`pt-BR`）、国家代码（`BR`/`BRA`）及短日期格式（`dd/MM/yyyy`）；`Water Saci` 校验 Windows 系统语言代码是否为 `0416`（葡萄牙语-巴西），否则直接弹出错误提示退出。
  2. **多态加载链与静默潜伏**：
     * `Grandoreiro`：经 MSI/VBS 下载器释放 DLL 或可执行文件（早期伪装 ASUS/AMD 驱动并填充约 376 MB 大尺寸 BMP 图像至 390–414 MB 绕过沙箱，2023 Q3 起取消膨胀改用合法签名程序 DLL 侧载）。
     * `Astaroth` & `Ousaban`：MSI 内 `CustomAction.idt` 解码 JScript 后调用 `bitsadmin.exe` 下载 `AutoIt3.exe`、编译脚本与 XOR `0x2A` 编码载荷（同步释放 `Ousaban`），由加载器拉起 `regsvcs.exe` 注入内存，并在启动项植入 `.lnk` 持久化。
     * `Mekotio` & `BBTok`：`Mekotio` 通过 MSI 提取 CAB 内 `libeay32.dll`/`ssleay32.dll` 并将 VMProtect 加壳的 Delphi DLL 持久化，或由混淆 `.bat` 调用 PowerShell 下载 `AutoHotKey.exe`、AHK 脚本与 DLL；`BBTok` 通过 ISO 内伪装成 PDF 的 `.lnk` 启动 `MSBuild.exe` 加载恶意 XML，进而由 `rundll32.exe` 加载 `Brammy.dll`/`Trammy.dll`。
     * `Coyote` & `Maverick`：`Coyote` 滥用 Squirrel 更新包启动 Electron `preload.js`，将文件复制至 `Videos\captures` 后通过签名 `obs-browser-page.exe` 侧载 `libcef.dll`，再经 Nim 加载器将 .NET 载荷在 CLR 内存中执行（写入 `HKCU\Environment\UserInitMprLogonScript`）；`Maverick` 则经 `.lnk` 调用 PowerShell 全内存加载，使用固定 `User-Agent` 与 HMAC-SHA256 签名请求头从 `sorvetenopote[.]com/api/v1/` 获取 Donut 加密 shellcode，分叉部署 `MaverickBanker`（写入启动目录 `HealthApp-<GUID>.bat`）与 WhatsApp 感染模块。
     * `Water Saci`：`.hta` 内双层混淆 VBScript 生成 `C:\temp\instalar.bat` 下载 MSI 与 Python 自动化组件；MSI 通过 `run.vbs` 拉起 `DaXGkoD7.exe`（AutoIt 解释器）执行 `Ons7rxGC.log`，以自定义类 RC4 流密码解密并通过 `RtlDecompressFragment`（LZNT1）解压 `ucJDpQ.tda`/`fKmkzW.dmp`，镂空注入 `svchost.exe` 并持续轮询该 `svchost.exe` PID，一旦被杀即在下次打开网银窗口时重新注入。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段针对受害者的额外话术（`Water Saci` 在非巴西语言环境下退出时会显示包含检测到的系统语言的错误框，具体原文字符串未公布）。

#### 阶段 3：端内强迫交互（前台网银监控、全屏锁屏遮罩与伪造密码弹窗）

* **行为序列与强迫交互**：
  1. **前台网银窗口与安全控件侦测（静默等待触发）**：
     * 上述木马在受害者未访问目标金融机构前保持静默，持续枚举前台浏览器窗口标题（覆盖 Chrome、Edge、Firefox、Brave、IE、Opera 及银行专属浏览器如 `NavegadorExclusivoBradesco.exe`）。
     * `Water Saci` 还会主动扫描巴西银行强制安装的反欺诈安全插件目录（`C:\Program Files (x86)\scpbrad`、`C:\Program Files\Warsaw`、`C:\Program Files\Topaz OFD`、`C:\Sicoobnet`、`AppData\Local\Aplicativo Itau`）并拷贝读取 Chrome 历史数据库以精准识别受害者常用银行；`Grandoreiro`、`Astaroth` 与 `Water Saci` 均扩展监控 Binance、OKX、Coinbase、Bybit、MetaMask、Ledger Live 等国际及本地加密货币交易所与钱包窗口。
  2. **强迫进程重置与全屏锁屏遮罩 / 伪造认证界面交互**：
     * **强行终止浏览器重置会话（Water Saci）**：在窃密动作前强制结束 `chrome.exe`、`firefox.exe`、`msedge.exe`、`NavegadorExclusivoBradesco.exe` 与 `Opera.exe`，迫使受害者重新打开银行页面以便在受控环境下拦截认证。
     * **全屏假系统更新与银行首页锁屏遮罩**：
       * `Coyote` 接收 C2 指令（指令字符串长度 `27`）后立即弹出全屏遮罩锁死屏幕，展示 `"Working on updates…"` 假系统更新画面拖延受害者，并通过指令 `14`/`18` 弹出高仿银行应用覆盖层窗口索取银行卡密码与网银凭据。
       * `Maverick` 先开启高 DPI 缩放自适应确保界面不失真，随后通过 `GENERATEWINDOWLOCKED` 以对应银行首页画面全屏锁死屏幕，并以 `GENERATEWINDOWREQUEST` 弹出高仿银行凭据输入窗口套取账号口令，配合 `KILLPROCESS`/`MINIMIZEHANDLE`/`CLOSEHANDLE` 压制受害者切出操作。
       * `Water Saci` 内置 `<|CE_ASSI|>`、`<|CE_TRANS|>`、`<|CB_SEN|>`、`<|CB_UPDATE|>`、`<|PedidoSenhas|>` 等指令生成伪造银行界面索取密码与交易数据，可通过 `<|NOSenha|>` 提示密码错误迫使受害者重复输入，调用 `<|HOLE|>` / `<|HOLENOFF|>` 管理屏幕遮罩区域/挖洞交互，并用 `<|BLOQUEARMOUSE|>` 锁定受害者物理鼠标操作。
       * `Grandoreiro` 支持锁屏、弹出定制虚假窗口采集 OTP 一次性口令/交易密码/短信令牌（`GUI Input Capture`），自 2024 年 7 月起还会在交互期间录制受害者 5 秒鼠标平均移动速度以复现人类操作特征，绕过基于行为生物识别与机器学习的银行反欺诈系统；`Astaroth` 则针对拉美银行广泛部署的虚拟安全键盘，在受害者每次点击鼠标时围绕指针区域截取图像并经 Zlib 压缩保存。
* **真实诱骗原话 / 界面文案**：

> **【Coyote 全屏锁屏遮罩原话】**
> * `"Working on updates…"`（正在进行更新……）
>
> **【Grandoreiro 行为反欺诈绕过（鼠标速度采集）提示字符串】**
> * `"GRAVAR_POR_5S_VELOCIDADE_MOUSE_CLIENTE_MEDIA"`（葡萄牙语：录制 5 秒客户端平均鼠标速度）
> * `"Medição iniciada, aguarde 5 segundos!"`（葡萄牙语：测量已开始，请等待 5 秒！）
>
> **【原文转述话术（Grandoreiro / Coyote / Maverick / Water Saci 伪造银行遮罩弹窗）】**
> * 遮罩弹窗伪装为受害者当前访问银行的官方安全校验或登录/首页界面，向受害者索要 OTP 一次性验证码、交易密码、银行卡密码或短信动态令牌；若输入不符或需二次套取，Water Saci 可下发 `<|NOSenha|>` 指令展示密码错误提示要求重新输入。

#### 阶段 4：窃密盗刷、钱骡变现与 WhatsApp 蠕虫横向扩散

* **行为序列与强迫交互**：
  1. **远程实时操作与资金洗钱**：
     * 一旦触发网银会话，攻击者通过后端操作台（如 `Grandoreiro` 基于 `RealThinClient SDK` 的 Delphi `Operator` / `PIXLOGGER` 控制台，经 `Cloud VPS` 网关中继隐藏真实 IP；`Coyote`/`Maverick` 通过自带加密 X.509 证书的双向 SSL/WatsonTCP 隧道）在锁屏遮罩掩护下，直接向受害者本机注入鼠标点击与键盘输入、窃取 Chrome 凭据与 Outlook 邮件，或替受害者完成大额转账。
     * `Grandoreiro` 另集成加密货币剪贴板劫持器，自动将受害者复制的钱包地址替换为攻击者地址；获利后操作员在 Telegram 频道以每日 200 至 500 美元雇佣本地钱骡（Money Mules）通过转账应用接收资金、购买加密货币或礼品卡，甚至直接前往 ATM 取现。
  2. **WhatsApp Web 蠕虫级自动化横向扩散（Maverick / Water Saci）**：
     * `Maverick` 的 `ZAP` 模块调用开源 `WPPConnect` 与 `Selenium` 定位受害者浏览器中的 WhatsApp Web 会话，自动提取联系人列表并群发恶意压缩包。
     * `Water Saci` 由 `instalar.bat` 下载完整 `Python 3.12.7`、`get-pip.py` 与 `chromedriver.exe`，将早期的 PowerShell 传播脚本 `tadeu.ps1` 升级为疑似借助 LLM 辅助跨语言转换的面向对象 Python 脚本 `whatsz.py`（支持 Chrome、Edge 与 Firefox），向 WhatsApp Web 注入 `WA-JS` 库过滤 `@lid` 联系人并开启高速并发群发，持续向受害者的所有熟人联系人投递恶意附件；`Grandoreiro` 亦可直接滥用本机 Outlook 对外群发垃圾钓鱼邮件。
* **真实诱骗原话 / 界面文案**：

> **【Grandoreiro 后台 Telegram 招募钱骡原话指标（非受害者端）】**
> * 在 Telegram 频道以每天 `$200` 至 `$500 USD` 的报酬招募本地钱骡账户用于接收与转移被盗银行资金（原始报告提供截图证据）。

---

### 真实样本静态逆向与代码对抗特征

* **`Grandoreiro` DGA、CTS 加密与网络协议特征**：
  * **3 套 DGA 与容灾域名**：内置 `dga_id` 配置表（ESET 共提取 105 个 `dga_id`，其中最大集群涵盖 62 个配置、占 93.6% C2 与 94% 受害者），包含 12 行 × 35 个 `|` 分隔字段，以 4 字节密钥对当日日期 XOR 后拼接 `dga_id` 并以自定义 Base64 字母表编码（2022-09 起改用硬编码前缀替代 Base64），注册于 `freedynamicdns.org` / `zapto.org`，并内置 Failsafe 备用域名推导逻辑。
  * **多层级字符串加密升级**：由 2022–2023 年短 Magic Key XOR 演化为 2024 年“字符替换 + 140,759 字节长表 XOR/条件减法 + Base64 + AES-256”，最新样本进一步采用无填充 **AES-CTS（Ciphertext Stealing，密文窃取模式）**规避 PKCS#7 特征识别。
  * **C2 协议与 `login_string`**：基于已开源停更的 Delphi `RealThinClient (RTC) Portal`，采用三元组握手（密钥、密钥长度、唯一 `login_string`），内置双向自定义流密码且要求受害端每秒至少心跳请求一次。
* **`Coyote` & `Maverick` 混淆与命令分发特征**：
  * `Coyote` 以 Nim 编译内存加载器运行 .NET 载荷，字符串采用随机密钥 AES 加密（解码后前 16 字节为 IV）；C2 指令不按内容关键词而按**第一个随机字符串参数的长度**区分（如 `12` 截图、`14` 银行覆盖层、`18` 全屏覆盖层、`27` `"Working on updates…"` 锁屏、`31` 键盘记录、`32` 移动鼠标）。
  * `Maverick` 初阶段 .NET 加载器使用控制流平坦化（Control Flow Flattening）与大向量间接函数调用；下载二阶段 Donut shellcode 时在 `X-Request-Headers` 携带 `Base64(HMAC256(Key))`（使用密钥 `MaverickZapBot2025SecretKey12345` 对 `<resource>|<timestamp>|MaverickBot` 签名），无合法请求头直接返回 HTTP 401；Donut shellcode 末 4 字节（`int32`）记录尾部 XOR 密钥长度；银行目标清单经 Gzip 压缩与 AES-256 加密（前 16 字节 IV、后 32 字节 Key、偏移 48 为密文）。
* **`Water Saci` 加密解密、过程镂空与 IMAP 备用 C2 特征**：
  * 载荷解密采用固定参数类 RC4 流密码（`seed=1000`、`multiplier=3333`、`increment=3434`）后调用 `RtlDecompressFragment`（LZNT1）解压出 PE，优先以 `ucJDpQ.tda` 作为中间加载器镂空注入 `svchost.exe`（含备用分配基址回退），若缺失则由 AutoIt 直接内存加载 `fKmkzW.dmp`。
  * 恶意本体通过查询 `HKLM\SYSTEM\CurrentControlSet\Services\` 中的 `VGAuthService`、`vm3dservice`、`VMTools`、`vmvss` 检测虚拟机并触发自定义异常 `EEDFADE`（`RaiseException`）退出；通过 `terra.com.br` 邮箱 IMAP 检索标题为 `"meu"` 邮件中的 `"IP:"` 行获取动态 C2；控制指令沿用 `<||>` 分隔符（`TForm1_Timer4Timer` 定时器匹配银行窗口）。
  * AI 辅助开发痕迹：`whatsz.py` 源码注释包含 `"WhatsApp Automation Script – Versao Python Convertido de PowerShell para Python Suporte para Chrome, Edge e Firefox"` 及彩色 Emoji 控制台输出，`Maverick` 证书解密模块亦被 Kaspersky 识别存在 AI 生成代码特征。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ESET Research: Global Operation Disrupting Grandoreiro Banking Trojan & Technical Analysis (2024-01)](https://www.welivesecurity.com/en/eset-research/eset-takes-part-global-operation-disrupt-grandoreiro-banking-trojan)
  * [Kaspersky Securelist: Coyote — Multi-Stage Banking Trojan Abusing Squirrel & Nim (2024-02)](https://securelist.com/coyote-multi-stage-banking-trojan/111846)
  * [Cisco Talos: Mekotio & Astaroth Abusing Google Cloud Run & Mexican CFDI TimbreStealer/Mispadu (2024-02)](https://blog.talosintelligence.com/google-cloud-run-abuse)
  * [Trend Micro: Mekotio Expands Targets via Traffic Fine & Lawsuit Lures (2024-09)](https://www.trendmicro.com/en_us/research/24/i/banking-trojans-mekotio-looks-to-expand-targets--bbtok-abuses-ut.html)
  * [Kaspersky Securelist: Grandoreiro Banking Trojan Returns with Mouse-Speed Cloning & QR Hole-Punching (2024-10)](https://securelist.com/grandoreiro-banking-trojan/114257)
  * [ESET Welivesecurity: Fake AFIP Tax Fine Emails Distributing Grandoreiro (2025-06)](https://www.welivesecurity.com/es/estafas-enganos/correos-falsos-suplantan-afip-troyano-bancario-grandoreiro)
  * [Kaspersky Securelist: Maverick / Coyote Banker Distributing via WhatsApp with Transparent QR Overlays (2025-10)](https://securelist.com/maverick-banker-distributing-via-whatsapp/117715)
  * [Trend Micro: Water Saci Self-Propagating WhatsApp Banking Campaign Analysis (2025-12)](https://www.trendmicro.com/en/research/25/l/water-saci.html)
