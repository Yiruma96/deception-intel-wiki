# [事件] Gootloader SEO投毒仿冒商业法律协议模板致超2800万美元勒索赎金

* **攻击类型**：搜索引擎优化投毒（SEO Poisoning）结合高仿问答论坛诱导下载执行恶意脚本（伪装法律合同与行业协议模板分发载荷并导入勒索软件）
* **活跃时间与地区**：2020 年至 2026 年持续活跃（Trend Micro 2023 年 1 月披露针对澳大利亚医疗行业的活跃战役；FBI IC3 于 2026 年 11 月 16 日发布联合预警，截至 2026 年 10 月统计） · 主要针对美国及欧美法律界（执业律师、企业法务、律所合伙人、诉讼与隐私团队、法律运营人员、总法律顾问及法律科技决策者），并扩展至澳大利亚医疗行业（布里斯班等城市医院、护理与助产协议搜索人群） · 截至 2026 年 10 月，FBI 共识别逾 1,000 个被入侵 WordPress 站点与 216 个由 Gootloader 管理员控制的域名，累计引发超 2,800 万美元勒索软件赎金损失
* **涉事软件与样本**：恶意加载器框架 `Gootloader`（又称 `Gootkit loader`）；涉事被入侵 WordPress 站点（如 `bip.podkowalesna[.]pl/xmlrpc.php`、`blog.ddlab[.]net/xmlrpc.php`、`covid19.gov[.]gd/xmlrpc.php`、`www.slimdiet[.]eu/content.php` 等 20 余个披露 C2/中继端点）；诱饵脚本示例 `How_to_sign_a_letter_on_behalf_of_a_company (jpwri).js`、`Object Relations.js`（SHA-256: `6d549cd0b623f5623bb80cc344f6b73962d76b70a7cbd40ca8f1d96df7cce047`，检测名 `Trojan.JS.DOWNLOADER.AC`）；滥用合法程序 `msdtc.exe`（实为重命名的正常 VLC Media Player）、`dllhost.exe`、`wabmig.exe`；恶意侧载组件 `libvlc.dll`（SHA-256: `7c2ea97f8fff301a03f36fb6b87d08dc81e948440c87c2805b9e4622eb4e1991`，检测名 `Trojan.Win64.COBEACON.SWG`）；后渗透工具 `PSHound.ps1`（SHA-256: `a9d2a52e418f5cc9f6943db00a350a5588c11943898d3d6d275e1b636b3cd7c8`，检测名 `HackTool.PS1.BloodHound.C`）、`so.ps1` / `soo.ps1`（SHA-256: `57af5c9f715d5c516e1137b6d336bff7656e1b85695fff4c83fc5a78c11fdec6`，检测名 `Trojan.PS1.POWLOAD.TIAOENO`）；Cobalt Strike C2 IP `193[.]106[.]191[.]187`；备用云端外传站点 `bashupload.com`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：WordPress 入侵与精准 SEO 投毒引流

* **行为序列与强迫交互**：
  1. 攻击者批量扫描并利用失窃凭据入侵逾 1,000 个存在漏洞插件或主题的 WordPress 站点（重点探测 `xmlrpc.php`），向网站注入伪造文章、评论路径、隐藏关键词链接（如 `<div id="aaeetce">` 列表）及修改后的 JavaScript 文件，并将这些站点改造为诱饵页、重定向器或中继节点。
  2. 攻击者专挑低竞争度但高精准度的长尾搜索短语实施 SEO 投毒：针对欧美法律从业者投放司法管辖区特定合同条款、法律定义与合规问题；针对澳大利亚医疗行业则围绕 `"agreement"` 搭配 `"hospital"`、`"health"`、`"medical"`、`"enterprise agreement"`、`"nursing"`、`"midwifery"` 及布里斯班等地名和医疗机构名称污染 Google 搜索首页。
  3. 当律师、企业法务或医疗机构人员在搜索引擎检索专业协议模板时，受污染的链接会紧邻官方或合法资源出现在搜索结果第一页。
* **真实诱骗原话 / 界面文案**：

> **【Google 搜索投毒结果标题示例】**
> * `"Enterprise Agreement"`（直译：企业劳资协议）
> * `"Nursing and Midwifery Enterprise Agreement"`（直译：护理与助产士企业协议）
>
> **【隐藏 SEO 诱饵关键词及法律问答检索短语示例】**
> * `"Zoning Government Definition"`（直译：分区规划政府定义）
> * `"Why Should Legal Drinking Age Be 21"`（直译：为什么法定饮酒年龄应为 21 岁）
> * `"Which of the Following Best Describes the Concept of Legal Jurisdiciton"`（直译：以下哪项最准确描述法律管辖权概念）
> * `"How_to_sign_a_letter_on_behalf_of_a_company"`（直译：如何代表公司签署函件）

![阶段 1 实景（报告原图）：Google 搜索"enterprise agreement"命中的 SEO 投毒结果页，红框标出被入侵网站发布的仿冒医院及护理劳资协议链接](../../assets/report_screenshots/p1_perm/www-trendmicro-com-ee8754f67e_b9330dbc.png)

#### 阶段 2：TDS 分流与高仿论坛诱导下载恶意 ZIP 压缩包

* **行为序列与强迫交互**：
  1. 受害者点击搜索结果页上的被入侵站点链接后，流量分发系统（TDS）根据来访国家/地区、来源页（Referrer）、Cookie 与 IP 地址实施地理围栏过滤与反分析检测——仅对真实搜索引擎跳转访客展示高仿问答论坛界面，而对直接访问或复访同一 URL 的分析人员则切换显示普通 SEO 堆砌文本。
  2. 高仿论坛页面伪装成同行讨论与文档分享社区，将压缩包命名与受害者搜索的关键词高度对齐（关键词间以空格或下划线分隔，ZIP 文件末尾附带括号内的 5 位随机数字，内含的 `.js` 文件末尾附带括号内的 3 或 5 位字母，如 `How_to_sign_a_letter_on_behalf_of_a_company (jpwri).js`），诱导用户点击下载所谓“协议模板”。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（页面以仿冒论坛帖子及与搜索词完全匹配的下载链接命名诱导点击）。

#### 阶段 3：诱导解压执行恶意 JS 与延迟持久化驻留

* **行为序列与强迫交互**：
  1. 受害者在 Windows 终端下载并解压 ZIP 包，双击运行伪装成协议文档的混淆 JavaScript 文件（文件体积常被刻意填充至约 50 MB 字符以干扰安全产品处理与分析）。
  2. 初始 JS 通过 Windows Script Host（`wscript.exe`）执行后，在 `AppData\Roaming` 目录下释放第二阶段混淆脚本（如 `Object Relations.js`），并创建以目标机构名称命名的计划任务，通过 Windows 8.3 短文件名格式（如 `wscript.EXE OBJECT~1.JS`）实现开机/定时持久化。
  3. 计划任务经 `wscript.exe → cscript.exe → PowerShell` 链条触发后，从内置的约 10 个被入侵 WordPress `xmlrpc.php` 候选 URL 中随机轮询回连 C2（每日约访问 2 次），并刻意维持数小时至两天的静默等待期，将初始感染与后续载荷投递拆分为独立阶段以规避沙箱关联。

![阶段 3 实景（报告原图）：Trend Micro 绘制的 Gootkit loader 9 步完整感染时序图（投递、安装持久化与延迟等待、DLL 侧载及后渗透进程注入）](../../assets/report_screenshots/p1_perm/www-trendmicro-com-ee8754f67e_1829be26.png)

* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（脚本由用户双击触发后在系统后台经 WSH 与 PowerShell 静默运行）。

#### 阶段 4：合法工具侧载、凭据收割与勒索软件导入

* **行为序列与强迫交互**：
  1. 延迟期结束后，C2 下发第二阶段载荷：将合法签名的 VLC Media Player 重命名为 `msdtc.exe`（冒充 Windows 系统组件）并同目录释放恶意 `libvlc.dll`，通过 DLL 侧载加载 Cobalt Strike 信标（通信 C2 为 `193[.]106[.]191[.]187`），随后向合法系统进程 `dllhost.exe` 与 `wabmig.exe` 执行内存进程注入。
  2. 在权限提升与防御绕过阶段，攻击者采用尾随空格伪装路径（模拟受信任目录）配合自动提权可执行文件（`easinvoker.exe`）实施 UAC 绕过及内存反射加载，并下发 `PSHound.ps1` 与 `so.ps1` 探测内网活动目录与 SMB/LDAP 端口（389、445、3268），在内存中转储 Kerberos 哈希至 `krb.txt`。
  3. 最终攻击者依托已建立的加密代理通道横向移动至域内核心资产并外传敏感数据（包括经由 C2 或云存储站点 `bashupload.com` 上传），随后接入勒索软件团伙实施全网加密勒索，累计造成逾 2,800 万美元赎金支付损失。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **网页端 SEO 注入与反分析分流**：在被入侵 WordPress 站点中向合法 JavaScript 工具库随机位置插入恶意函数，并嵌入 `<div id="aaeetce">` 样式的隐藏关键词回链列表；结合 Referrer 与访客 Cookie 校验，仅对特定来源及地区目标返回恶意下载页，复访同一 URL 则降级呈现静态 SEO 填充文本。
* **超大体积混淆 JS 与三段式链式拉起**：恶意 `.js` 载荷体积填充至约 50 MB 以对抗扫描器截断；内部多层匿名函数混合随机大小写字母及管道符打乱重组可执行字符串；持久化计划任务采用 Windows 8.3 短文件名调用 `wscript.exe`，经 `wscript.exe → cscript.exe → PowerShell` 链式解码后内存执行，并利用数小时至两天的 C2 等待窗口阻断动态行为沙箱归因。
* **白加黑 DLL 侧载与无文件内存对抗**：利用带有效签名的合法播放器重命名为系统服务名 `msdtc.exe` 侧载未签名恶意 `libvlc.dll`，再注入 `dllhost.exe` 与 `wabmig.exe`；结合受信任路径空格伪装绕过 UAC 与内存修补检测，规避磁盘静态查杀。
* **战略级映射归类**：主要对应初始访问与脚本执行、防御规避与提权侧载、凭据窃取与勒索横向移动三大高阶战术阶段。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [FBI IC3 CSA 261116: Gootloader SEO Poisoning (PDF)](https://www.ic3.gov/CSA/2026/261116.pdf)
  * [Trend Micro: Gootloader Active Targeting Analysis](https://www.trendmicro.com/en/research/23/a/gootkit-loader-actively-targets-the-australian-healthcare-indust.html)
