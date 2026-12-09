# [事件] QakBot 邮件线程劫持与勒索软件初始访问加载器

* **攻击类型**：商业邮件线程劫持（Email Thread Hijacking）与勒索软件初始访问代理（IAB）投递链（加密压缩包/文档诱饵 → QakBot 加载器 → 内网横向移动与双勒索加密）
* **活跃时间与地区**：2019 春季 – 2022-08（QakBot 活跃逾十年，2019 春爆发邮件线程劫持浪潮并在短暂沉寂后于 2020-06 再度活跃；Black Basta 勒索软件自 2022-02 启动开发、2022-04 公开现身，至 2022-08 仅数月内已攻陷逾 75 家组织，其中前两周即曝光至少 20 家受害者） · 欧美及全球多行业组织（Kroll 案例覆盖媒体、教育与学术界；Unit 42 统计 Black Basta 重点袭击美国、德国、瑞士、意大利、法国、荷兰企业，并在暗网发帖招募澳大利亚、加拿大、新西兰、英国与美国企业访问权限，波及能源农林、制造、公用事业、交通、政府机构、专业咨询、房地产及消费工业等领域）
* **涉事软件与样本**：
  * **初始访问与分发木马**：`QakBot`（又称 `Qbot`，由银行木马演进为勒索软件投递器，曾为 MegaCortex、ProLock、DoppelPaymer、Egregor 及 Black Basta 提供初始访问与内网横向移动能力）
  * **关联勒索家族**：`Black Basta`（又称 `Dark Scorpius`，C++ 跨平台双勒索 RaaS，2022-06 出现面向企业虚拟机的 VMware ESXi 变种；暗网泄露站点 `Basta News`）与 `ProLock`
  * **投递载体与端点伪装工件**：加密 `.zip` 附件（内含恶意 `.doc`、`.pdf`、`.xls`）、VBScript 释放脚本、合法计算器覆盖/劫持伪装（覆盖为 `calc.exe` 及利用 Windows 7 Calculator DLL 搜索顺序劫持）、`regsvr32.exe` 代理加载、邮件窃取暂存目录 `C:\Users\<user>\EmailStorage_<hostname>_<username>_<timestamp>` 及采集日志 `collector_log.txt`
  * **内网对抗与勒索工件**：`Cobalt Strike`、`PsExec`、WMI 工具 `Invoke-TotalExec`、`Mimikatz`、合法远控 `TeamViewer` / `AnyConnect`、防病毒/防火墙批处理脚本（`d.bat`、`defof.bat`、`rdp.bat`、`SERVI.bat`）、`C:\Windows\pc_list.txt`、互斥锁 `dsajdhas.0`、加密参数 `-forcepath`、加密后缀 `.basta`、勒索壁纸与图标 `%TEMP%\Random-letters.jpg` / `Random-letters.ico`、勒索信 `readme.txt`（未在两份原始报告中刊出样本 SHA-256 哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：个人/历史邮箱失陷与本地商业邮件线程全量收割

* **行为序列与强迫交互**：
  1. **初始入侵实例（Kroll 应急响应案例）**：某企业员工在办公电脑上打开个人邮箱，点击了其中的恶意链接并下载运行 QakBot 释放器，导致终端沦陷。
  2. **无差别本地邮件收割**：QakBot 在受感染主机上自动建立隐蔽采集目录 `C:\Users\<user>\EmailStorage_<hostname>_<username>_<timestamp>`，无日期限制、无关键词过滤地抓取本地邮箱中跨度逾三年的数千封历史商业邮件及联系人列表（不采集邮件附件），生成枚举状态日志 `collector_log.txt` 并经外传通道送回攻击者服务器，部分案例随后删除 `EmailStorage` 目录以消除痕迹。
  3. **跨主体持续线程劫持**：即便攻击者已退出原受害内网，仍可利用窃取的真实邮件往来数据库，从被盗账户或攻击者控制的 SMTP 发信端直接回复/转发原对话线程（例如向母公司发送看似源自其子公司员工的回复邮件），借由真实业务语境绕过垃圾邮件与防病毒网关并大幅提升收件人点击率。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（Kroll 邮件线程劫持语境）】**
> * 攻击者不另起新主题，而是直接回复或转发受害企业员工与客户/子公司之间留存数年的历史真实邮件线程，伪装成来自受信任联系人的正常业务续谈，在原有对话串中夹带恶意下载链接或武器化附件。

#### 阶段 2：加密附件投递与多格式文档诱饵交互落地

* **行为序列与强迫交互**：
  1. **压缩包绕过与交互打开（Unit 42 实测）**：在 Black Basta 联合 QakBot 的初始访问链条中，鱼叉钓鱼邮件（或被劫持的回复线程）通常附带**带密码保护的 `.zip` 压缩包**以规避邮件网关静态解压扫描；压缩包内封装伪装为常规办公文件（`.doc`、`.pdf`、`.xls`）的恶意载荷。
  2. **脚本释放与计算器伪装**：受害者解压并触发诱饵文件后，内嵌 VBScript（或恶意宏/载荷）释放并执行 QakBot 核心 DLL；在 Kroll 观测的逃逸阶段，原始恶意可执行文件会被直接覆盖替换为合法 Windows 计算器 `calc.exe`，或利用 Windows 7 Calculator 的 DLL 搜索顺序劫持特性触发持久化加载，并配合 `regsvr32.exe` 代理执行恶意 DLL。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段压缩包密码提示或邮件正文的具体逐字话术。

#### 阶段 3：隐蔽持久化、防御削弱与内网横向接管

* **行为序列与强迫交互**：
  1. **持久化与账户提权**：QakBot 在用户目录及用户/系统注册表配置单元建立计划任务维持驻留；Black Basta 运营商接入后利用 `QakBot` 与 `Cobalt Strike` 维持加密控制通道，创建名为 `temp`、`r` 或 `admin` 的高权限后门账户并加入管理员组，同时部署伪装为正常名称的 Windows 服务与合法远控工具（`TeamViewer`、`AnyConnect`）。
  2. **安全机制瘫痪与侦察**：攻击者运行批处理脚本 `d.bat` 与 `defof.bat` 禁用 Windows Defender，运行 `rdp.bat` 与 `SERVI.bat` 修改系统防火墙放行 RDP 与远程管理流量；同时利用 `Mimikatz` 转储凭据，使用域查询命令及域控上的 `C:\Windows\pc_list.txt` 清单梳理内网目标主机。
  3. **全域横向扩散**：区别于仅将其用于初始落点的其他团伙，Black Basta 同时借助 `QakBot` 自身的蠕虫式内网扩散能力、RDP、`PsExec` 及 WMI 工具 `Invoke-TotalExec` 将勒索载荷批量推送至全网终端与 Linux/VMware ESXi 虚拟化宿主机。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向上机用户的交互话术。

#### 阶段 4：安全模式静默加密、桌面勒索宣示与双勒索曝光施压

* **行为序列与强迫交互**：
  1. **破坏恢复与安全模式加密**：攻击者使用 `sc stop`、`taskkill` 终止业务与安全服务，调用 `vssadmin.exe` 清除卷影副本，并执行 `bcdedit` 强制主机重启进入安全模式以绕过在线终端防护后全盘加密（支持 `-forcepath` 指定目录，默认跳过 `.exe`、`.cmd`、`.bat`、`.com` 等系统关键文件）。
  2. **跳块高速加密与视觉劫持**：Black Basta 以互斥锁 `dsajdhas.0` 防重入，采用 `ChaCha20` 与 `RSA-4096` 组合执行“加密 64 字节、跳过 128 字节”的间断高速加密，并将加密文件重命名为 `.basta`、篡改注册表更换专属黑白立方体图标，同时向 `%TEMP%` 写入图像并通过 `HKCU\Control Panel\Desktop` 强制替换桌面壁纸，在各目录投放勒索信 `readme.txt`。
  3. **暗网羞辱站点二次胁迫**：未按期支付赎金的受害企业名称、业务描述、已公布窃密数据百分比及页面访问量将被挂上 Tor 隐藏服务泄露博客 `Basta News` 公开曝光施压。
* **真实诱骗原话 / 界面文案**：

> **【Black Basta 桌面壁纸、勒索信（`readme.txt`）与暗网论坛贴文真实文案】**
> * 桌面壁纸告警原话：`"Your network is encrypted by the Black Basta group."`（您的网络已被 Black Basta 组织加密。）
> * `readme.txt` 勒索信开篇原话：`"Your data are stolen and encrypted."`（您的数据已被窃取并加密，附带暗网恢复入口与泄密威胁。）
> * **【原文转述话术（暗网招募 IAB 贴文）】**：Black Basta 运营者在暗网论坛公开征集澳大利亚、加拿大、新西兰、英国及美国企业网络权限，宣称以“利润分成”模式收购并变现企业初始访问权限（原文片段：`"We buy and monetize for a share of profits corporate..."`）。

---

### 真实样本静态逆向与代码对抗特征

* **邮件全量收集器与痕迹清理（QakBot）**：恶意模块在受害主机创建命名格式为 `C:\Users\<user>\EmailStorage_<hostname>_<username>_<timestamp>` 的本地暂存区，无过滤抓取三年前及更早邮箱内容并在根目录写入 `collector_log.txt` 统计待外传邮件夹与总量；执行完毕后以合法 `calc.exe` 覆盖原始恶意可执行文件并视情况清理暂存目录。
* **高逃逸跨平台加密引擎（Black Basta）**：基于 C++ 编写同时覆盖 Windows 与 Linux（含 VMware ESXi），内置 `IsDebuggerPresent` 及代码仿真/沙箱检测逻辑；通过 `ChaCha20` + `RSA-4096` 执行 64 字节加密 / 128 字节明文跳过的局部加密算法，在保证文件不可恢复的前提下最大化压缩加密耗时，抢在响应触发前波及更多内网主机。
* **白程序代理与防御脚本矩阵**：综合利用 `regsvr32.exe` 代理加载、Windows 7 Calculator DLL 搜索顺序劫持、`bcdedit` 安全模式引导以及外部批处理脚本（`d.bat`/`defof.bat` 关闭 Defender、`rdp.bat`/`SERVI.bat` 修改防火墙规则）削弱主机防护并维持长期持久化。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [QakBot Malware Exfiltrating Emails for Thread Hijacking Attacks - Kroll](https://www.kroll.com/en/publications/cyber/qakbot-malware-exfiltrating-emails-thread-hijacking-attacks)
  * [Threat Assessment: Black Basta Ransomware (QakBot IAB) - Unit 42](https://unit42.paloaltonetworks.com/threat-assessment-black-basta-ransomware)
