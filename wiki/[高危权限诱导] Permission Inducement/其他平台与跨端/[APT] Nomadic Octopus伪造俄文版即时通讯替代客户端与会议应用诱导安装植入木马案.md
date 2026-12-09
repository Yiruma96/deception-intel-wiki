# [APT] Nomadic Octopus伪造俄文版即时通讯替代客户端与会议应用诱导安装植入木马案

* **攻击类型**：高危权限诱导与定向网络间谍投递（利用热点社交工程诱导手动下载、解压并运行伪装即时通讯客户端 / 鱼叉式邮件宏诱饵文档植入持久远控木马）
* **活跃时间与地区**：2014 年至 2018 年 10 月（ESET 首次检测到样本在 2015 年，邮件活动可追溯至 2016 年 12 月，首批外传归档文件时间戳为 2016-03-13 18:30 GMT；伪装 Telegram 样本编译于 2018-03-18、发现于 2018-04，报告发布于 2018-10） · 中亚前苏联加盟共和国（以哈萨克斯坦等俄语区为主）及阿富汗 · 目标涵盖外交机构、地方政府与哈萨克斯坦政治博主；ESET 在其文件共享外传节点中统计到共 280 个压缩归档（总计约 16 GB 压缩数据，最大单包约 770 MB），Kaspersky 追踪到 DustSquad 至少四起涉及定制 Android 与 Windows 恶意软件的定向行动（本案公开技术报告重点剖析 Windows 平台 Octopus 样本）
* **涉事软件与样本**：
  * **威胁组织与家族**：DustSquad / Nomadic Octopus（Kaspersky 检测名：`Trojan.Win32.Octopus.gen`，基于 Delphi 编写，版本标识 `"vr":"2.0"`）
  * **伪装载体与释放文件**：
    * 投放压缩包：`dvkmailer.zip`（MD5：`979eff03faeaeea5310df53ee1a2fc8e`）
    * 伪装启动器：`Telegram Messenger.exe`（MD5：`664a15bdc747c560c11aa0cf1a7bf06e`，PE 时间戳 `2018.03.18 21:34:12 (GMT)`，Embarcadero Delphi 2.25 链接器）
    * 网络模块：`TelegramApi.dll`（MD5：`87126c8489baa8096c6f30456f5bef5e`，PE 时间戳 `2018.02.06 11:09:28 (GMT)`，实为独立 PE 可执行文件而非 DLL；持久化拷贝至启动目录并重命名为 `Java.exe`）
    * 附属组件：`CsvHelper.dll`（MD5：`d6e813a393f40c7375052a15e940bc67`，合法 .NET CSV 解析库）、`Settings.json`（MD5：`d41d8cd98f00b204e9800998ecf8427e`，空文件）；另配合使用密码转储工具 `fgdump`
  * **其他关联样本 MD5（2017–2018 活跃样本）**：`ee3c829e7c773b4f94b700902ea3223c`、`38f30749a87dcbf156689300737a094e`、`6e85996c021d55328322ce8e93b31088`、`7c0050a3e7aa3172392dcbab3bb92566`、`2bf2f63c927616527a693edf31ecebea`、`d9ad277eb23b6268465edb3f68b12cb2`（另有 20 个早期历史样本 MD5 见报告 IoC 清单）
  * **一阶段硬编码商业主机 IP（部署 `d.php`）**：`185.106.120.27`、`204.145.94.10`、`185.106.120.240`、`204.145.94.101`、`5.188.231.101`、`103.208.86.238`、`5.8.88.87`、`103.208.86.237`、`85.93.31.141`、`104.223.20.136`（早期 IP 含 `148.251.185.168`、`185.106.120.46`、`185.106.120.47`、`46.249.52.244`、`5.255.71.84`、`5.255.71.85`、`88.198.204.196`、`92.63.88.142`）
  * **二阶段 C2 域名（由 `d.php?servers` 下发，运行 `i.php`）**：`porenticofacts.com`、`certificatesshop.com`、`blondehairman.com`、`latecafe.in`、`hovnanflovers.com`（早期域名含 `giftfromspace.com`、`mikohanzer.website`、`humorpics.download`、`desperados20.es`、`prom3.biz.ua`）
  * **辅助文件中转/外传站点**：`http://php-studia.ru/upload/`（已失效）、`http://www.fayloobmennik.net/`（`www.fayloobmennik.net/files/save_new.html`）、`http://uploadsforyou.com/download/`、`http://uploadsforyou.com/remove/`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借通讯封禁热点与鱼叉诱饵实施定向接触与投递

* **行为序列与强迫交互**：
  1. 攻击者（DustSquad / Nomadic Octopus）长期锁定中亚俄语区外交机构、地方政府与哈萨克斯坦政治异见人士/博主。Kaspersky 遥测表明该组织此前还曾通过定制 Android 与 Windows 恶意软件开展过四起定向行动，并在历史活动中使用过带有恶意宏（Malicious Macro）的鱼叉式钓鱼邮件（Spear phishing）与诱饵文档（Decoy document）。
  2. 2018 年 4 月发现的变体中，攻击者借**哈萨克斯坦可能封禁 Telegram** 的社会热点，将恶意投放包 `dvkmailer.zip` 包装为面向政治反对派的「替代通讯软件」（alternative communication software for the political opposition）进行社会工程投递（Kaspersky 指出无法确认该具体样本的初始分发渠道，但明确其依赖社会工程，且该团伙既往主要采用鱼叉钓鱼邮件传播）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者利用哈萨克斯坦可能封禁 Telegram 的局势，将该恶意投放器伪装为面向政治反对派的替代通讯软件（"pretending to be Telegram Messenger with a Russian interface" / "alternative communication software for the political opposition"），诱骗目标下载压缩包 `dvkmailer.zip` 并解压运行其中的俄文界面程序 `Telegram Messenger.exe`。

#### 阶段 2：诱导目标手动解压并启动无实际通讯功能的俄文伪装客户端

* **行为序列与强迫交互**：
  1. 目标下载并解压 `dvkmailer.zip`，目录内包含 `Telegram Messenger.exe`、`TelegramApi.dll`、`CsvHelper.dll` 及空文件 `Settings.json`。
  2. 目标双击运行带有俄文图形界面的 `Telegram Messenger.exe`（Delphi VCL 窗体应用，体积约 2.6 MB、含约 12,000 个运行时库函数）。
  3. 界面提供看似可用于批量发信/通讯的控件（选择群发文件与群发日期的按钮和日历选择器），但「发送」按钮实际没有任何事件响应逻辑，软件本身并不存在任何合法对应实体，仅作为空壳伪装前端诱导用户执行。
* **真实诱骗原话 / 界面文案**：

> **【恶意客户端界面控件文案（原文英文转述界面标签）】**
> * 发送按钮：`"Send mailing"`（报告注明该按钮无实际事件处理函数，点击不执行任何通讯发送）
> * 文件选择控件：弹出资源管理器窗口用于选择 `"mailing file"`（群发文件）
> * 日期选择控件：弹出日历控件用于选择 `"mailing date"`（群发日期）

#### 阶段 3：窗体构造前静默释放网络后门至启动目录并注册持久化

* **行为序列与强迫交互**：
  1. **早于任何用户界面交互**：在目标双击启动 `Telegram Messenger.exe` 时，程序在窗体构造函数 `FormCreate()` 内即优先执行恶意逻辑（不等待用户点击界面按钮）。
  2. `FormCreate()` 检测同目录下是否存在 `TelegramApi.dll`；若存在，则将该伪装成 DLL 的独立 PE 文件复制到系统启动目录（Startup directory）并重命名为 `Java.exe`（同时亦利用系统注册表实现基础自启动持久化），随即启动该网络模块进程。
  3. 网络模块首次运行时清理用户临时目录中匹配 `1?????????.*` 命名模式的文件，并在 `Application Data` 目录下创建 `.profiles.ini` 用以存储运行日志。

![阶段 3 实景（报告原图）：Kaspersky 披露的 dvkmailer.zip 与 Telegram Messenger.exe 在 FormCreate() 中将网络模块持久化为 Startup 目录下的 Java.exe 并启动控制通信的流程示意图](../../assets/report_screenshots/p1_perm/securelist-com-0fd8542d2e_0c6bcbe8.png)

* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：两级 C2 寻址、主机指纹采集与文档压缩窃密外传

* **行为序列与强迫交互**：
  1. **一阶段 C2 引导**：网络模块内置多个分处不同国家的商业主机硬编码 IP，通过 HTTP GET 请求 `d.php?check` 校验连通性（返回 JSON `"ok"`），随后请求 `d.php?servers` 获取二阶段真实 C2 域名。
  2. **主机信息采集与指纹生成**：网络模块调用 `WMIC.exe` 采集计算机名、系统安装日期与磁盘分区映射关系并拼接计算 MD5 作为受害者唯一 `id`（同时在样本内硬编码有 32 位受害者 `id` 校验），收集所有固定驱动器盘符与容量、用户名、Windows 目录与主机 IP 等环境信息，封装为 JSON（含版本号字段 `"vr":"2.0"` 与阶段序号 `"act":0`），经 Base64 编码后通过 HTTP POST 发送至二阶段域名的 `/i.php?query=` 接口。
  3. **指令接收与窃密收割**：C2 返回 JSON（如 `{"rt":"30"}`）指示下一阶段通信，并下发远控指令，包括上传/下载文件、截取屏幕截图以及在主机上搜索 `*.rar` 归档文件；此外该组织配合使用 `fgdump` 导出本地口令，并使用 Delphi 第三方库（TurboPower Abbrevia）压缩收集的敏感文档（`doc`、`docx`、`xls`、`xlsx`、`rtf`、`txt`、`pdf`、`jpg`），按会话时间戳命名（如 `1538665200.tmp`）上传至 `fayloobmennik.net`、`php-studia.ru` 或 `uploadsforyou.com` 等第三方网盘/文件托管站点。

![阶段 4 实景（报告原图）：Kaspersky 披露的 Octopus 网络模块两阶段 PHP 控制协议交互图（硬编码 IP 上的 d.php 获取 C2 域名，再向域名上的 i.php 上报指纹与接收指令）](../../assets/report_screenshots/p1_perm/securelist-com-0fd8542d2e_7b0c4c13.png)

* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Delphi VCL 启动器事件钩子与空壳 UI 设计**：
  `Telegram Messenger.exe` 基于 Embarcadero Delphi 2.25 构建，除约 12,000 个框架/VCL 库函数外，仅包含 3 个开发者自定义窗体事件函数：
  * `FormCreate()`：在用户任何界面操作前作为构造函数运行，检查同目录 `TelegramApi.dll`，将其拷贝至启动目录为 `Java.exe` 并启动；
  * `Button1Click()`：仅弹出文件浏览器对话框选择 `"mailing file"`；
  * `DateTimePicker1Click()`：仅弹出日历控件选择 `"mailing date"`；
  * 界面上的 `"Send mailing"` 按钮未绑定任何事件处理器，使诱饵软件外观具备通讯/群发工具形态而实质为空壳。
* **WMI 主机指纹采集命令与双层 HTTP/JSON 协议**：
  * 网络模块依次执行以下三条 `WMIC.exe` 命令，将返回字符串拼接后计算 MD5 作为受害者唯一 `id`：
    ```text
    C:\WINDOWS\system32\wbem\WMIC.exe computersystem get Name /format:list
    C:\WINDOWS\system32\wbem\WMIC.exe os get installdate /format:list
    C:\WINDOWS\system32\wbem\WMIC.exe path CIM_LogicalDiskBasedOnPartition get Antecedent,Dependent
    ```
  * C2 通信复用开源库 The Indy Project（HTTP/JSON 通信）与 TurboPower Abbrevia（数据压缩），协议端点与响应格式如下：
    * `GET /d.php?check` → JSON `"ok"`
    * `GET /d.php?servers` → JSON 目标 C2 域名
    * `GET /i.php?check=` → JSON `"ok"`
    * `POST /i.php?query=`（Base64 编码 JSON，含 `"vr":"2.0"`、`"act"` 阶段号）→ 返回 `{"rt":"30"}` 或下发文件上传/下载、屏幕截图、`*.rar` 搜索等指令。
* **ESET 逆向披露的外传命名与口令特征**：
  * 文件共享站点外传归档以会话 Unix 时间戳（`SessionTime`）命名，例如 `10/04/2018 @ 3:00pm (UTC)` 对应 `1538665200.tmp`、`10/04/2018 @ 3:30am (UTC)` 对应 `1538623800.tmp`。
  * 攻击工具口令生成逻辑基于 Delphi 随机函数实现，ESET 报告中披露的工具硬编码密码为 `iM2d$xP(84Y!YV49uFO@kJm5O&2l5AFs`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Octopus-infested seas of Central Asia - Kaspersky Securelist](https://securelist.com/octopus-infested-seas-of-central-asia/88200)
  * [Nomadic Octopus: Cyber espionage in Central Asia - ESET Research](https://virusbulletin.com/uploads/pdf/conference_slides/2018/Cherepanov-VB2018-Octopus.pdf)
