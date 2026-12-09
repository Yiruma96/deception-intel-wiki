# [APT] CloudAtlas投递伪装外交学院期刊与政府决议公文诱导双击触发远程模板后门案

* **攻击类型**：网络间谍型 APT 攻击 · 鱼叉邮件投递定制 Office 诱饵、IP 白名单控管远程 RTF 模板加载、公式编辑器漏洞利用与公有云 WebDAV 后门驻留
* **活跃时间与地区**：2014年首次发现，2020–2024年12月持续高强度活跃（Check Point 披露 2021年末–2022年12月行动；卡巴斯基披露 2023年8月–2024年12月 VBCloud 新工具链战役） · 俄罗斯、白俄罗斯、乌克兰冲突地区（克里米亚、卢甘斯克、顿涅茨克）、摩尔多瓦（2022年3–4月聚焦德涅斯特河沿岸）及东欧/中亚多国；2024年观测到数十名目标用户受袭，其中 **82%** 位于俄罗斯，其余分布于白俄罗斯、加拿大、摩尔多瓦、以色列、吉尔吉斯斯坦、越南和土耳其；目标涵盖政府部委、外交机构、能源与金属企业、交通及军用无线电电子行业
* **涉事软件与样本**：
  * **威胁组织**：Cloud Atlas（又名 Inception）
  * **投递邮箱与基础设施**：利用 Yandex、Mail.ru、Outlook.com 公共邮箱或仿冒可信机构域名；外部模板与载荷下载域名（`desktoppreview[.]com`、`gettemplate[.]org`、`driversolution[.]net`、`translate-news[.]net`、`technology-requests[.]net`、`protocol-list[.]com`、`comparelicense[.]com`、`support-app[.]net`、`remote-convert[.]com`）；HTA 下载域名（`content-protect[.]net`、`control-issue[.]net`、`office-confirm[.]com`、`onesoftware[.]info`、`serverop-parametrs[.]com`、`web-privacy[.]net`、`net-plugin[.]org`、`triger-working[.]com`）；IP（`146.70.88.123`、`185.227.82.21`）
  * **恶意组件与 C2**：PowerShower（PowerShell 后门）、VBShower（VBS 加载器/清理器/后门）、VBCloud（2023–2024新增，滥用 `webdav.opendrive.com`、`webdav.mydrive.ch`、`webdav.yandex.ru`、`kim.nl.tab.digital` 等 WebDAV 网盘）、RtcpProxy（`office.ps1` / `rtcpsvc.dll` 代理中继）、模块化间谍 DLL（如 `beachmaster.dll` 配套加密文件 `examinere`）；VBShower/PowerShower C2（`yandesks[.]net`、`yandisk[.]info`、`mirconnect[.]info`、`sber-cloud[.]info`、`gosportal[.]net`、`riamir[.]net`、`web-wathapp[.]com`、`yandesktop[.]com`）
  * **利用漏洞与代表哈希**：Microsoft 公式编辑器漏洞 `CVE-2017-11882`、`CVE-2018-0802`；HTA MD5（如 `9D3557CC5C444FE5D73E4C7FE1872414`、`CBA05E11CB9D1D71F0FA70ECD1AF2480` 等）、PowerShower MD5（`15FD46AC775A30B1963281A037A771B1`、`31B01387CA60A1771349653A3C6AD8CA`、`389BC3B9417D893F3324221141EDEA00`）、VBCloud MD5（`0139F32A523D453BC338A67CA45C224D`、`01DB58A1D0EC85ADC13290A6290AD9D6` 等）、Check Point 披露文档/载荷 MD5（`a34d585f66fc4582ed709298d00339a9`、`b1aad1ed2925c47f848f9c86a4f35256` 等 44 例）、俄语应急响应报告 VT SHA-256：`de451b92ba4739020809541d27b2106b6e2ef5fb960c6288a56479fb9813d985`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：出口 IP 侦察与定制化公文诱饵投递（Reconnaissance & Spear-Phishing）

* **行为序列与强迫交互**：
  1. **先行指纹探测加白**：攻击者通常先向目标发送不含恶意载荷、仅用于收集出口 IP 特征的侦察文档，随后在远程服务器与载荷接口中将目标机构 IP 段（或大型机构 ASN）加入白名单并限定下载时间窗口，大幅降低沙箱与安全分析人员捕获载荷的概率。
  2. **高匹配度鱼叉邮件投递**：利用 Yandex、Mail.ru、Outlook.com 邮箱或仿冒受信任实体域名，向俄罗斯部委、白俄罗斯高校/企事业单位及能源、交通、军工电子目标投递携带 Word 附件的定制邮件，正文与附件高度贴合受害者当前业务或时政热点（涵盖外交期刊、高校培训通知、办公设备采购报价单、俄联邦政府能源决议及美国国会研究服务处军事报告等）。
* **真实诱骗原话 / 界面文案**：

> **【发往俄罗斯部委的鱼叉邮件主题】**
> * `"The Diplomatic Academy of the Ministry of Foreign Affairs, Diplomatic Service and Practice Journal"`（“外交部外交学院《外交服务与实践》期刊”）
>
> **【白俄罗斯目标诱饵文档正文（白俄罗斯国立经济大学培训公文，左图）】**
> * `"«КОМПЛЕКСНЫЙ АНАЛИЗ ФИНАНСОВО-ХОЗЯЙСТВЕННОЙ ДЕЯТЕЛЬНОСТИ КОММЕРЧЕСКОЙ ОРГАНИЗАЦИИ»"`（《商业组织经济与财务活动综合分析》）
> * `"На основании План-графиком обучения на 2022г. Институт повышения квалификации и переподготовки экономических кадров учреждения образования «Белорусский государственный экономический университет» организует повышение квалификации руководящих работников (специалистов)..."`（“根据 2022 年培训计划，白俄罗斯国立经济大学经济干部进修与再培训学院组织领导干部（专家）进修……”）
>
> **【白俄罗斯商业目标诱饵广告文案（办公设备供应商报价单，右图）】**
> * `"Мы специализируемся на поставке компьютерной, копировальной, факсимильной, бытовой, офисной техники..."`（“我们专注于供应计算机、复印、传真、家用及办公设备……”）
> * `"ВСЕ ТОВАРЫ СЕРТИФИЦИРОВАНЫ, ПОКУПАЯ У НАС, ВЫ ПРИОБРЕТАЕТЕ ОФИЦИАЛЬНУЮ ГАРАНТИЮ"`（“所有商品均经认证，向我们购买即可获得官方保修”）

![阶段 1 实景（报告原图）：针对白俄罗斯实体的定制 Word 诱饵文档——高校培训公文与办公设备供应广告](../assets/report_screenshots/p5_apt/research-checkpoint-com-3d04ee585e_e2ebdede.png)

> **【针对政府与能源目标的公文诱饵标题（俄联邦政府决议草案，左图）】**
> * `"ПРАВИТЕЛЬСТВО РОССИЙСКОЙ ФЕДЕРАЦИИ ПОСТАНОВЛЕНИЕ ... Об особенностях применения на территории Запорожской области законодательства Российской Федерации в области использования атомной энергии"`（“俄罗斯联邦政府决议……关于在扎波罗热州境内适用俄罗斯联邦原子能利用领域立法的特别规定”）
>
> **【地缘军事研究报告诱饵标题（CRS 报告，右图）】**
> * `"CRS Report IF11563 — Ukrainian Armed Forces"`（“美国国会研究服务处报告 IF11563——乌克兰武装部队”）

![阶段 1 实景（报告原图）：针对政府与能源行业的诱饵文档——俄联邦原子能立法适用决议与 CRS 军事报告](../assets/report_screenshots/p5_apt/research-checkpoint-com-3d04ee585e_97471a3b.png)

#### 阶段 2：双击文档静默拉取远程 RTF 模板与漏洞触发（Remote Template Injection）

* **行为序列与强迫交互**：
  1. 受害者在桌面端双击打开邮件附带的 Word 诱饵文档阅读正文内容时，Word 客户端在后台自动依据文档关系配置向攻击者服务器发起远程模板请求。
  2. 服务器校验来访 IP 与时段命中目标白名单后，返回一个内嵌 Microsoft 公式编辑器漏洞（`CVE-2017-11882` 或 `CVE-2018-0802`）的恶意 RTF 模板。
  3. 漏洞在无需用户额外启用宏的情况下直接执行，从同一 C2 基础设施下载并运行定制的 HTML 应用程序（`.hta`）文件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（此阶段依赖正常公文版式掩护，于文档打开瞬间在后台静默加载远程模板）。

#### 阶段 3：ADS 隐蔽落盘、抹除痕迹与多级后门展开（VBShower / PowerShower / VBCloud）

* **行为序列与强迫交互**：
  1. **VBShower 部署与清理**：恶意 HTA 利用 NTFS 备用数据流（ADS）在 `%APPDATA%\Roaming\Microsoft\Windows\` 下释放 `AppCache028732611605321388.log:*`（或以 `intertwine.ini:*` 为模板的定制文件名）系列脚本，包括 Launcher、加密的后门 DAT 与 Cleaner，并写入注册表 `Run` 键（如 `dmwappushservice`）实现自启动。VBShower::Cleaner 随即遍历并清空 `\Local\Microsoft\Windows\Temporary Internet Files\Content.Word\` 中所有缓存文件的正文以抹除下载的恶意模板痕迹，并自毁初始一次性启动副本。
  2. **PowerShower 与网络侦察**：VBShower 从 C2 拉取并部署 PowerShower（PowerShell 后门），或通过 `office.ps1` 在内存中反射加载代理工具 `rtcpsvc.dll`（RtcpProxy），将受损终端转为跨网段中继节点，同时识别系统代理配置（`HKCU:\Software\Microsoft\Windows\CurrentVersion\Internet Settings\`）以匹配内网出口环境。
  3. **VBCloud 部署（2023–2024新链路）**：VBShower 下载压缩归档并解压至 `%ALLUSERSPROFILE%` 下伪装软件目录（如 `C:\ProgramData\avp\avp_upd.vbs`、`Adobe\AdobeLog.vbs`、`Edge\SrvMngrUpd.vbs`、`Chrome\ChromeSys.vbs`），将扩展名由 `.txt` 改为 `.vbs` 并创建登录触发的计划任务（或每 30 分钟循环 variant），建立基于公有云网盘的通信通道。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：内网横向接管、代理清理与云盘窃密回传（Lateral Movement & Exfiltration）

* **行为序列与强迫交互**：
  1. **域控渗透与凭证收割**：PowerShower 下发系列内网脚本与工具包（如 `%TMP%\Firefox.zip` 内含 PowerSploit 的 `keb.ps1` 发起 Kerberoasting 攻击、ADSI 域组枚举、账号字典爆破及 `Inveigh` 中间人哈希捕获）。根据顿涅茨克上传至 VirusTotal 的俄语应急响应报告，攻击者还会通过普通用户终端经 RDP 登录域控制器，利用 `ntdsutil` 导出域数据库快照离线提取哈希，修改或创建仅差 1–2 个字母的仿冒域账号，并借助 `Advanced Port Scanner`、`Far`、`AnyDesk` 与 `Putty` 模拟日常运维操作。
  2. **云盘数据窃密与掩盖**：VBCloud 优先连接 `kim.nl.tab.digital`（不可用时切换至 `webdav.mydrive.ch` 等 WebDAV 网盘），通过 HTTP `MKCOL`/`PUT` 上报主机名、用户名与网卡 MAC 地址，并在 `rwqdmpaohxns` 目录下载指令执行后立即用 `HTTP DELETE` 删除云端文件。文件窃密脚本遍历本地与可移动磁盘中 72 小时内修改过的 `DOC/DOCX/XLS/XLSX/PDF/TXT/RTF/RAR` 文档（1KB–3MB）及 Telegram 本地密钥文件（`D877F783D5D3EF8Cs`、`key_datas`），打包为 `mapping.zip`（超 4MB 自动分卷并立即删除本地包），以 RC4 加密并随机伪装为 `.mp3`/`.mp4` 等音视频后缀上传至网盘；同时在服务器运行 Python 3 脚本清除 Squid 代理日志中所有关于 `webdav.opendrive.com` 的连接记录。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **PowerShower 通信与解析机制**：
  * 磁盘脚本采用 Base64 编码与字符串拼接混淆，保留跨版本一致的核心函数（`HttpRequestG`、`HttpRequestP`、`dec64`）。
  * 解析 C2 下发的 XML（`<model><ps>` 字段）并执行 Base64 解码后的指令；发送 POST 请求前读取系统 IE 代理设置以穿透企业代理，并在 `User-Agent` 中拼接操作系统主次版本号与 PowerShell 主版本号用于端侧环境标识。
* **RtcpProxy（`rtcpsvc.dll`）中继机制**：
  * 由 `office.ps1` 将 Gzip 压缩并 Base64 编码的 .NET DLL 解压后在内存中通过反射加载，调用 `abcd.Service.StartMainXor` 传入对端地址、端口、重连间隔及固定异或密钥 `010203BADC0DEF`，在两个远程节点（Left/Right）之间以 XML 格式封装并加密转发控制指令。
* **传统模块化间谍框架与加密配置**：
  * 混淆 DLL（如 `beachmaster.dll`）包含多个随机导出函数（仅 1 个有效），执行后解密内置 PE 并解析 0x134 字节配置结构（含 AES-256 密钥、防多开互斥事件名、伴生加密文件 `examinere` 名称及前 0x120 字节的 SHA-1 校验值），继而以伴生文件末尾 16 字节为 IV 进行 AES-256 解密与 LZNT1 解压缩，释放通过 OpenDrive WebDAV 通信的窃密模块。
* **VBShower / VBCloud 隐蔽持久化与防溯源设计**：
  * 初期载体完全寄宿于 NTFS ADS 流中（`<文件名>.log:<流名>.vbs`），配合 Cleaner 覆写清空 `Content.Word` 缓存及一次性启动副本，避免恶意文档残留；VBCloud 将下载载荷伪装为常规音视频扩展名（`.mp3`/`.aac`/`.mp4` 等）回传公有云 WebDAV，并通过单次登录计划任务替代常驻循环以降低内存驻留特征。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Cloud Atlas targets entities in Russia and Belarus - Check Point Research](https://research.checkpoint.com/2022/cloud-atlas-targets-entities-in-russia-and-belarus-amid-the-ongoing-war-in-ukraine)
  * [Cloud Atlas using a new backdoor, VBCloud, to steal data | Kaspersky Securelist](https://securelist.com/cloud-atlas-attacks-with-new-backdoor-vbcloud/115103)
