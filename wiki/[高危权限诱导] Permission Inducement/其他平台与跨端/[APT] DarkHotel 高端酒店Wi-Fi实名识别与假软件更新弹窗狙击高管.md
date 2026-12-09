# [APT] DarkHotel 高端酒店Wi-Fi实名识别与假软件更新弹窗狙击高管

* **攻击类型**：物理场所网络劫持与高危软件安装诱导（入侵豪华酒店 Wi-Fi 强制认证门户，结合入住实名信息定向注入 iframe，弹出附带伪造/窃取数字签名的假软件更新框诱导企业高管安装窃密后门；并行包含 P2P 种子捆绑与 0-day 鱼叉钓鱼）
* **活跃时间与地区**：至少自 2007 年起活跃（最早相关样本现身于 2007 年，C2 服务器 `ddrlog` 日志最早记录时间为 2009 年 1 月 1 日；FBI 于 2012 年 5 月发布境外酒店网络攻击预警；卡巴斯基观测到 2013 年末至 2014 年初的酒店实网事件并于 2014 年 11 月联合国际刑警组织披露） · 全球多国受波及，卡巴斯基安全网络（KSN）数据显示 **90% 以上**感染集中于**日本、台湾地区、中国大陆、俄罗斯及韩国**（亦波及香港地区、德国、美国、印度尼西亚、印度及爱尔兰） · 累计感染全球数千台机器（P2P 渠道单个捆绑木马 RAR 压缩包在不到 6 个月内被下载超过 **30,000 次**；历史 `ddrlog` 日志含近 50,000 条记录及约 20,000 个连接 IP）
* **涉事软件与样本**：
  * **恶意家族 / 检测名**：`Darkhotel`（工具集检测名包括 `Tapaoux`、`Pioneer`、`Karba`、`Nemim`）
  * **酒店 Wi-Fi 门户伪装更新软件**：`Google Toolbar`、`Adobe Flash`、`Windows Messenger`（恶意后门与正版安装程序捆绑打包）
  * **恶意模块与落盘文件**：
    * `Small Downloader`（27 KB WinRAR SFX 自解压包，释放并运行 `%APPDATA%\Microsoft\Crypto\DES64v7\msieckc.exe`，具备特殊文件存在时的 180 天条件延迟唤醒机制）
    * `Information Stealer`（455 KB WinRAR SFX，释放并运行 `%APPDATA%\Microsoft\Display\DmaUp3.exe`，系统默认代码页为韩语时自杀退出）
    * `Trojan.Win32.Karba.e`（220 KB 无可见窗口 MFC 程序，收集系统与杀软信息；在 P2P 渠道亦以 `Catch.exe` / `Backdoor.Win32.Agent.dgrn` 形态绑定于伪装解密器 `AxDecrypt.exe`）
    * `Trojan-Dropper & Injector`（`Virus.Win32.Pioneer.dx`，63 KB，释放 `igfxext.exe` 对 `D:\` 至 `Z:\` 可移动驱动器或网络共享盘中的可执行文件进行选择性感染）
    * 内核级键盘记录器（`NDISKPRO.SYS`，注册为 `"Microcode Update Device"` 的 `Ndiskpro` 系统驱动服务，由 `svchost.exe` 释放，写加密临时日志如 `ffffz07131101.tmp` 并写入 `HKCU` Run 键自启）
    * 鱼叉 0-day 利用链样本：利用 `CVE-2010-0188`、IE 0-day 及嵌于韩语诱饵 `.docx` 的 Flash 0-day `CVE-2014-0497` 投递下载器（MD5 `d8137ded710d83e2339a97ee78494c34`）
  * **伪造与被盗数字签名证书**：
    * 通过数学因式分解攻击（Number Field Sieve）破解 22 张弱 512 位 RSA/MD5 密钥证书并伪造签名（均来自 GTE CyberTrust / Entrust / Equifax / Verisign / GlobalSign 下级 `Digisign Server ID (Enrich)` 或 `Cybertrust SureServer CA` 等，Owner 含 `flexicorp.jaring.my`、`inpack.syniverse.my`、`inpack.syniverse.com`、`payments.bnm.gov.my`、`esupplychain.com.tw`、`secure.hotelreykjavik.is`、`www.kuechentraum24.de`、`ahi.anthem.com` 等，以及 `"belinda.jablonski@syniverse.com"`）
    * 后期转向使用高强度 2048 位 SHA1/RSA 被盗证书签名（`Xuchang Hongguang Technology Co.,Ltd.` 与 `Ningbo Gaoxinqu zhidian Electric Power Technology Co., Ltd.`，签发方为 Thawte Primary Root CA，2013 年签发后被吊销）
  * **C2 基础设施与 Sinkhole 域名（部分）**：`begatrendstone.com`（`/bin/read_i.php`、`/bin/login.php`）、`auto2116.phpnet.us`（`/patch/chkupdate.php`）、`autozone.000space.com`、`genuinsman.phpnet.us`、`adobeplugs.net`、`updatewifis.dyndns-wiki.com`、`checkingvirusscan.com`、`autoupdatfreeee.coolwwweb.com`、`microdelta.crabdance.com`、`microyours.ignorelist.com`、`micronames.jumpingcrab.com`、`microchisk.mooo.com`、`microalba.serveftp.com`、`office-revision.com`、`trade-inf.com`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：预先入侵豪华酒店网络并掌握目标高管差旅信息

* **行为序列与强迫交互**：
  1. Darkhotel 长期潜伏并控制亚洲部分特定豪华酒店及商务中心的本地网络基础设施（登录认证门户服务器与物理网线/Wi-Fi 接入资源）。
  2. 攻击者提前掌握或直接从酒店设施获取目标企业高管（涵盖 CEO、高级副总裁、市场/销售总监、顶级研发人员，以及国防工业、政府、NGO、电子制造、制药与能源领域要员）的精确行程与身份信息，包括预期抵离时间、全名（姓氏）及入住房间号。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（后端基础设施预先埋点阶段）。

#### 阶段 2：酒店 Wi-Fi 实名门户认证与 iframe 精确劫持筛选

* **行为序列与强迫交互**：
  1. 目标高管办理入住后，在房间通过酒店 Wi-Fi 或有线网络接入互联网，酒店网络强制认证门户要求住客输入**姓氏（Surname）与房间号（Room Number）**进行登录验证。
  2. 攻击者依据事先掌握的入住信息对登录会话进行精确比对：普通住客及安全研究人员部署的蜜罐（honeypot）均不会触发任何异常；唯独目标高管的浏览器会话一旦匹配，酒店认证门户内预先埋设的 `<iframe>` 立即将其浏览器定向重定向至虚假软件安装包页面。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 据卡巴斯基调查，酒店 Wi-Fi 登录门户在验证时要求住客输入个人姓氏（last name / surname）与房间号，完成登录后仅针对命中预定名单的目标高管通过隐藏 `<iframe>` 触发跳转。

#### 阶段 3：弹出附带可信数字签名的假软件更新框诱导安装后门

* **行为序列与强迫交互**：
  1. 刚通过酒店 Wi-Fi 实名认证的高管终端立即弹出逼真的常用合法软件更新提示，伪装成所谓的「欢迎安装包（welcome packages）」或 **Google Toolbar**、**Adobe Flash**、**Windows Messenger** 更新程序。
  2. 为打消企业高管与终端安全校验的疑虑，恶意安装包一方面将 Darkhotel 后门与正版 Adobe/Google 安装程序捆绑以正常推进安装流程，另一方面附带由 512 位 RSA 弱密钥分解伪造或窃取 2048 位代码签名证书生成的数字签名，欺骗目标手动点击确认下载并放行安装。
  3. （并行投毒路径补充：对未下榻目标酒店的广谱及特定目标，Darkhotel 亦通过日语/中文 P2P 种子文件——如 `(一般コミック) [古味直志] ニセコイ 第01-09巻.rar` 或汉化漫画合集将 `Catch.exe` 绑定至解密器 `AxDecrypt.exe` 诱骗解压运行；并通过核能与武器主题鱼叉邮件或内嵌 `CVE-2014-0497` Flash 0-day 的韩语 `.docx` 文档 `"List of the latest Japanese AV wind and how to use torrents.docx"` 自动释放下载器。）
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 高管刚连上酒店 Wi-Fi 即被提示安装 Google Toolbar、Adobe Flash 或 Windows Messenger 等合法软件的更新包（卡巴斯基官方图解称之为 `'welcome packages'`）。
> * 鱼叉钓鱼分支中出现的诱饵主题包括核能与武器能力动态，以及韩语命名的 Word 文档 `"List of the latest Japanese AV wind and how to use torrents.docx"`（《最新日本 AV 风向与 BT 种子使用指南》，英文意译）。

#### 阶段 4：目标价值甄别、内核键盘记录窃密与离店清痕

* **行为序列与强迫交互**：
  1. 第一阶段后门（`Tapaoux` / `Karba`）植入后，向 C2 上报受害机器的登录用户名、CPU 与操作系统版本、C2 延迟（Ping sec）、注入宿主进程（In）、杀毒软件标识符（Vac）、内网/外网 IP 及行动代号（如最常见的 `DEXT87`），由攻击者后台 Web 管理面板排序评估目标价值。
  2. 若确认属于高价值企业高管，攻击者立即下发更精密的窃密工具集：
     * **内核级键盘记录（`NDISKPRO.SYS`）**：通过 `svchost.exe` 释放并安装 `"Microcode Update Device"` 驱动服务，直接挂钩 `INT 0x01` 与 `INT 0xff` 并从主板键盘控制器端口 `0x60` 读取原始击键，使用类 RC4 算法加密写入随机命名的 `.tmp` 文件（文件名中间数字部分作为伪随机数生成器种子），并通过 `HKCU` Run 键实现重启驻留。
     * **浏览器与社交凭据全量搜刮（`DmaUp3.exe`）**：窃取 IE 6/7/8/9（Windows Protected Storage）、Firefox (<12.0)、Chrome 缓存密码、Gmail Notifier 凭据以及 Microsoft IntelliForm 表单保存的 Twitter、Facebook、Yahoo!、Google、Microsoft Live、126/163/Sina/Sohu 等 27 类网站登录凭据，偷窃企业商业机密与知识产权。
     * **180 天潜伏备份与内网横向传染**：通过 `msieckc.exe` 在关键后门被清除后延迟 180 天重新回连恢复控制权；通过 `igfxext.exe` 遍历 `D:\` 至 `Z:\` 磁盘与网络共享并感染可执行文件。
  3. **离店即清痕**：一旦目标高管退房离开酒店、攻击窗口关闭，Darkhotel 立即删除酒店网络服务器上的恶意 `<iframe>` 注入代码与带后门的安装包，彻底抹除痕迹以防曝光。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（后台窃密与清痕阶段）。

![阶段 4 实景（报告原图）：卡巴斯基 GReAT 发布的 DarkHotel 酒店高管定向攻击 7 步全流程官方信息图](../../assets/report_screenshots/p1_perm/www-kaspersky-com-e134b67973_4492d74e.png)

---

### 真实样本静态逆向与代码对抗特征

* **非对称密钥分解与 PKI 信任滥用**：
  * Darkhotel 早期集中滥用马来西亚 `DigiCert Sdn. Bhd`（位于 Entrust 与 GTE CyberTrust 链下的 `Digisign Server ID (Enrich)`）等 CA 签发的 **512 位 RSA/MD5 弱密钥证书**（微软于 2011 年 11 月 10 日发布安全公告吊销相关 22 张弱密钥中间证书信任；在 2010–2012 年间分解单个 512 位 RSA 密钥的计算成本已从约 5,000 美元/2 周降至 75–150 美元）。攻击者通过整数分解恢复私钥后伪造数字签名欺骗系统与用户信任；2013 年后则改用窃取的 2048 位 RSA 证书继续签名。
* **内核键盘记录器与开发调试残留路径**：
  * 签名证书：`"belinda.jablonski@syniverse.com"`
  * PDB 与源码路径残留（含韩语词汇 `일반`，意为 `"General"`）：
    * `d:\KerKey\KerKey(일반)\KerKey\release\KerKey.pdb`
    * `e:\project\2009\x\total_source\32bit\ndiskpro\src\ioman.c`
* **行为规避、自毁保护与横向感染技术细节**：
  * **地域代码页自检自杀**：`Information Stealer`（`DmaUp3.exe`）启动时检测 Windows 默认系统代码页，若为**韩语（Korean）**则立即自我终止运行，以此规避本地目标误伤。
  * **180 天延时唤醒持久化（`msieckc.exe`）**：释放于 `%APPDATA%\Microsoft\Crypto\DES64v7\msieckc.exe` 并写入自启注册表；若检测到系统存在特定标记文件，则等待该文件满 **180 天**后才恢复向 C2 回连，用于在主力木马被安全软件清除半年后重新接管宿主。
  * **PE 节区注入式选择性传染（`igfxext.exe`）**：遍历 `D:\` 到 `Z:\` 盘符寻找可执行程序，修改其入口点（Entrypoint），新增 `.rdat` 节区写入小型加载器，并将主载荷置于文件 Overlay 中。
* **C2 目录结构、行动代号与自动化反沙箱过滤（`ddrlog`）**：
  * 常见行动 ID：`DEXT87`（最常见）、`step2-auto`、`dome1-auto`、`Java5.22`、`M1Q84K3H`、`NKEX#V1.Q-auto`、`NKstep2-auto`、`PANA(AMB)-auto`、`VICTORY`、`WINM#V1.Q` 等。
  * 典型 C2 服务端结构（以 `begatrendstone.com` 为例）：`/bin/read_i.php`（主控脚本）、`/bin/login.php`（错误返回 `"Wrong ID()"`）、`/bin/error/ddrlog`（记录过滤掉的非目标地区 IP 如 `A` 标签、日本 Trend Micro IP 段 `B` 标签以及 QEMU/CWsandbox 沙箱和畸形回连请求 `L` 标签）、`/i`（存放以单用户/口令加密的受害者窃密数据）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [The Dark Story of DarkHotel - Kaspersky](https://www.kaspersky.com/blog/the-dark-story-of-darkhotel/15022)
  * [DarkHotel Technical Whitepaper - Kaspersky (PDF)](https://media.kasperskycontenthub.com/wp-content/uploads/sites/43/2018/03/08070903/darkhotel_kl_07.11.pdf)
