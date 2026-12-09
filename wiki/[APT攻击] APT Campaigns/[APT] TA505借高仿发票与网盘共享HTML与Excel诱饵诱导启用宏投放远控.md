# [APT] TA505借高仿发票与网盘共享HTML与Excel诱饵诱导启用宏投放远控

* **攻击类型**：经济利益驱动型有组织网络犯罪与大规模鱼叉钓鱼攻击（伪造发票/机票/保险/OneDrive 共享邮件 + 仿冒网盘 HTML 落地页 / `.ISO` 镜像挂载 / Excel 宏诱导“启用内容” + 多阶段加载器投放远控木马）
* **活跃时间与地区**：2019 年 7 月至 2021 年 10 月（2019 年 7—8 月连续发起至少 9 轮行动；2021 年 9 月初以每波数千封起步，9 月底至 10 月放量至数万至数十万封邮件；Trend Micro 于 2019 年 8 月 27 日披露，Proofpoint 于 2021 年 10 月 19 日披露） · 波及欧洲、中东、北美及亚洲多国（2019 年覆盖土耳其、塞尔维亚、罗马尼亚、韩国数千家企业、加拿大、捷克、匈牙利、沙特、阿曼、卡塔尔、印度与美国；2021 年重点打击美国、加拿大及德语区的德国、奥地利金融、制造、政务与多行业企业）
* **涉事软件与样本**：
  * **威胁组织**：`TA505`（部分仿冒 FedEx 投递 `ServHelper` 至中国的行动经宏风格与代码页比对被评估为购买或借用 `ServHelper` 的其他黑产团伙所为）
  * **最终远控家族**：`ServHelper`（Delphi 编写的后门，新增 Vigenère 字符串加密、XOR key `"lol"` C2 通信加密及内存加载指令 `runmem`/`runmemxor`）；`FlawedAmmyy` RAT（基于泄露源码修改的远控，二进制字符串改用 `PopssAdmin`，解密落地名由 `wsus.exe` 改为 `C:\temp\dllhots.exe`）；`FlawedGrace` RAT（C++ 全功能远控，通过 TCP 443 自定义二进制协议通信，配置存储于加密资源、映射内存及注册表）
  * **中间加载器与载体**：`.ISO` 光盘镜像内嵌 `.LNK`（调用 `msiexec`）或 `.NET` 下载器；双层加壳（自定义壳 + UPX）`.DLL` 下载器；`KiXtart` 脚本加载器；`MirrorBlast`（Rebol 脚本加载器，包含 `AudioDriver.exe` 解释器、`AudioDriver.exe.lnk` 与脚本 `image.ico`）；`ReflectiveGnome` 加载器（`dwm-x64.exe` / `dwm-x32.exe` 拉取 `host64_sh.bin` / `host32_pic.bin`）；`Get2` 下载器
  * **仿冒诱饵域名与共享链接**：`cdn03664-dl-fileshare[.]com`（`Employee Update - Covid.xls`）、`cdn-8846-sharepoint-office[.]com`（`CL09302021_00137.xls`、`COVID19_list.xls`、`FP01102021_001.xls`）、`dzikic-my-sharepoint[.]com`（`Manulife_policy.xls`）、`dzikics-my-sharepoint[.]com`（`Employee_Authorization_Form.xls`）；另有非 TA505 团伙使用的 `fedexdocs[.]top` / `fedexdocs[.]icu`（`fedex.doc`）及 `senddocs[.]icu/stelar.exe`
  * **载荷投递与 C2 基础设施**：
    * 2019 年波次：`139[.]180[.]195[.]36/pm2`、`45[.]67[.]229[.]36/p2`、`92[.]38[.]135[.]67/2.dat`（`k1`/`k2`/`km1`/`km2`）、`27[.]102[.]70[.]196/1.dat`、`109[.]234[.]37[.]15:80/j1`、`169[.]239[.]128[.]170/j1`（`jm1`）、`79[.]141[.]168[.]105`、`195[.]123[.]213[.]126`、`195[.]123[.]245[.]185`（`/r1`、`/km`、`/1.dat`）、`185[.]225[.]17[.]5`（`/r1`、`/km`、`/2.dat`）、`92[.]38[.]135[.]99/99.msi`、`185[.]17[.]122[.]220/555.msi`、`159[.]69[.]54[.]146/555.msi`
    * 2021 年波次：Excel MSI 载荷 `155.138.205[.]35`、`95.216.138[.]82`、`194.180.174[.]6`、`185.10.68[.]235`、`185.225.19[.]246`、`172.105.178.119/install[.]msi`、`207.246.101.153/chrome[.]msi` & `setup[.]msi`；KiXtart 载荷与 C2 `155.138.205[.]35/?pool`、`45.79.239[.]23/version.php?data=`、`185.202.93[.]201:80/mlp[.]php`、`185.183.96[.]147/?data=`、`185.176.220[.]198/?data=`、`185.225.19[.]156/`、`192.36.27[.]92/10opd3r_load[.]msi`、`5.188.108[.]40/trehjugdr4et6u[.]msi`；MirrorBlast C2 `139.59.93.223/c[.]php`、`menorukis[.]su`、`fidufagios[.]com`、`feristoaul[.]com`；Shellcode 载荷 `141.164.41[.]231`、`89.44.197[.]46`、`193.42.36[.]110`、`5.149.255[.]14`（`host64_sh.bin` / `host32_pic.bin`）；FlawedGrace C2 `cdn-wfs-nspod[.]com`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借发票、电子机票、保险理赔与共享文件主题群发钓鱼邮件

* **行为序列与强迫交互**：
  1. **2019 年多区域波次**：TA505 针对不同国家行业定制邮件诱饵——向土耳其与塞尔维亚银行发送带 `.ISO` 附件的邮件（使用多种欧洲语言围绕“付款”或“发票”主题）；向数千家韩国企业发送伪装为知名航空公司“已确认电子机票”的 `.ISO` 附件或带宏表格/下载链接的韩语邮件；向罗马尼亚银行发送主题为 `"Fw: copie COC L5H3"` 的 `.ISO` 附件邮件；向沙特、阿曼、卡塔尔政府机构及土耳其高校与政府部门发送金融、紧急保单、发票或员工薪资主题 `.XLS`/`.DOC` 邮件；向加拿大企业发送市场部确认数字主题邮件；向捷克银行发送信贷与资产净值（NAV）划转主题邮件。
  2. **2021 年 9—10 月放量波次**：9 月初期以每波数千封定向瞄准北美（美国、加拿大），冒充法律文书、媒体通稿、情况报告及保险理赔分析师（如 9 月 28 日保险理赔主题邮件）；9 月底至 10 月放量至每波数万至数十万封并扩展至德国、奥地利（含 10 月 13 日德语 OneDrive 共享文件诱饵），邮件主题转为高度泛化的 `"SECUREFILE"`、`"SECURE DOCUMENT"` 与 `"You’ve been sent a secure message"`，滥用 COVID-19、DocuSign、发票、保险及 Microsoft 品牌，附件或正文形式涵盖直接附带 Excel、附带指向 Excel 下载的 HTML 附件、指向落地页的 URL 或直接指向 `.xls` 的下载链接。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼邮件主题（2019 年罗马尼亚及 2021 年 10 月波次原文）】**
> * `"Fw: copie COC L5H3"`（转发：COC L5H3 副本）
> * `"SECUREFILE"`（安全文件）
> * `"SECURE DOCUMENT"`（安全文档）
> * `"You’ve been sent a secure message"`（“您收到了一条安全消息”）
>
> **【原文转述话术（其他多语言波次主题）】**
> * 针对塞尔维亚、沙特、阿曼、卡塔尔、土耳其、韩国、加拿大及捷克的邮件分别采用“付款/发票（payments/invoices）”、“紧急保单（urgent concerns on insurance policies）”、“员工薪资（personnel payroll）”、“知名航空公司确认机票（confirmed flight ticket from a popular airline）”、“市场部数字确认（confirmation of numbers from the marketing department）”、“信贷与 NAV 转账（credit and NAV transfer）”及“德语 OneDrive 共享文件（German-language email using a OneDrive shared file lure）”等本地化业务话术。

#### 阶段 2：仿冒 Microsoft/OneDrive 落地页诱导下载表格或挂载 ISO 镜像

* **行为序列与强迫交互**：
  1. 若邮件未直接携带办公文档，受害者点击邮件内 URL 或打开随附 HTML 附件后，会跳转至高仿 Microsoft 或 OneDrive 等云盘文件托管服务的落地页（域名采用连字符拼接仿冒格式，如 `cdn-8846-sharepoint-office[.]com`、`dzikic-my-sharepoint[.]com`）。
  2. 落地页暗中嵌入 `"IP Logger"` 追踪链接以记录下载者主机 IP 地址，随后向受害者投放伪装为员工新冠更新（`Employee Update - Covid.xls`）、保单（`Manulife_policy.xls`）或员工授权表（`Employee_Authorization_Form.xls`）的 Excel 文件。
  3. 在投递 `.ISO` 镜像的波次中，受害者双击附件自动挂载光盘镜像后，镜像内呈现诱导点击的 `.LNK` 快捷方式或伪装在电子机票中的 `.NET` 下载程序。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（仿冒云盘落地页与下载文件命名）】**
> * 落地页完整仿冒 Microsoft 与 OneDrive 品牌界面（延续 2019 年 11 月至 2021 年 10 月的相同页内代码结构）引导下载；诱饵文件命名为 `"Employee Update - Covid.xls"`、`"COVID19_list.xls"`、`"Manulife_policy.xls"`、`"Employee_Authorization_Form.xls"` 等以契合企业日常办公预期。

#### 阶段 3：端内微软徽标视觉诱骗点击“启用宏”或双击镜像内快捷方式

* **行为序列与强迫交互**：
  1. 在 Excel / Word 载体分支中，文档打开后即展示沿用多年的微软徽标或绿色提示图形诱饵（自 2020 年 9 月至 2021 年 10 月部分表格内图形诱饵完全一致；韩国波次则以韩语界面文案提示），要求用户点击“启用宏”（Enable Macros / Enable Content）以查看内容。
  2. 点击启用宏后，宏脚本通过以下方式启动下一阶段：
     - **2019 年加拿大/韩国波次**：宏创建 Internet Explorer COM 对象访问硬编码网址拉取每行仅含单个数字的纯文本文件，分别使用常量 `106`（加拿大）或 `180`（韩国）做 XOR 解密生成可执行 `.DLL` 写入磁盘运行；或读取嵌入表单控件 `"Tag"` 属性中拼接的命令行，调用 `WScript.Shell.Run` 执行 `C:\Windows\System32\msiexec.exe` 静默下载安装远程 `.msi`（含无效干扰参数 `back=13 error=continue OnLoad="c:\windows\notepad.exe"`）。
     - **2021 年波次**：宏从工作簿属性（`Subject`、`Comments`）或单元格中读取经填充字符、字符串反转轻度混淆的 JScript 下载代码，拉取并运行第一阶段 `.MSI` 安装包。
  3. 在 `.ISO` 镜像分支中，用户双击 `.LNK` 快捷方式直接触发 `msiexec` 从远程 IP 拉取并静默安装 `.MSI`（如 `pm2`、`km1`/`km2`），或直接运行镜像内 `.NET` 下载器拉取 `jm1` 等 `.MSI` 安装包。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（文档端内提示）】**
> * 恶意 Excel / Word 文档在页面中嵌入仿冒 Microsoft 徽标或绿色提示横幅（韩国波次为韩语版本），在界面中要求受害者启用宏（`"The attached document asks the user to enable the macros"` / `"Sample document in Korean asking the user to enable the macros"`）。

#### 阶段 4：多级非主流脚本加载器接力与最终远控木马植入

* **行为序列与强迫交互**：
  1. **2019 年分支（`ServHelper` / `FlawedAmmyy`）**：`.MSI` 包内释放 NSIS 安装器安装 `ServHelper` 后门，或释放双层加壳 `.DLL` 下载器（绕过 `wininet`/`winhttp` API 挂钩，直接利用 Socket API 手工构造 HTTP 请求头拉取 RC4 加密载荷），在内存解密 `FlawedAmmyy` RAT 并落地为 `C:\temp\dllhots.exe` 运行。
  2. **2021 年 9—10 月分支（`KiXtart` → `MirrorBlast` → `ReflectiveGnome` → `FlawedGrace`）**：
     - 第一阶段 `.MSI` 先释放以冷门脚本语言 `KiXtart` 编写的加载器，收集用户域与用户名等基础环境信息后，向 C2 请求下载第二个 `.MSI` 包；
     - 第二个 `.MSI` 释放 Rebol 脚本解释器（如 `AudioDriver.exe`）、`AudioDriver.exe.lnk` 与伪装成图标文件的 Rebol 脚本 `image.ico`（即 `MirrorBlast`）；
     - `MirrorBlast` 继续拉取后续 Rebol 阶段脚本，落地并执行 `ReflectiveGnome` 加载器（`dwm-x64.exe` / `dwm-x32.exe`）；
     - `ReflectiveGnome` 下载下一阶段 Shellcode（`host64_sh.bin` / `host32_pic.bin`）并在内存中释放引爆新版 `FlawedGrace` RAT，经 TCP 443 端口与 `cdn-wfs-nspod[.]com` 建立自定义二进制通信，接收 `target_rdp`、`target_passwords`、`target_module_load`、`target_upload`/`target_download`、`destroy_os` 等远控指令。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（此阶段为后台静默加载与远控通信）。

---

### 真实样本静态逆向与代码对抗特征

* **文档属性藏匿与混淆下载脚本**：2021 年 Excel 宏样本将混淆后的 JScript 下载器参数拆散存放在工作簿元数据属性 `Subject` 与 `Comments` 或单元格中，经简单填充字符剔除与字符串反转后还原出拉取 `.MSI` 的命令行；2019 年韩国波次则将 `msiexec` 命令行字符串隐藏在文档内嵌窗体控件的 `Tag` 属性中，并附带 `back=13`、`error=continue`、`OnLoad="c:\windows\notepad.exe"` 等无实际作用的冗余参数干扰命令行特征检测。
* **冷门脚本语言与伪装扩展名规避**：2021 年放弃以往常用的 `Get2` 下载器，改用 `KiXtart` 与 `Rebol` 两种安全检测规则覆盖较少的脚本解释器构建多跳加载链；`MirrorBlast` 将 Rebol 恶意脚本命名为 `image.ico`，配合 `AudioDriver.exe.lnk` 启动伪装的解释器 `AudioDriver.exe`。
* **二进制与网络层对抗（`ServHelper` & `FlawedAmmyy` & `FlawedGrace`）**：
  * `ServHelper` 在 2019 年迭代版中引入 Vigenère 密码加密二进制字符串、以固定密钥 `"lol"` 对 HTTP C2 报文进行 XOR + URL 编码，并新增 `runmem` / `runmemxor` 指令实现在内存中直接加载与解密执行 DLL 模块。
  * 2019 年 `.DLL` 版 `FlawedAmmyy` 下载器采用自定义壳 + UPX 双层加壳，绕过 `wininet`/`winhttp` 而改用原始 Socket API 自行构造 HTTP 头，并在内存中随机覆写 PE 头的 `Checksum`、DOS 头重定位表地址与可选头 `Checksum`；同时将内部特征字符串由原有 AmmyyAdmin 替换为 `PopssAdmin`。
  * 2021 年新版 `FlawedGrace` 实现字符串加密与 API 调用混淆，并将初始配置存放于加密资源段，运行时同步映射至内存区域与注册表以维持持久化。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Trend Micro: TA505: Variety in Use of ServHelper and FlawedAmmyy](https://www.trendmicro.com/en/research/19/h/ta505-at-it-again-variety-is-the-spice-of-servhelper-and-flawedammyy.html)
  * [Proofpoint: Whatta TA: TA505 Ramps Up Activity, Delivers New FlawedGrace Variant](https://www.proofpoint.com/us/blog/threat-insight/whatta-ta-ta505-ramps-activity-delivers-new-flawedgrace-variant)
