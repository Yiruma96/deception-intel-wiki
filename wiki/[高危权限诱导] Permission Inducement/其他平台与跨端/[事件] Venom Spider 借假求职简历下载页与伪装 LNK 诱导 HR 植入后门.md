# [事件] Venom Spider 借假求职简历下载页与伪装 LNK 诱导 HR 植入后门

* **攻击类型**：高危权限诱导 · 针对企业招聘人员（HR）的鱼叉式假简历诱导与无文件模块化后门植入
* **活跃时间与地区**：2018 年起长期活跃，2021 年 4 月面向 LinkedIn 求职者投递假 Offer，2022 年 3–4 月起反转剧本针对企业 HR 投递毒简历（eSentire 披露拦截 4 起事件：美国航空航天/防务企业、英国大型会计师事务所、加拿大国际商事律所及加拿大全国性招聘机构），2023 年 10 月至 2025 年 4 月持续升级服务端多态投递链路 · 北美（美国、加拿大）、英国及全球各类存在招聘需求的企业 HR 与猎头部门
* **涉事软件与样本**：威胁组织 `Venom Spider`（又名 `TA4557`、`Golden Chickens`，以 MaaS 模式供 `FIN6`、`Evilnum`、`Cobalt Group` 等金融犯罪团伙使用）；核心恶意家族 `More_eggs`（v6.7a，含初始载体 `VenomLNK`、释放器 `More_eggs_Dropper`、加载器 `TerraLoader` 及扩展模块 `TerraStealer`、`TerraPreter`、`TerraTV`、`TerraCrypt`）；钓鱼与载荷投递域名 `dtde[.]ryanberardi[.]com`、`doefstf[.]ryanberardi[.]com`；核心 C2 `tool[.]municipiodechepo[.]org`（IP `208[.]109.231[.]95`）及历史关联 C2（`beta[.]w3[.]org[.]kz`、`host[.]moresecurity[.]kz`、`developer[.]master[.]org[.]kz`、`ssl[.]gstatic[.]kz`、`report[.]monicabellucci[.]kz`、`cast[.]voxcdn[.]kz`、`blog[.]jasonlees[.]com`、`contactlistsagregator[.]com`、`onlinemail[.]kz`、`stats[.]wp[.]org[.]kz`、`api[.]incapdns[.]kz`）；代表文件与哈希：压缩包 `Ryan Berardi.zip`（含 `g.jpg` 与 `Ryan Berardy.lnk` / `Ryan - Berardi.lnk`）、`More_eggs_Dropper`（`38754.dll`，SHA-256 `f7a405795f11421f0996be0d0a12da743cc5aaf65f79e0b063be6965c8fb8016`，MD5 `ec103191c61e4c5e55282f4ffb188156`）、二阶段 `ikskck.htm`（SHA-256 `bd49b2db669f920d96008047a81e847ba5c2fd12f55cfcc0bb2b11f475cdf76f`）、`More_eggs_JS_BackDoor`（SHA-256 `2fef6c59fbf16504db9790fcc6759938e2886148fc8acab84dbd4f1292875c6c`、`0af266246c905431e9982deab4ad38aaa63d33a725ff7f7675eb23dd75ca4d83`、`f873352564a6bd6bd162f07eb9f7a137671054f7ef6e71d89a1398fb237c7a7b`、`184788267738dfa09c82462821b1363dbec1191d843da5b7392ee3add19b06fb`、`ccb05ca9250093479a6a23c0c4d2c587c843974f229929cd3a8acd109424700d`）及 2022 年活动关联样本（SHA-256 `0d5b74add9fd68c54d8c7df883fa727d74dacc0bff3c49afd200b914e6051d9a`、`822e1359b7e7eabc9199a055fd772819176d2e5cae63d0d24787579634d45d42`、`86680bef3d1e41f369ab60acf8198496a367fbb7183d5f1104230a74d32705b3`、`d6906cb7f9fb0f9cd12943509a1bb5e9409a4547a18f930b071d5c330e6c97f9`、`88b0b1d9988fb2a42934f862944be0b32d00cb5e6ffc71e3164fa7c4cacff62d`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借助招聘平台向企业 HR 定向投递假求职申请

* **行为序列与强迫交互**：
  1. 攻击者监控 LinkedIn、Indeed.com 与 ZipRecruiter.com 等第三方招聘平台上的真实岗位，锁定日常必须审阅外部附件的企业 HR 与招聘经理作为突破口。
  2. 2022 年拦截的 4 起企业入侵事件中，攻击者伪装求职者发送高度贴合目标企业在招职位的应聘邮件与假简历包（对比 2021 年行动则是向求职者发送以其 LinkedIn 现职位命名的假 Offer 压缩包，如 `"Senior Account Executive — International Freight position"`）。
  3. 自 2023 年 10 月起，攻击者进一步将直接附件投递升级为在鱼叉邮件中附带“个人简历下载主页”外部链接（如虚构求职者 “Ryan Berardi”），借以规避企业邮件网关拦截。
* **真实诱骗原话 / 界面文案**：

> **【2021 年对比变体假 Offer 文件命名】**
> * `"Senior Account Executive — International Freight position"`（译：“高级客户经理——国际货运岗位”，按受害者公开履历定制）
>
> **【原文转述话术】**
> * 伪装成应聘者在招聘平台或邮件中直接联系企业 HR，引导对方点击外部个人主页链接下载与在招岗位匹配的求职简历。

#### 阶段 2：假个人简历主页设置人机验证诱导下载多态压缩包

* **行为序列与强迫交互**：
  1. 招聘人员点击邮件链接后跳转至攻击者搭建的伪造个人简介网站（如 `dtde[.]ryanberardi[.]com`），页面展示模糊头像与个人欢迎语，并放置 hCaptcha 验证框要求访客先勾选确认“非机器人”后再下载简历，用以阻挡自动化安全扫描器。
  2. 完成验证后，浏览器自动下载服务端实时多态生成的 ZIP 压缩包（如 `Ryan Berardi.zip`），每次请求均会产出体积与代码混淆结构完全不同的恶意载体。
* **真实诱骗原话 / 界面文案**：

> **【假简历下载网页实景文案（`dtde.ryanberardi.com`）】**
> * `"Welcome"`（译：“欢迎”）
> * `"I'm Ryan Berardi"`（译：“我是 Ryan Berardi”）
> * `"To download my resume, please verify the captcha."`（译：“如需下载我的简历，请先完成人机验证。”）
> * `"I'm not a robot"`（hCaptcha 勾选框文案，译：“我不是机器人”）

![阶段 2 实景（报告原图）：仿冒求职者个人主页 dtde.ryanberardi.com 要求访客勾选 hCaptcha 验证以下载假简历](../../assets/report_screenshots/p1_perm/arcticwolf-com-9ad2b95394_2f2bcfa3.png)

#### 阶段 3：诱导双击伪装快捷方式（LNK）与合法程序掩护加载

* **行为序列与强迫交互**：
  1. 解压下载的压缩包后，目录内包含一张仅作视觉干扰的图像文件 `g.jpg` 与一个以求职者命名的 Windows 快捷方式 `Ryan Berardy.lnk`（2022 年变体则随包附带无害 PDF 简历作诱饵）；在 Windows 默认隐藏扩展名状态下，受害者易误将其当作简历文档双击打开。
  2. 双击后，恶意快捷方式在前台自动拉起系统自带 `WordPad` 应用程序制造“正在打开简历”的假象，同时在后台利用系统合法工具链（`cmd.exe`、`ie4uinit.exe` 等）从远端获取高度混淆的二阶段脚本，随后落地 `More_eggs_Dropper` 动态库并经 `regsvr32` 与 `msxsl.exe` 接力加载最终 JavaScript 后门，执行后静默删除中间释放器。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 3 实景（报告原图）：解压 Ryan Berardi.zip 后呈现的干扰图片 g.jpg 与伪装简历的快捷方式 Ryan Berardy.lnk](../../assets/report_screenshots/p1_perm/arcticwolf-com-9ad2b95394_b72fb89c.png)

![阶段 3 实景（报告原图）：伪装快捷方式 Ryan - Berardi.lnk 内部嵌套的高度混淆命令参数视图](../../assets/report_screenshots/p1_perm/arcticwolf-com-9ad2b95394_a035be83.png)

#### 阶段 4：主机侦察、加密回连与模块化后门收割

* **行为序列与强迫交互**：
  1. `More_eggs` 后门在受害终端驻留并完成系统指纹采集（包括系统版本、构建号、主机名、用户名、本地 IP 及终端安全软件状态），经对称加密回传至采用匿名代理注册与多级子域隐藏的 C2 服务器（每 3 分钟轮询一次任务）。
  2. 攻击者可通过远控指令在受害主机执行命令、投递额外可执行程序或脚本，并按需加载 `TerraStealer`（窃密）、`TerraPreter`（内存反弹 Shell）、`TerraTV`（劫持 TeamViewer 横向移动）与 `TerraCrypt`（勒索加密）等插件，盗取企业银行账户、邮箱、IT 管理员凭据及商业机密，必要时还可下发自毁指令清理驻留痕迹。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **双层多态与环境绑定解密**：投递服务器每次下载均动态重写 `.lnk` 混淆层与文件体积（约 11.5–11.9 KB）；落地后的 `More_eggs_Dropper` 亦实时多态生成 JavaScript 载荷。载荷采用两层 RC4 加密防护：第一层通过本地穷举 3 字节密钥后缀拉长解密耗时以绕过沙箱超时窗口，第二层则将受害主机名与 `%PROCESSOR_IDENTIFIER%` 拼入密钥，阻断异构分析环境脱离实机进行静态还原。
* **离地执行链（LOLBins）与隐蔽持久化**：整条感染链避免直接运行常规恶意可执行程序，而是串联系统合法工具（由早期 `cmstp.exe` 演进为 `ie4uinit.exe` 配合临时 `.inf`、`regsvr32.exe` 与 `msxsl.exe` 解析脚本 XML）配合注册表启动项与安全软件进程哈希探测实现隐蔽驻留；核心行为横跨初始访问（Initial Access）、防御规避（Defense Evasion）与命令控制（Command-and-Control）三大阶段。
* **端侧防御要点**：企业应对 HR 与招聘岗位强制开启文件扩展名显示并禁用外部压缩包内 `.lnk`/脚本文件直接执行，优先在云端隔离预览求职材料，同时借助 EDR 重点监控办公主机异常调用 `ie4uinit.exe`、`msxsl.exe`、`regsvr32.exe` 等系统代理组件的行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Venom Spider Uses Server-Side Polymorphism to Weave a Web Around Victims - Arctic Wolf](https://arcticwolf.com/resources/blog/venom-spider-uses-server-side-polymorphism-to-weave-a-web-around-victims)
  * [Hackers Spearphish Corporate Hiring Managers with Poisoned Resumes, Infecting Them with the More_Eggs Malware - eSentire](https://www.esentire.com/blog/hackers-spearphish-corporate-hiring-managers-with-poisoned-resumes-infecting-them-with-the-more-eggs-malware)
