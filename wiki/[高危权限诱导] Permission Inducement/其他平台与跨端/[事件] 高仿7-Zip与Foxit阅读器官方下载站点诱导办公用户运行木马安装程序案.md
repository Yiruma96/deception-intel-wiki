# [事件] 高仿7-Zip与Foxit阅读器官方下载站点诱导办公用户运行木马安装程序案

* **攻击类型**：高危权限诱导 / 高仿官方软件下载站投毒与下载链接悬停劫持（木马化安装包 UAC 提权驻留住宅代理木马 + 欺骗性下载器推广；核心战术为品牌仿冒投递与系统级持久化）
* **活跃时间与地区**：2026年2月（Malwarebytes 披露高仿 `7zip[.]com` 住宅代理木马活动）至 2026年8月（Malwarebytes 披露覆盖 41 个伪装站点的欺骗性下载网络） · 全球范围（面向 Windows 办公、装机及游戏用户）；共识别 **41 个** `.ru` 欺骗下载站点及多条跨软件品牌的住宅代理木马分发链
* **涉事软件与样本**：
  * **高仿 7-Zip 住宅代理木马案（2026年2月）**：仿冒开源压缩工具 7-Zip（正版 `7-zip.org`，钓鱼域名 `7zip[.]com`，独立更新源 `update.7zip[.]com/version/win-service/1.0.0.2/Uphero.exe.zip`）；安装包使用已吊销的 `Jozeal Network Technology Co., Limited` Authenticode 签名；家族关联 `upStage Proxy` 住宅代理木马（Microsoft Defender 检出 `Trojan:Win32/Malgent!MSR`；同源伪装还见 `upHola.exe`、`upTiktok`、`upWhatsapp`、`upWire`）；落地文件位于 `C:\Windows\SysWOW64\hero\`（`Uphero.exe` / `hero.exe` / `hero.dll`），互斥体 `Global\3a886eb8-fe40-4d0a-b78b-9e0bcb683fb7`；C2 基础设施含 13 个 `hero`/`smshero` 系及仿冒域名（如 `soc.hero-sms[.]co`、`neo.herosms[.]co`、`flux.smshero[.]co`、`nova.smshero[.]ai`、`svc.ha-teams.office[.]com`、`iplogger[.]org` 等，解析至 Cloudflare IP `104.21.57.71` / `172.67.160.241`）；SHA-256：`e7291095de78484039fdc82106d191bf41b7469811c4e31b4228227911d25027`（`Uphero.exe`）、`b7a7013b951c3cea178ece3363e3dd06626b9b98ee27ebfd7c161d0bbcfbd894`（`hero.exe`）、`3544ffefb2a38bf4faf6181aa4374f4c186d3c2a7b9b059244b65dce8d5688d9`（`hero.dll`）。
  * **41 站高仿下载网络案（2026年8月）**：仿冒 7-Zip（`get7zip[.]ru`）、Foxit PDF（`foxitpdf[.]ru`）、VLC（`vlcmp[.]ru`）、Paint.NET（`paintdotnet[.]ru`）、Total Commander（`tcommander[.]ru`）、VMware（`getvmware[.]ru`）、Avast（`getavast[.]ru`）、Acronis（`acronisportal[.]ru`）、Recuva（`getrecuva[.]ru`）及 Fallout/Far Cry/Half-Life/Counter-Strike/GTA VI 等共 41 个 `.ru` 伪装站点；经联盟重定向域名（`r.byteengineering[.]net`、`apis.downloadstud[.]io`、`downloadstudio[.]net`、`dstudio[.]app`、`getdownloadstudio[.]net`）统一导向约 73 MB 的 `Download Studio` 安装包 `DS-Setup.exe`（由 `Grand Media, TOV` 有效签名，SHA-256：`9a3f6e69c12cb814c45862219ecb17e9ab7744877c9da1c49f3ea046437f8fca`）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高仿软件/游戏下载站引流与悬停链接欺骗

* **行为序列与强迫交互**：
  1. **案例 A（假 7-Zip 官网与教程误导）**：一名装机用户在 Reddit `r/pcmasterrace` 披露，其跟随 YouTube 新机组装教程指引访问了拼写极似官网的高仿站 `7zip[.]com`（误以为是官方 `7-zip.org`），在毫无防备的情况下下载了木马化安装程序。
  2. **案例 B（41 站矩阵悬停欺骗）**：攻击者批量运营 41 个高仿日常办公软件（7-Zip、Foxit PDF、VLC 等）与热门游戏（含尚未公布 PC 版的 GTA VI）下载站点，页面精准照搬真实软件版本号（如当时最新的 VLC 3.0.23）与官方开发者资料，甚至在下载按钮 `href` 中嵌入真实的 Steam Store 或 VideoLAN 官方下载地址；当用户按安全习惯将鼠标悬停在按钮上核验链接时，浏览器状态栏会显示完全合法的官方 URL。
* **真实诱骗原话 / 界面文案**：

> **【41 站欺骗性下载页典型按钮与标题文案】**
> * 通用下载诱导按钮：`"Download for Windows"`（Windows 版下载）/ `"Download for PC"`（PC 版下载）/ `"Download VLC"`（下载 VLC）
> * 同矩阵站点页面标语示例：`"FALLOUT: FIND YOUR GAME"`（辐射：找到你的游戏）、`"FAR CRY: CHOOSE YOUR TERRITORY"`（孤岛惊魂：选择你的领地）、`"HALF-LIFE. THE EXPERIMENT BEGINS."`（半条命：实验开始）
>
> **【原文转述话术】**
> * 高仿 VLC 下载页特意展示准确的版本号与 VideoLAN 官方来源说明，甚至主动建议用户在运行前右键查验安装包的数字签名以打消顾虑；点击后页面再引导用户按照分步说明先安装 `Download Studio`。

![阶段 1 实景（报告原图）：41 站欺骗下载矩阵代表站点 fallout24.ru，以精致官方指南与版本对比样式诱导点击](../../assets/report_screenshots/p1_perm/www-malwarebytes-com-07edbfcb5b_28828fe2.png)

![阶段 1 实景（报告原图）：同矩阵代表站点 farcryplay.ru，突出“Download for Windows”主按钮实施点击重定向](../../assets/report_screenshots/p1_perm/www-malwarebytes-com-07edbfcb5b_a99ee6e6.png)

![阶段 1 实景（报告原图）：同矩阵代表站点 halflife-play.ru，以逼真官方风格与“Download for PC”入口诱骗下载](../../assets/report_screenshots/p1_perm/www-malwarebytes-com-07edbfcb5b_ec6db1d2.png)

#### 阶段 2：点击事件劫持与合法/吊销签名安装包投递

* **行为序列与强迫交互**：
  1. 在 41 站矩阵中，用户一旦点击显示真实官方地址的下载按钮，页面 JavaScript 立即拦截并取消默认导航，将访问者通过联盟追踪域名重定向至 `Download Studio` 的 `DS-Setup.exe` 下载流程。
  2. 两个系列活动均利用代码签名机制削弱受害者及系统防线：`7zip[.]com` 分发的木马安装程序使用曾有效但现已吊销的商业签名（`Jozeal Network Technology Co., Limited`）；`DS-Setup.exe` 则持有可通过 Windows 校验的有效签名（`Grand Media, TOV`），使按页面指引检查“数字签名”的用户误以为文件安全可靠。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：运行木马化安装程序并获取管理员特权

* **行为序列与强迫交互**：
  1. **案例 A（7-Zip 木马化安装）**：上述 Reddit 用户在笔记本电脑运行该安装包，又通过 U 盘复制到新装台式机执行（期间仅因 32/64 位报错而改用系统自带解压工具，未察觉已中招）。安装程序获准运行后，一边释放可正常使用的修改版 `7zfm.exe` 麻痹用户，一边利用提权会话将恶意组件静默写入受保护的系统目录 `C:\Windows\SysWOW64\hero\`。
  2. **案例 B（Download Studio 替换安装）**：运行 `DS-Setup.exe` 后，程序并非安装用户原本寻找的 Foxit/7-Zip/VLC，而是部署自身的 BT 下载客户端界面、注册磁力链与种子文件关联，并默认启用后台自动更新服务。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：系统级持久驻留、住宅代理变现与供应链更新风险

* **行为序列与强迫交互**：
  1. **住宅代理木马变现（案例 A）**：`Uphero.exe` 与 Go 语言编写的 `hero.exe` 注册为以 `SYSTEM` 最高权限开机自启的 Windows 系统服务，并自动修改系统防火墙规则放行自身入站与出站通信；随后收集主机硬件、内存、CPU 与网络配置并经加密通道连接轮换 C2 域名，在非标准端口建立代理连接，将受害者家用或办公电脑静默转化为供黑产售卖流量的住宅代理节点（直至近两周后才被安全软件检出）。
  2. **自动更新潜在投毒面（案例 B）**：Malwarebytes 指出本次样本本身未检出恶意代码，但指出 Avast 曾于 2020 年披露 `Download Studio`（同关联 `Grand Media, TOV`）的自动更新机制曾被滥用于后台静默分发伪装 Malwarebytes 的后门 `FakeMBAM` 及加密货币挖矿载荷，因此经欺骗性下载强制开启自动更新会带来持续的供应链安全隐患。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **前端点击劫持与“真链接”视觉伪装**：41 个欺骗性下载站点通过在静态 HTML 锚点中写入真实官方 URL、再由事件监听脚本在点击瞬间取消原生跳转并转向第三方分发地址，精准绕过了用户“悬停检查 URL”的传统防骗习惯；同时利用合法商业证书通过签名完整性校验，凸显“有效签名 ≠ 预期软件”的认知盲区。
* **捆绑式持久化与多层反分析机制**：假 7-Zip 安装包采用“正常功能宿主 + 系统目录隐藏载荷”的捆绑架构，组合运用 SYSTEM 服务驻留、防火墙策略篡改、多算法配置加密、DNS-over-HTTPS 隐蔽解析以及虚拟机（VMware/VirtualBox/QEMU/Parallels）和调试器检测等反分析手段，且通过独立更新接口实现远程静默升级。
* **防御与检测要点**：端侧在下载与执行环节应同时核验来源域名、文件属性中的真实产品名/原始文件名与签名主体一致性，并对非官方签名安装包写入 `SysWOW64`、注册系统服务或改动防火墙规则的行为实施拦截。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Malwarebytes - Fake 7-Zip downloads are turning home PCs into proxy nodes](https://www.malwarebytes.com/blog/threat-intel/2026/02/fake-7-zip-downloads-are-turning-home-pcs-into-proxy-nodes)
  * [Malwarebytes - Deceptive download sites show a real link then send you somewhere else](https://www.malwarebytes.com/blog/threat-intel/2026/08/41-deceptive-download-sites-show-a-real-link-then-send-you-somewhere-else)
