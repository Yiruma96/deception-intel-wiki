# [事件] Pikabot 邮件线程劫持加载器与国际执法联合打击行动

* **攻击类型**：初始访问与僵尸网络加载器分发（商业邮件线程劫持、恶意广告投毒 · 多阶段 DLL 注入与勒索软件前置投递）
* **活跃时间与地区**：2023 年 2 月首次现身，2023 年 9 月至 12 月（Qakbot 遭打击后）大规模扩张，2024 年 2 月发布新版本并持续活跃至 2024 年 3–4 月，最终于 2024 年 5 月 27–29 日在跨国联合「终局行动（Operation Endgame）」中遭重创 · 面向全球企业受害主机；Sekoia 于 2023 年 2 月至 2024 年 5 月初累计追踪逾 360 个独立 C2 IP（2023 年秋冬季平均每周新增约 20 台，2023 年 12 月 18–23 日受恶意广告波次带动单周激增逾 50 台）；「终局行动」同步打击 IcedID、SystemBC、Pikabot、SmokeLoader、Bumblebee 与 Trickbot，跨 10 国查封逾 100 台服务器、控制逾 2,000 个域名、逮捕 4 名嫌疑人并冻结非法资产。
* **涉事软件与样本**：核心分发团伙 `TA577`（初始访问代理 IAB，几乎独占分发 `Pikabot`，下游对接 `Cobalt Strike`、`Meterpreter` 与 `Black Basta` 勒索软件）；恶意软件 `Pikabot`（分析版本 `1.8.32-beta`，三阶段 DLL 架构）；典型邮件投递载体 `PERFERENDISF.zip` 内嵌 `PERFERENDISF.jar`（SHA-1：`959da0fb174a8e4db238d08a3f5076a2f43c0f25`，含加载类 `hBHGHjbH.class` 与伪装 `.png` 的载荷资源 `163520`，经 `regsvr32.exe` 执行）；2023 年 12 月恶意广告冒充远控工具 `AnyDesk` 投递带签名 MSI 安装包；注入合法进程 `ctfmon.exe`；C2 基础设施以非标准/高端口 Nginx 服务器为主（代表性节点如 `172.234.250[.]178:2222`、`158.220.80[.]167:2967`，JARM 指纹 `21d19d00021d21d21c21d19d21d21dd188f9fdeea4d1b361be3a6ec494b2d2`）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流

* **行为序列与强迫交互**：
  1. **邮件线程劫持钓鱼**：2023 年 2 月至 2024 年 4 月，TA577 持续利用历史往来商业邮件开展线程劫持，在邮件正文嵌入下载链接或直接附带恶意压缩包/文档附件，以高可信度对话上下文降低企业员工戒心。
  2. **搜索引擎恶意广告引流**：2023 年 12 月，攻击者同步启用 Google Ads 恶意广告推广仿冒 `AnyDesk` 官方网站，诱导搜索远控软件的用户访问钓鱼下载页。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导下载与多形态感染链触发

* **行为序列与强迫交互**：
  1. 受害者点击钓鱼链接或打开附件后，触发多样化端侧执行链（涵盖 OneNote 调起 CMD、HTML 走私释放 ZIP、ZIP 内嵌 JavaScript/LNK/HTA/MSI/IMG/ISO/JAR 乃至仿冒 AnyDesk 的签名 MSI 等近二十种变体）。
  2. 以 Sekoia 剖析的 `PERFERENDISF.zip` 活动为例，受害者运行压缩包内的 Java 归档 `PERFERENDISF.jar` 后，内置类将恶意 DLL 载荷提取至临时目录并伪装为 `.png` 扩展名，继而调用系统程序 `regsvr32.exe` 静默加载执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：多阶段内存重构与线程劫持注入

* **行为序列与强迫交互**：
  1. 一阶段 DLL 作为内存解包器，通过动态 API 导入与异或解密重建二阶段 PE 头部、节区、导入表及重定位表，并借助内存反射加载直接执行。
  2. 二阶段加载器执行调试寄存器与分析工具进程黑名单检测，通过分块 Base64 解码与多层 RC4 解密提取核心模块，随后调用系统原生接口创建挂起状态的 `ctfmon.exe` 进程。
  3. 加载器利用直接系统调用将核心载荷写入宿主进程内存，并采用线程执行劫持（修改入口点与线程上下文后恢复运行）激活最终核心模块。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 3 实景（报告原图）：Sekoia 报告披露的 Pikabot 一阶段加载器动态解析 API 与内存解密重构二阶段 PE 头的反编译代码片段](../../assets/report_screenshots/p1_perm/www-sekoia-com-b0cfe5e21c_69e54358.png)

#### 阶段 4：C2 伪装回连与勒索前置收割（及执法打击收尾）

* **行为序列与强迫交互**：
  1. 核心模块校验主机默认语言（仅放过乌克兰与俄罗斯，较早期 CIS 六国清单收窄）并建立互斥体，采集系统、域环境与进程指纹，向非标准端口 C2 节点发送 RC4 加密与字节移位混淆的 HTTP POST 注册请求。
  2. C2 早期通过仿冒 `Slack` 的 TLS 证书及仿冒 `Slack`、`Discord`、`Flock`、`Zoho`、`Fleep`、`Fortinet`、`Twilio` 等科技品牌首页 HTML 伪装通信，后期转为伪随机证书与默认响应；上线后按指令执行命令、枚举进程及注入二阶段 `Cobalt Strike` / `Meterpreter` 或 `Black Basta` 勒索载荷。
  3. 2024 年 5 月 27–29 日，欧美多国执法机构联合 Proofpoint、Sekoia 等安全厂商实施「终局行动」，集中查封核心服务器与域名基础设施，显著中断 TA577 依托 Pikabot 的规模化分发能力。
* **真实诱骗原话 / 界面文案**：

> **【C2 服务器伪装科技品牌网页标题（2023 年 2–5 月用于迷惑流量排查）】**
> * `"Discord | Your Place to Talk and Hang Out"`（Discord | 你的交流与聚会空间）
> * `"Slack is your productivity platform | Slack"`（Slack 是你的效率平台 | Slack）
> * `"Global Leader of Cybersecurity Solutions and Services | Fortinet"`（网络安全解决方案与服务全球领导者 | Fortinet）
> * `"Team Messenger & Online Collaboration Platform – Flock"`（团队即时通讯与在线协作平台 – Flock）
> * `"Zoho | Conjunto de software en la nube para empresas"`（Zoho | 企业云软件套件）

---


![阶段 1 实景（报告原图）：劫持历史邮件线程并附带密码保护 ZIP 附件的钓鱼邮件样本](../../assets/report_screenshots/p1_perm/www-trendmicro-com-166fb920c5_8db91d22.png)

![阶段 1 实景（报告原图）：劫持历史邮件线程并附带伪造 OneDrive 诱饵 PDF 的钓鱼邮件样本](../../assets/report_screenshots/p1_perm/www-trendmicro-com-166fb920c5_ca6c6b73.png)

### 真实样本静态逆向与代码对抗特征

* **三阶段 DLL 分层与 JAR 伪装加载**：初始 JAR 加载器借助合法系统工具 `regsvr32.exe` 装载伪装为图像扩展名的零阶段 DLL；一阶段解包器纯内存重建 PE 重定位表与导入表，为后续直接系统调用的硬编码地址寻址奠定基础。
* **垃圾指令注入与反编译干扰**：二阶段与核心模块广泛插入无意义函数调用及引用特定全局数据区的冗余布尔运算，阻止反编译器自动优化剔除，提高人工逆向成本。
* **SysWhispers2 直接系统调用与动态哈希**：2024 年 2 月版本引入类 `SysWhispers2` 直接系统调用封装机制以绕过 `ntdll.dll` 用户态 EDR 挂钩，同时在核心模块结合 `LdrGetProcedureAddress` 与按样本变化的自定义哈希种子动态解析所需系统函数。
* **基础设施演化与高端口隐匿**：C2 服务器架构与证书字段模式与 Qakbot 高度相似，由早期品牌仿冒演进为伪随机主体 TLS 证书、固定 JARM 指纹与非常规高端口通信，直至跨国联合执法行动实施集中清理。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Proofpoint: Major Botnets Disrupted in Operation Endgame](https://www.proofpoint.com/us/blog/threat-insight/major-botnets-disrupted-global-law-enforcement-takedown)
  * [Sekoia: Pikabot Deep Secrets and Operations](https://www.sekoia.com/blog/pikabot-a-guide-to-its-deep-secrets-and-operations)
* [Trend Micro: Water Curupira Pikabot Thread-Hijacking Campaign](https://www.trendmicro.com/en/research/24/a/a-look-into-pikabot-spam-wave-campaign.html)
* 同案合并归档补充哈希（源自合并前同实例条目 `[事件] Pikabot商业邮件线程劫持加密ZIP与反射注入ctfmon勒索前置链.md`）：`2f66fb872c9699e04e54e5eaef982784b393a5ea260129a1e2484dd273a5a88b`、`555687ca3149e23ee980a3acf578e0572da556cf34c87aecf48596834d6b496f`、`ca5fb5814ec62c8f04936740aabe2664b3c7d036203afbd8425cd67cf1f4b79d`
* [Zscaler ThreatLabz: D-Evolution of Pikabot Modular Loader (2024-02-12)](https://www.zscaler.com/blogs/security-research/d-evolution-pikabot)
* [Elastic Security Labs: PIKABOT, I Choose You! (2024-02-23)](https://www.elastic.co/security-labs/threat-command/pikabot-i-choose-you)
