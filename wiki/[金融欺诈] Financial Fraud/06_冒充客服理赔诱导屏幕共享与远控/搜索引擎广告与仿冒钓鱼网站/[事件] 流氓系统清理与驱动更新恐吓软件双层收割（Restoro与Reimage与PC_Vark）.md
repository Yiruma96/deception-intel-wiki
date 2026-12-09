# [事件] 流氓系统清理与驱动更新恐吓软件双层收割（Restoro与Reimage与PC_Vark）

* **攻击类型**：金融欺诈（Windows 桌面端恐吓软件 Scareware / 流氓清理软件 PUP 双层收割：仿冒系统警告弹窗 + 空白机虚构故障扫描 + 软件付费墙 + 强制电话激活导流远程桌面高价人工维修 + 收单聚合商隐匿拒付风控）
* **活跃时间与地区**：2018年1月–2025年6月（Restoro/Reimage 自 2018年1月起持续运营至 2023年；FTC 卧底取证于 2022年5–8月；2024年3月14日 FTC 正式起诉并达成和解；2025年3月13日起 FTC 启动向受害者发放退赔；2025年6月 Paddle 就协助 PC Vark 与 Restoro/Reimage 案与 FTC 达成和解） · 面向美国、加拿大及全球 Windows 桌面端用户（运营主体位于塞浦路斯，早期注册于马恩岛，呼叫中心位于菲律宾马卡蒂 `Reimage PH`） · 定量规模方面：Restoro 与 Reimage 合计被 FTC 罚没 `2,600 万美元`，FTC 于 2025年3月起通过 PayPal 向 `736,375` 名受害者发放逾 `2,550 万美元`退款；英国名义收单商 Paddle 在 2020年4月–2023年6月为 Restoro/Reimage 处理逾 `3,700 万美元`交易、为 PC Vark 处理 `1,250 万美元`交易（后者拒付率超 `7%`），Paddle 于 2025年6月被 FTC 罚没 `500 万美元`；支付机构 BlueSnap 监测到 Reimage 拒付率达 `1.62%–4.26%`（2018年11月–2019年5月，单笔拒付罚金涨至 `$135`），Visa 争议监测计划录得 Restoro 相关主体拒付率达 `3.8%`（2020年12月）；2022年2月内部周报显示 `281` 条买家投诉中 `9.25%` 反映软件导致“纯黑屏（Pure Black Screen）”、`39.8%` 反映软件未能修复任何问题
* **涉事软件与样本**：
  * **涉案公司与产品**：`Restoro Cyprus Limited`（前身 `Restoro Limited`，马恩岛；产品 `Restoro`，官网 `restoro.com`）、`Reimage Cyprus Limited`（前身 `Reimage Limited`，马恩岛；产品 `Reimage`，官网 `reimageplus.com`；菲律宾呼叫中心 `Reimage PH`，客服电话 `1-888-546-4682`、`+1-888-857-0967`）、`PC Vark`；`PUP.Optional.Systweak`（早期以 `RegClean Pro` 名义分发，依赖捆绑器 `bundlers` 传播并通过计划任务 `Scheduled Tasks` 持久化及创建桌面快捷方式）
  * **涉事支付与聚合通道**：`Paddle.com`（英国名义收单商，使用 `Ethoca` 与 `Verifi` 预拦截退单以掩盖高拒付率，且在未完成 KYC 前允许单商户处理超 `50 万美元`交易）、`Nuvei`、`Cleverbridge`、`BlueSnap`、`PayPal`、`Visa`、`MasterCard`
  * **仿冒目标**：`Microsoft Windows`（含盗用 Windows 徽标、`Event Viewer` 事件查看器、`VirusTotal` 界面）、`McAfee`
  * **Malwarebytes 披露的 `PUP.Optional.Systweak` 关联文件与 SHA-256 哈希**：
    * `AdvancedIdentityProtector.exe`：`5CE0F79CBF2C20AE4DC1CE3589BF764B39BB29738419E00B6AB8FB993F91E302`、`9EAD05403C26D7BD78CA510EC4D6DBF2C0468E23E6F24DF6AADF905DDD8D2F25`
    * `pcoptsetup_site.exe`：`30205ECBE684484E1107E66BCF40C9B72EEAD41B47D71E34F03D46A8A8F4CA20`
    * `setup.exe`：`45D9275E9133A93D1DF57F279A5599575674CA65B0AE02B62F7DCAD6922EDF69`
    * `sasnative64.exe`：`DF9BEF0F7824CF2E6790C49E2EDBBFB7920D5ACA4E8952BAB489A1077676CBD3`
    * `pcupdater.exe`：`2CD3D20B405CE08376061233BF4B733BE87B17A96B66FD26D52CA77E8F998367`
    * `DriverUpdater.exe`：`FEE0248D6699FEBBE01385EE55B1376D3ECA7E6E78C61756AD2D152390195AA6`
    * `Solvusoftdd.exe`：`E9A5309F421ECBAD9A79060FE36C21192843188859CC939CD43B867269EE88CA`
    * `WinThruster.exe`：`8163BFAE07C868D898E15C6945588520FA595C0D9AA39BB6BEF2218758734BE0`
    * `WinThruster_2016_Setup.exe`：`E86B57B00BE3D193E1DECF1892B365E76DC89BE34981C2E8458BC58393B18757`
    * `roboot64.exe`：`D382A07A0A10522270255107A939EEFDA580C9155628981E4D55899B51B7FFF6`、`638A4EB9676F88272FE73F60B89FB776CFDCCEC40BD4E23178DEA7D379C52ECC`
    * `RegCleanPro.exe`：`8C6E8E4E0795C49AF5150C0A35E716E5D209C74EE2984FBFBD061801058A6E0B`
    * `SystemCleaner.exe`：`54A12FDEB5836C4333A39CE9049FC35CD959E961BC66C8B6ADDF83C1BD323E65`
    * 其余未命名关联文件 SHA-256：`B4F4DF28E07E1998746E9FFBE08F5E4607F5541132E856C3511956FB46E16FD9`、`E65736A87B78F43091C1337E6099EC4EB73E88F5AE9379A2556116C79840E22D`、`EDBA227B87CA9BA3697A7D191022EDD42B29EC3D320630AFC54112DD0504927A`、`8253D04F460DB0DA2CEB25E04DB05ECD8F80741693D1DA1C76D90974C978670D`、`E0F0AF7EE8B3862659843CEBE67C0909AF0340A3FE7015D6C15070558F09DF24`、`52EC05BDD4A4419A955B22321FF06C2392BFFBBF61D08E62A9C2E1D38A3E2DC7`、`3BA66774EFDECC790DB593291442FFC40BB544FD7A3F4178E5388C40955C9AC8`、`BF28A8EB57684F7819AE1C76282D26356590559F827EDDB576662BADA1D2C9FC`、`0459D2FF37D1D07ECBBEBDFDAFCCD8243F4123311F808D2DE60017181D5349DD`、`F6199F7B6003647EB27F4D629A8C219259CF1447D03ACADCE8ECF0A08531956B`、`44C3321AB75C0691228BDA0CE4FA154233B23978C9220C33D07B46C1DFB479AB`、`FFFA0EA00721F169F3322920B2DE20DC389E9DAFE33005BB678191714105BC01`、`117721609F5904E749A3D7FD6575DE52621DA427D68F61862BF9AFC60C992D9F`、`3B87CC2AE7661421ADCE87A3A160CAA80D877D3A969F84BF86BA063BB7354733`、`768B45DD0A2633C0A9C33A694C138B3CA3CCE350F90A1B61988F5DC5573EB210`、`B6541E55AF7EBFDCE5A5424CCD99C581E32F42C509D5EF5CC31BA5A353EF541B`、`8275895D8050CAC37E364D4E32D5D47A6685E8CD2C8597B4F8984A02CB429716`、`B11C73C36D173DC92E77608905EADD77D35D1AF835311D74432755C5D2415FBC`、`CF9656C15A83BA148F93FB75178173DF69076929217BBB063C42CF62F51D51DB`、`E1AC490122AED765AD05870794591EDAD397943CE17E9E226CC854DB68232D13`、`A11834C86FC3777489F6AEBC50093DBC5A8691C804104C2EE2453B4376CB1AAD`、`43FB8F51733A2D165240985947B06B80CB033226D7BFB035D250119AA5E39DFE`、`99B65932A84213257DD91860AD2F0556370732ACC88B55071CE868858DF87D56`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（高仿系统弹窗、倒计时恐吓与广告/捆绑器投放）

* **行为序列与强迫交互**：
  1. **恶意弹窗强行阻断**：用户在浏览网页期间，屏幕突然弹出未经请求的仿冒系统警告窗口（多次盗用 Microsoft Windows 徽标，PC Vark 亦冒充 Microsoft 或 McAfee），以病毒感染、系统损坏及“240 秒后自动删除全部系统文件”的虚假倒计时威吓用户立即点击扫描或更新按钮。
  2. **互联网广告与官网落地页诱导**：在搜索引擎与网站投放“2 分钟免费修复 Windows 系统”广告，点击后进入 `restoro.com` 或 `reimageplus.com`（其中 `restoro.com` 页面本身提供的扫描器即由 Reimage 提供支持），以“免费扫描/系统更新”诱导下载安装包。
  3. **第三方下载捆绑分发**：同类家族 `PUP.Optional.Systweak`（如 `RegClean Pro`）亦通过软件捆绑器（`bundlers`）静默或诱导附带安装至用户桌面端，并写入计划任务（`Scheduled Tasks`）实现开机持久化驻留。
* **真实诱骗原话 / 界面文案**：

> **【仿冒 Windows 倒计时删档警告弹窗（FTC 证据截图原话）】**
> * `"System Warning!!"`（系统警告！！）
> * `"Your Windows system is damaged"`（您的 Windows 系统已损坏）
> * `"Please, pay attention:: Your version of software is damaged and obsolete. As a result, all system files are automatically deleted: 240 seconds"`（请注意：您的软件版本已损坏且过时。因此，所有系统文件将在 240 秒后自动删除）
> * `"Important:: Click on the "Update" button to install the newest software to scan and protect your files from being deleted.."`（重要提示：点击“Update（更新）”按钮安装最新软件，以扫描并保护您的文件免遭删除。）
>
> **【病毒感染与紧迫修复广告/弹窗文案（FTC 起诉书取证）】**
> * `"Your system is infected with 3 viruses"`（您的系统已感染 3 个病毒）
> * `"To avoid more damage."`（为避免造成更多损害。）
> * `"Scan Now"`（立即扫描）
> * `"Restore & Repair Windows Systems in 2 Mins."`（在 2 分钟内还原并修复 Windows 系统。）
> * `"Free scan, Instant Repair, 2022 Latest Repair"`（免费扫描、即时修复、2022 最新修复）
> * `reimageplus.com` 页面：`"Reimage pc repair tool is an online computer repair service."`（Reimage 电脑修复工具是一款在线电脑维修服务。）
> * `restoro.com` 页面：`"The complete system solution"` / `"Powerful technology that secures and safely repairs any PC to an optimized state"` / `"Remove malware threats"` / `"Detect dangerous websites"` / `"Restore max performance"` / `"Free precious disk space"` / `"Replace damaged Windows files"`（完整系统解决方案 / 强力技术安全修复任意电脑至最佳状态 / 移除恶意软件威胁 / 检测危险网站 / 恢复最佳性能 / 释放宝贵磁盘空间 / 替换损坏的 Windows 文件）

![阶段 1 实景（报告原图）：仿冒 Windows 风格的虚假系统警告弹窗](../../../assets/report_screenshots/p3_ff/www-bleepingcomputer-com-30e678b880_b97d59ec.png)

#### 阶段 2：诱导运行“免费扫描”并在全新无毒主机上虚构海量故障

* **行为序列与强迫交互**：
  1. 用户下载安装 Restoro、Reimage 或 `RegClean Pro` 等扫描工具后，程序自动或经引导执行全盘检查。
  2. **无视设备真实健康状况固定报毒/报障**：FTC 调查人员于 2022年5–6月（Restoro）及 2022年7–8月（Reimage）在装有正规杀毒软件且性能、安全性完全正常的干净测试机上执行 4 次卧底测试，扫描器依然必然报出数百至上千项“严重问题”。
  3. 在 2022年6月29日测试中，Restoro 报出 `552 issues`；在 2022年8月3日测试中，Reimage 报出 `1,244 issues`，并以红色告警分类列表诱导用户点击 `Start Repair`（开始修复）。
* **真实诱骗原话 / 界面文案**：

> **【假扫描结果与红色故障分类标签】**
> * Restoro 扫描摘要：`"Repair 552 issues"`（修复 552 个问题）→ 按钮 `"Start Repair"`（开始修复）
> * Reimage 扫描摘要：`"1,244 issues"`（1,244 个问题）
> * 虚构高频故障分类标签：`"PC Privacy issues"`（电脑隐私问题）、`"Junk files"`（垃圾文件）、`"Crashed Programs"`（崩溃程序）、`"Broken Registry issues"`（损坏的注册表问题）

#### 阶段 3：付费墙拦截与“付费后强制电话激活”导流

* **行为序列与强迫交互**：
  1. **第一层软件许可付费墙**：点击 `Start Repair` 后，程序并不执行实际修复，而是跳转至定价购买页（`Select Your PC Repair Plan`），推销 `$27` 至 `$58` 不等的“PC 修复套餐”（例如 `BASIC` `$27`、`RECOMMENDED` `$41` 以及 `$58` 档位），支持信用卡或 `Checkout with PayPal` 付款；同一流程中还可附带推销 `$19.99/year` 的捆绑 VPN（宣称 `80% OFF`）。
  2. **付费后并不直接解锁，强制导流电话坐席**：消费者完成首次软件付款后，在确认页面不仅收到下载链接与修复密钥提示，更被显著的横幅与提示强制要求拨打 7×24 小时免费电话（如 `1-888-546-4682`）以“立即激活您的新软件”（`Instantly Activate Your Software`），从而将线上买单用户精准导流至菲律宾马卡蒂（`Reimage PH`）等海外电话推销中心。
* **真实诱骗原话 / 界面文案**：

> **【软件定价购买页与强制电话激活页面原话（2022年6月29日取证）】**
> * 购买页标题：`"Select Your PC Repair Plan"`（选择您的电脑修复方案）—— 档位 `"BASIC"`（`$27`）、`"RECOMMENDED"`（`$41`）、最高 `$58`
> * 支付后感谢页强制激活提示：`"Thank you for your purchase!"` / `"Instantly Activate Your Software."` / `"Activate your new software by calling 1-888-546-4682 OPEN 24/7 EVERYDAY!"`（感谢您的购买！/ 立即激活您的软件。/ 请拨打 1-888-546-4682 激活您的新软件，全年 7×24 小时全天候服务！）
> * 同页附带捆绑推销：`"The best VPN deal for Restoro family only! Get 80% OFF on our Premium VPN Only $19.99/year"`（Restoro 家族专享最佳 VPN 优惠！高级 VPN 立享 2 折，每年仅需 19.99 美元）

#### 阶段 4：远程桌面接管、正常日志武器化与高价人工二次收割

* **行为序列与强迫交互**：
  1. **诱导安装远控接管桌面**：受害者拨打“激活电话”后，电话坐席谎称刚才购买的软件无法独自修复所有问题，诱导受害者下载远程控制软件交出电脑控制权。
  2. **将 Windows 正常事件查看器（`Event Viewer`）日志曲解为严重故障**：坐席在远控桌面打开系统自带的 `Event Viewer`，指着日常运行中必然产生的常规记录（如输错密码导致的登录失败、已完成的杀毒扫描记录等），向非技术背景及老年用户渲染机器正处于崩溃和被黑客入侵边缘（2022年10月内部呼叫中心主管甚至在书面指引中承认“每台正常家用电脑都会记录大量错误，这并不代表系统出了问题或即将故障”，却同时授意话务员向客户称错误和警告正在不断堆积）。
  3. **恶意曲解 `VirusTotal` 界面造假报毒**：在 2022年8月3日 FTC 卧底通话取证中，话务员先打开展示 `0` 检出与 `undetected` 的页面，随即切换至 `relations`（关联关系）标签页，用红圈标出**其他电脑上的病毒与恶意软件检出项**，欺骗受害者称其本机已中木马与病毒，并在记事本/报告页用蓝色高亮列出 `"310 critical, errors, and warning events"` 与 `"4 viruses (malwares and trojan viruses)"`。
  4. **第二层高价技术支持收割与异常后果**：话务员据此推销由“技术人员”介入的高价人工维护套餐：`SILVER`（`$199.99`）、`GOLD`（`$299.99`）与 `PLATINUM`（`$499.99`）；部分受害者在运行所谓修复软件后甚至直接出现“纯黑屏（Pure Black Screen）”等系统损坏后果。
  5. **收单与风控规避闭环**：款项经 `PayPal` 或名义收单商/账单聚合商（`Paddle`、`Nuvei`、`Cleverbridge`、`BlueSnap`）流转至塞浦路斯实体。其中 Paddle 在面对高达 `7%` 以上的拒付率时，利用 `Ethoca` 与 `Verifi` 在拒付正式上报卡组织前先行退款以压低账面欺诈率，甚至要求 PC Vark 签署赔偿免责协议以持续牟利。
* **真实诱骗原话 / 界面文案**：

> **【话务员远程操控恐吓话术（2022年6月29日与8月3日 FTC 卧底通话原声）】**
> * `"[W]ell, you know what Trojans can do. You know what viruses can do. Right? It’s one of the worst type of threats. It can completely even screw up your machine, or they can even gain back their access on your computer and steal some of your information."`（你应该知道木马和病毒能做什么吧？这是最恶劣的威胁类型之一。它们不仅会彻底毁掉你的电脑，甚至还能重新潜入你的电脑窃取你的信息。）
> * `"The technicians were asking if you’re using the computer for personal stuff like shopping, banking, emails or just for basic stuff at home? … [A]gain, your computer might have been infected with security threats that can lead to hackers stealing data. So we need them all to be removed from the computer and we need the computer to be protected."`（技术人员让我问问你，这台电脑是不是用来网购、登网银、发邮件或日常居家使用？……再次提醒，你的电脑可能已经感染了会导致黑客窃取数据的安全威胁，因此必须把它们全部清除并保护你的电脑。）
>
> **【远控屏幕自制摘要与内部话术指令（FTC 起诉书取证）】**
> * 坐席桌面蓝字高亮造假清单：`"310 critical, errors, and warning events"` / `"4 viruses (malwares and trojan viruses)"`（310 条严重、错误与警告事件 / 4 个病毒（恶意软件与木马病毒））
> * 2022年10月呼叫中心内部指引：`"errors and warnings in the Event Viewer are accumulating or piling up."`（可告知消费者“事件查看器中的错误和警告正在不断累积或堆积”。）
> * 高价人工套餐报价：`"SILVER"`（`$199.99`）、`"GOLD"`（`$299.99`）、`"PLATINUM"`（`$499.99`）

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [FTC Press Release: Tech Support Firms Restoro & Reimage Will Pay $26 Million to Settle FTC Charges (2024-03)](https://www.ftc.gov/news-events/news/press-releases/2024/03/tech-support-firms-will-pay-26-million-settle-ftc-charges-they-deceived-consumers-buying-repair)
  * [FTC Federal Complaint: FTC v. Restoro Cyprus Limited & Reimage Cyprus Limited (PDF)](https://www.ftc.gov/system/files/ftc_gov/pdf/1-ComplaintagainstRestoro.pdf)
  * [BleepingComputer: FTC will send $25.5 million to victims of tech support scams (2025)](https://www.bleepingcomputer.com/news/security/ftc-will-send-255-million-to-victims-of-tech-support-scams)
  * [BleepingComputer: Paddle settles for $5 million over facilitating PC Vark tech support scams (2025)](https://www.bleepingcomputer.com/news/security/paddle-settles-for-5-million-over-facilitating-tech-support-scams)
  * [Malwarebytes Threat Center: PUP.Optional.Systweak & PUP.Optional.DriverSupport Detections](https://www.malwarebytes.com/blog/detections/pup-optional-systweak)
