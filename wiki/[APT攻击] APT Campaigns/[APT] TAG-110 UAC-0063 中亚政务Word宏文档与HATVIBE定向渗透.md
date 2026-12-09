# [APT] TAG-110（UAC-0063）中亚政务 Word 宏文档与 HATVIBE / `.dotm` 启动模板定向渗透事件

* **攻击类型**：APT 定向鱼叉邮件钓鱼（恶意 Word 宏模板 `.dotm` / 嵌入式 HTA 载荷）及面向公网服务漏洞利用（Rejetto HTTP File Server `CVE-2024-23692`）
* **活跃时间与地区**：至少自 2021 年起持续活跃；2024 年 7 月起在野监测覆盖中亚、东亚及欧洲 **11 个国家共 62 家受害机构**（重点波及哈萨克斯坦、吉尔吉斯斯坦、乌兹别克斯坦，以及 2024 年 11 月中亚外交机构）；2025 年 1 月至 2 月针对**塔吉克斯坦**政府、国防、教育与科研机构开展专项钓鱼行动（报告分析截止日 2025-03-24）。关联组织 TAG-110（与 UAC-0063 重叠，CERT-UA 中等置信度关联俄罗斯 APT28 / BlueDelta）。
* **涉事软件与样本**：
  * **恶意家族与工具链**：`HATVIBE`（自定义 HTA 加载器，VBScript 编码与 XOR 加密，借助 `mshta.exe` 计划任务持久化）、`CHERRYSPY` / `DownExPyer`（Python 后门，RSA + AES 加密通信回传）、`LOGPIE`、`PyPlunderPlug`、`RemcosRAT`（关联挂载本地实样）。
  * **2025 年塔吉克斯坦专项 `.dotm` 样本**：
    * `d60e54854f2b28c2ce197f8a3b37440dfa8dea18ce7939a356f5503ece9e5eb7`（文件名 `documents.php`，MS Word 2007+ Macro-Enabled Template `.dotm`，创建于 `2024-12-24 06:47:00 UTC`，首次发现 `2025-01-27 09:18:33 UTC`）
    * `8508003c5aafdf89749d0abbfb9f5deb6d7b615f604bbb11b8702ddba2e365e7`（MS Word 2007+ Macro-Enabled Template `.dotm`，创建于 `2024-12-13 06:18:00 UTC`，首次发现 `2025-02-01 12:04:49 UTC`）
    * 关联历史样本及 IoC 哈希：`6ac6a0dd78d2e3f58e95fa1a20b3ab22b4b49a1ab816dcfb32fd6864e1969ac3`、`6c81d2af950e958f4872d3ced470d9f70b7d73bc0b92c20a34ce8bf75d551609`
  * **关联挂载本地实样**：`Форма претензії.chm.lnk`（`UAC0050-UkrainianClaim-LNK` 家族，Windows 双扩展名 LNK 加载器，SHA-256 `2e7aa640b2da6d9350afba1b8ad0b65bc85ac335dde42f08cd540da8580e2a78`，`22,528` B；本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/UAC0050-UkrainianClaim-LNK_2e7aa640b2da_2e7aa640b2da6d9350afba1b8ad0b65bc85ac335dde42f08cd540da8580e2a78.zip` 及 `payloads/UAC0050-UkrainianClaim-LNK_2e7aa640b2da6d93.lnk`）
  * **C2 基础设施**：
    * 2025 年 `.dotm` 行动 C2：`http://38.180.206[.]61:80/engine.php`、`188.130.234[.]189`
    * 2024 年 HATVIBE / CHERRYSPY 行动 C2 域名：`enrollmentdm[.]com`、`errorreporting[.]net`、`experience-improvement[.]com`、`game-wins[.]com`、`internalsecurity[.]us`、`lanmangraphics[.]com`、`retaildemo[.]info`、`shared-rss[.]info`、`telemetry-network[.]com`、`tieringservice[.]com`、`trust-certificate[.]net`
    * 2024 年 C2 IP：`5.45.70[.]178`、`45.136.198[.]18`、`45.136.198[.]184`、`45.136.198[.]189`、`46.183.219[.]228`、`84.32.188[.]23`、`185.62.56[.]47`、`185.158.248[.]198`、`185.167.63[.]42`、`194.31.55[.]131`、`212.224.86[.]69`
    * 关联 UAC-0050 实样外联域名（已去活）：`hxxp://i-like-hokku[.]co[.]ua/securitycheck[.]exe`、`hxxp://i-like-hokku[.]co[.]ua/sud/dvs[.]exe`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：政务议程与军政公文诱饵投递（初始接触）

* **行为序列与强迫交互**：
  1. **鱼叉邮件投递政务诱饵文档（主路径）**：TAG-110 向中亚、东亚及欧洲的政府部门、外交使团、人权组织及高校科研机构发送鱼叉式网络钓鱼邮件，附件携带伪装或木马化的政府公文（2024 年 11 月集中针对中亚外交机构投递内嵌 HTA 的附件；2025 年 1 月至 2 月转为向塔吉克斯坦目标投递启用宏的 Word 模板 `.dotm` 文件）。
  2. **公网服务漏洞补充入侵路径**：除邮件钓鱼外，TAG-110 亦利用暴露在公网的易受攻击 Web 服务（如 Rejetto HTTP File Server 的 `CVE-2024-23692` 漏洞）直接获取初始访问权限并投递载荷。
  3. **真实诱饵内容贴合敏感事件**：
     * 样本 `d60e5485...`（`documents.php`）首页呈现为一份面向塔吉克斯坦武装力量的官方辐射安全保障通知。
     * 样本 `8508003c...` 首页呈现为一份与塔吉克斯坦首都杜尚别（Dushanbe）选举日程相关的文件，高度贴合区域选举、军事活动等敏感政治周期。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 2025 年塔吉克斯坦专项钓鱼中，样本 `d60e54854f2b28c2ce197f8a3b37440dfa8dea18ce7939a356f5503ece9e5eb7` 文档正文伪装为面向塔吉克斯坦共和国（文中出现简称「РТ」及全称「Республика Таджикистан」）武装力量关于保障辐射安全的通知文件；样本 `8508003c5aafdf89749d0abbfb9f5deb6d7b615f604bbb11b8702ddba2e365e7` 文档正文伪装为首都杜尚别选举日程安排文件（Insikt Group 指出 TAG-110 历史上常直接套用合法官方文件进行木马化改造，但该两份样本的原始公文真伪未能独立核实）。

#### 阶段 2：文档打开与持久化驻留（宏触发 / 计划任务落地）

* **行为序列与强迫交互**：
  1. **2023–2024 年经典路径（嵌入式 HTA / HATVIBE）**：受害者打开携带宏或嵌入式 HTA 的 Word 诱饵文档并允许宏执行后，释放经 VBScript 编码与 XOR 加密混淆的 `HATVIBE` 载荷，由系统代理工具 `mshta.exe` 创建计划任务实现持久化。
  2. **2025 年演进路径（Word STARTUP 全局模板驻留）**：针对塔吉克斯坦的 `.dotm` 样本不再内嵌 HTA 版 HATVIBE 或创建计划任务，而是当受害者打开文档并触发 `Document_Open()` 事件后，宏代码立即使用硬编码密钥 `"gyjyfyjrtjrtjhfgjfrthrtj"` 解除文档保护、隐藏拼写错误并尝试将字体线宽设为 0，随后将自身以启用宏的 XML 模板格式另存至微软 Word 启动目录 `%APPDATA%\Microsoft\Word\STARTUP\<filename>.dotm`。
  3. **每次启动 Word 自动触发 `AutoExec()`**：文件落入 `STARTUP` 目录后即成为 Word 全局模板，此后受害者每次启动 Microsoft Word 时，都会无感自动执行 `AutoExec()` 宏。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段诱导点击“启用内容/启用宏”的具体弹窗提示语或社会工程学图文引导。

#### 阶段 3：环境指纹采集、C2 轮询与后台 VBA 模块注入

* **行为序列与强迫交互**：
  1. **频控与主机指纹收集**：`AutoExec()` 首先读取注册表项 `HKEY_CURRENT_USER\Software\Microsoft\Office\<Version>\Word\Options\LastTime` 核对距上次启动 Word 的时间间隔；若小于 60 秒则终止执行，否则收集**计算机名、用户名、区域（Region）、显示器分辨率、系统语言与系统版本**并封装为 JSON 格式，等待 3 秒后调用 `getInfo()`。
  2. **C2 心跳轮询与回传差异**：`getInfo()` 向 `http://38.180.206[.]61/engine.php` 发送 `Content-type: application/x-www-form-urlencoded` 的 HTTP POST 请求，请求头 `User-Agent` 为样本各自唯一的 Base64 编码 ID，POST 表单格式为 `opamczqwe=&ywalokmsz=`（样本 `d60e5485...` 采用计数循环，仅在每第 10 次 POST 中附带采集信息；样本 `8508003c...` 仅在首次 POST 中发送）。若服务端响应不以 `"%%%%"` 开头，则每隔 10 秒重试一次。
  3. **注册表降权与后台静默 Word 实例化**：当 C2 响应以 `"%%%%"` 开头时，截断前缀并将剩余字符串传入 `start()`，以 `"###"` 为分隔符拆分为字符串数组；结合既往代码复用特征，通过 COM 对象（推测为 `WScript.Shell`）修改注册表 `HKEY_CURRENT_USER\Software\Microsoft\Office\...\Word\Security\AccessVBOM`（允许 VBA 宏访问并修改其他 VBA 工程），再通过另一 COM 对象（推测为 `Word.Application`）在后台静默拉起新的 Microsoft Word 实例、新建文档、写入第二阶段 VBA 模块并在 3 秒后执行。
  4. **HATVIBE 早期回传机制**：在 2024 年使用 HATVIBE 的行动中，载荷通过 HTTP PUT 请求向 C2 服务器上报关键系统指纹信息。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面文案（该阶段均在后台静默运行）。

#### 阶段 4：间谍后门部署与加密数据窃取收割

* **行为序列与强迫交互**：
  1. **核心间谍载荷下发**：基于 TAG-110 历史工具集与 C2 基础设施关联（`38.180.206[.]61` 此前被 Sekoia 确认为 TAG-110 的 HATVIBE C2），成功建立持久化通道后，攻击者可进一步部署第二阶段 VBA 模块及 `CHERRYSPY`（`DownExPyer`）、`LOGPIE`、`PyPlunderPlug` 等定制间谍载荷。
  2. **加密回传敏感政府与科研情报**：`CHERRYSPY` 为基于 Python 的后门程序，使用 **RSA 与 AES 混合加密算法**与 C2 建立加密信道，持续监控受害终端并窃取政府机关、外交部门、人权机构及科研院校的敏感文件与情报，服务于地区政治与安全情势研判。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面文案。

---

### 真实样本静态逆向与代码对抗特征

#### 1. Recorded Future 报告披露的 `.dotm` VBA 核心代码逻辑（`8508003c...` / `d60e5485...`）

* **`Document_Open()` 持久化落地逻辑**：
  * 使用硬编码密钥 `"gyjyfyjrtjrtjhfgjfrthrtj"` 调用文档取消保护接口；
  * 隐藏拼写错误（Hide spelling errors），尝试将字体线宽设为 `0`；
  * 将当前文档自身保存为支持宏的 XML 模板至 `%APPDATA%\Microsoft\Word\STARTUP\<filename>.dotm`，转化为 Word 全局启动模板。
* **`AutoExec()` 指纹采集与执行节流逻辑**：
  * 读写注册表键值 `HKEY_CURRENT_USER\Software\Microsoft\Office\<Version>\Word\Options\LastTime`，若间隔 `< 60` 秒则直接退出，规避沙箱高频重启检测；
  * 将采集到的主机名、用户名、区域、屏幕分辨率、语言、系统版本序列化为 JSON 字符串，延时 3 秒后触发 `getInfo()`。
* **`getInfo()` 与 `start()` C2 通信及 COM 注入逻辑**：
  * `HTTP POST` 目标：`http://38.180.206[.]61/engine.php`；请求头：`Content-type: application/x-www-form-urlencoded`，`User-Agent` 为 Base64 编码唯一标识；载荷字段：`opamczqwe=&ywalokmsz=`；
  * 响应校验魔术前缀：`"%%%%"`（未命中则 `10` 秒轮询），命令分割符：`"###"`；
  * 通过 COM（`WScript.Shell`）改写 `HKEY_CURRENT_USER\Software\Microsoft\Office\...\Word\Security\AccessVBOM`，放开 VBA 工程对象模型访问限制；随后拉起后台 `Word.Application` 注入并延时 3 秒执行二阶段 VBA 模块（与历史样本 `6ac6a0dd78d2e3f58e95fa1a20b3ab22b4b49a1ab816dcfb32fd6864e1969ac3` 存在明确代码重叠）。

#### 2. 关联挂载本地真实样本静态核验（`UAC0050-UkrainianClaim-LNK`）

* **样本基本属性**：原始文件名 `Форма претензії.chm.lnk`（乌克兰语意为“索赔申诉表”），文件大小 `22,528` 字节，文件头魔数 `0x4c000000`（标准 Windows LNK 文件头），SHA-256 `2e7aa640b2da6d9350afba1b8ad0b65bc85ac335dde42f08cd540da8580e2a78`（首次捕获日期 `2024-04-05`，归属乌克兰 CERT-UA 追踪组织 `UAC-0050`）。
* **伪装与静态对抗特征**：
  * 采用 `.chm.lnk` 双扩展名隐藏真实快捷方式后缀，以“法律/税务索赔函”降低收件人警觉。
  * 静态二进制字符串可明确提取 `WindowsPowerShell` 与 `powershell.exe` 系统路径痕迹（可打印字符占比 `0.181`）；由于 LNK 命令行参数在部分字段中常采用 UTF-16 编码存储，离线纯文本静态字符串提取未能直接还原出完整远程下载命令行，处于静态边界之内；情报归档显示其完整投递链条通过隐藏窗口 PowerShell 从已去活域名 `hxxp://i-like-hokku[.]co[.]ua/securitycheck[.]exe` 及 `/sud/dvs[.]exe`（仿冒乌克兰法院 `sud` 与国家司法执行局 `ДВС`）拉取载荷至 `%appdata%` 并植入 `RemcosRAT`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Recorded Future: TAG-110 Targets Asia and Europe](https://www.recordedfuture.com/research/russia-aligned-tag-110-targets-asia-and-europe)
  * [Recorded Future: TAG-110 Targets Tajikistan with Macro-Enabled Docs](https://www.recordedfuture.com/research/russia-aligned-tag-110-targets-tajikistan-with-macro-enabled)
* **真实下载样本**：
  * `UAC0050-UkrainianClaim-LNK`（`Форма претензії.chm.lnk`）：MalwareBazaar 归档 SHA-256 [`2e7aa640b2da6d9350afba1b8ad0b65bc85ac335dde42f08cd540da8580e2a78`](https://bazaar.abuse.ch/sample/2e7aa640b2da6d9350afba1b8ad0b65bc85ac335dde42f08cd540da8580e2a78/)（本地归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/UAC0050-UkrainianClaim-LNK_2e7aa640b2da_2e7aa640b2da6d9350afba1b8ad0b65bc85ac335dde42f08cd540da8580e2a78.zip`；本地解包实样：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/UAC0050-UkrainianClaim-LNK_2e7aa640b2da6d93.lnk`）
