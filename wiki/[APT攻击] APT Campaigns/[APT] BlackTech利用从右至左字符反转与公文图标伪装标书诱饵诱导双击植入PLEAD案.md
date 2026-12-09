# [APT] BlackTech利用从右至左字符反转与公文图标伪装标书诱饵诱导双击植入PLEAD案

* **攻击类型**：APT 鱼叉式网络钓鱼（RTLO 双向字符反转伪装文件名 + 真实失窃公文诱饵欺骗 + 内存模块化远控与云盘窃密）
* **活跃时间与地区**：Shrouded Crossbow 始于 2010 年、PLEAD 始于 2012 年、TSCookie 始于 2015 年，2017 年 2 月—3 月及 2018 年 1 月 17 日前后高频活跃 · 东亚地区（主要针对中国台湾政府机构与私营企业，并波及日本、中国香港的政府承包商、私营化机构及消费电子、计算机、医疗、金融行业） · JPCERT/CC 披露 **21 个** TSCookie 样本与 **1 个** TSCookieRAT 样本哈希、**29 个**关联 C2 域名/IP；Trend Micro 统计被窃机密文件覆盖地址簿、预算、合同、国防、能源、外交、密码清单等 **22 类**敏感文档
* **涉事软件与样本**：
  * **威胁组织**：BlackTech（旗下串联 PLEAD、Shrouded Crossbow、Waterbear 三大行动）
  * **恶意家族与工具**：PLEAD 后门（JPCERT/CC 称为 `TSCookie` 下载器及 `TSCookieRAT` 内存载荷）、`DRIGO` 文档外传工具、Shrouded Crossbow 系列（`BIFROSE`、`KIVARS` 32/64 位、`XBOW`）、`Waterbear` 模块化内存后门
  * **诱饵投递载体与载荷名**：RTLO 伪装文档的可执行安装程序、伴随的真实诱饵文档（`decoy documents`）、针对目标命名的加载器（`{target name}.exe`、`{target name}64.exe`）、同机联动样本 `vmdks.exe` / `cfbcjtqx.dll` / `tpauto.dll`
  * **利用漏洞**：Adobe Flash `CVE-2015-5119`（源自 Hacking Team 泄露的无文件利用）、Microsoft Office `CVE-2012-0158`、`CVE-2014-6352`、`CVE-2017-0199`、Microsoft IIS 6.0 缓冲区溢出 `CVE-2017-7269`
  * **C2 域名与 IP**：共享基础设施 `itaiwans[.]com`、`microsoftmse[.]com`（含 `edu.microsoftmse.com`）、`211[.]72[.]242[.]120`（端口 53 与 443）；JPCERT/CC 披露伪装机构域名 `jpcerts.jpcertinfo.com`、`jpcert.ignorelist.com`、`twnicsi.ignorelist.com`、`twcertcc.jumpingcrab.com`、`ntp.ukrootns1.com`、`office.dns04.com` 及 IP `220.130.216.76`、`60.244.52.29`、`45.76.102.145` 等共计 29 个节点
  * **代表性 SHA-256 哈希**：
    * TSCookie（PLEAD 下载器）：`6d2f5675630d0dae65a796ac624fb90f42f35fbe5dec2ec8f4adce5ebfaabf75`、`cdf0e4c415eb55bccb43a650e330348b63bc3cbb53f71a215c44ede939b4b830`、`17f1996ad7e602bd2a7e9524d7d70ee8588dac51469b08017df9aaaca09d8dd9`、`1fa7cbe57eedea0ebc8eb37b91e7536c07be7da7775a6c01e5b14489387b9ca8`、`e451a1e05c0cc363a185a98819cd2af421ac87154702bf72007ecc0134c7f417` 等共 21 个样本
    * TSCookieRAT（内存远控 DLL）：`2bd13d63797864a70b775bd1994016f5052dc8fd1fd83ce1c13234b5d304330d`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冒充政务机构与借用失陷路由/云盘投递鱼叉诱饵

* **行为序列与强迫交互**：
  1. **冒充政务机构发信投递**：BlackTech 向东亚政企与科技机构发送鱼叉式网络钓鱼邮件，附带恶意附件或云存储服务下载链接。例如 2018 年 1 月 17 日前后，社交媒体披露多起冒充**日本文部科学省（Ministry of Education, Culture, Sports, Science and Technology of Japan）**的恶意邮件，正文附带指向 `TSCookie`（PLEAD）的恶意 URL。
  2. **窃取上游受害者公文再制作诱饵**：攻击者并非一次性直击最终目标，而是先攻陷与最终目标存在业务关联的外围机构，窃取其内部真实公文后，将其直接用作针对下一级核心目标的诱饵文档，大幅提高邮件可信度。
  3. **失陷路由器与 IIS 服务器搭建跳板**：利用路由器扫描工具搜寻脆弱路由器，开启路由器 VPN 功能并将受控主机注册为虚拟服务器，或利用 `CVE-2017-7269`（IIS 6.0）攻陷第三方服务器，作为分发 PLEAD 载荷的 HTTP 服务器或 C2 节点。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段冒充日本文部科学省邮件正文及云盘下载页面的逐字原文（Trend Micro 披露被盗用再包装的诱饵涉及地址簿、预算、合同、公函等真实业务文档主题）。

#### 阶段 2：RTLO 字符反转伪装文件名与伴随诱饵文档诱导双击

* **行为序列与强迫交互**：
  1. **RTLO（从右至左覆盖）扩展名欺骗**：PLEAD 与 Shrouded Crossbow 的安装程序普遍采用 Unicode `right-to-left-override`（RTLO）技术混淆可执行文件名称，配合以目标单位命名的载荷名（如 `{target name}.exe`、`{target name}64.exe`），使文件在资源管理器与邮件附件列表中显示为看似正常的办公文档后缀。
  2. **双管齐下伴随诱饵文档与漏洞文档**：RTLO 伪装安装包通常会附带正常的诱饵文档（`decoy documents`）在用户打开后弹出以麻痹受害者；在部分波次中，攻击者亦结合 Microsoft Office（`CVE-2012-0158`、`CVE-2014-6352`、`CVE-2017-0199`）或 Hacking Team 泄露的 Flash 无文件漏洞（`CVE-2015-5119`）直接触发代码执行。
* **真实诱骗原话 / 界面文案**：原文未披露诱饵文档内的具体正文文字（仅确认文件名称使用 RTLO 字符方向反转混淆技术，且以目标机构名称命名并伴随真实失窃文档作为掩护内容）。

#### 阶段 3：资源节 DLL 内存注入与双阶段 HTTP Cookie 加密拉取 RAT

* **行为序列与强迫交互**：
  1. **资源内嵌加密 DLL 与进程注入**：`TSCookie`（PLEAD 下载器）运行后，从自身资源节解密内嵌 DLL 并直接在内存中加载执行（部分样本会启动新进程并将解密后的 DLL 注入其中）；其配置块经 RC4 加密存储了最多 4 组 C2 主机/端口及代理配置。
  2. **HTTP GET（Cookie 载密）拉取内存加载器**：`TSCookie` 向 C2 的 `/Default.aspx` 发起 HTTP `GET` 请求，将经过两层 RC4 加密（外层密钥为 HTTP `Date` 响应头/请求头字符串，内层首 4 字节基于固定密钥 `0x925A765D` 加密系统特征）的数据写入 `Cookie` 请求头，下载仅在内存中运行的模块加载器（Loader）。
  3. **HTTP POST 下载并纯内存运行 TSCookieRAT**：随后向 `/Default.aspx` 发起 HTTP `POST` 请求下载核心载荷 `TSCookieRAT`（DLL），调用前述 Loader 将其直接加载到内存中运行，全程不落地核心 RAT 文件。在联合行动中，KIVARS、PLEAD 与 Waterbear 还会先后在同一主机协同部署（如先植入 `cfbcjtqx.dll` 和 `tpauto.dll`，数日后叠加 `vmdks.exe`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面文案。

#### 阶段 4：浏览器/Outlook 凭据收割、敏感文档搜刮与 Google Drive 云盘外传

* **行为序列与强迫交互**：
  1. **主机指纹回传与远控指令接收**：`TSCookieRAT` 通过 HTTP `POST` 上报主机名、用户名与操作系统版本，随后通过 HTTP `GET` 接收 C2 下发的明文指令（`0x912`–`0x96E`），执行远控 Shell（`0x934`–`0x936`）、进程模块枚举（`0x930`）、窗口标题采集（`0x96B`）及驱动器/文件操作（`0x953`–`0x95C`）。
  2. **全量浏览器与邮件凭据窃取**：执行命令字 `0x96E`，集中收割受害主机上 **Internet Explorer、Edge、Firefox、Chrome** 浏览器以及 **Outlook** 客户端中保存的账号密码。
  3. **DRIGO 自动化文档扫描与云盘同步回传**：部署专门针对文档的窃密工具 `DRIGO`，全盘搜索包含预算、合同、国防、外交、能源、会议纪要、密码清单等 22 类敏感主题的文件；每个 `DRIGO` 样本均内置绑定攻击者特定 Gmail 账号的 **Refresh Token**，将窃取的机密文件直接上传至关联的 **Google Drive** 账号（部分用于外传的云盘账号同时也是阶段 1 投递 PLEAD 的同一批账号）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面文案。

---

### 真实样本静态逆向与代码对抗特征

* **TSCookie RC4 配置表与双重密钥协议（JPCERT/CC 逆向）**：
  * 配置区自偏移 `0x000` 起支持 4 组 C2 主机/双端口（`Host 1–4`），`0x400–0x484` 为代理配置，`0x500` 为 ID，`0x604` 存储固定 4 字节 RC4 密钥 `0x925A765D`，`0x89C` 为休眠时间。
  * **初始 HTTP GET 信标（`Cookie` 字段作为隐蔽信道）**：
    ```http
    GET /Default.aspx HTTP/1.1
    Cache-Control: no-cache
    Connection: Keep-Alive
    Date: Thu, 18 Jan 2018 10:20:55 GMT
    Pragma: no-cache
    Accept: */*
    Cookie: 1405D7CD01C6978E54E86DA9525E1395C4DD2F276DD28EABCC3F6201ADAA66F55C15352D29D0FFE51BC9D431EB23E8E58959653D9366E372B5CFCC49BB
    User-Agent: Mozilla/4.0 (compatible; MSIE 8.0; Win32)
    Host:[host name]:443
    ```
    （`Cookie` 内容使用 `Date` 头字符串为密钥进行 RC4 加密；前 4 字节为系统信息派生值并由 `0x925A765D` 二次加密，与配置固定值共同拼成 8 字节密钥用于解密服务端返回的 Loader。）
* **TSCookieRAT 指令集（Appendix D 关键远控能力）**：
  * `0x930`：枚举进程与加载模块
  * `0x934` / `0x935` / `0x936`：启动、执行与关闭远程 Shell
  * `0x950` / `0x951`：带窗口或无窗口执行文件
  * `0x954`–`0x95C`：文件列表、大小查询、读取、下载、删除与移动
  * `0x96B`：获取当前窗口标题
  * `0x96E`：从 Internet Explorer、Edge、Firefox、Chrome 与 Outlook 提取保存的密码

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Following the Trail of BlackTech's Cyber Espionage Campaigns - Trend Micro](https://www.trendmicro.com/en/research/17/f/following-trail-blacktech-cyber-espionage-campaigns.html)
  * [Malware TSCookie Analysis - JPCERT/CC](https://blogs.jpcert.or.jp/en/2018/03/malware-tscooki-7aa0.html)
