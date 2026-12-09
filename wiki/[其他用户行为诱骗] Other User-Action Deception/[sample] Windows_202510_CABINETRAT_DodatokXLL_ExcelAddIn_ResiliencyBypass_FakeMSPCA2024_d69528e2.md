# [sample] Windows 2025-10 CABINETRAT 乌克兰语附件 Excel XLL 加载项 dodatok.xll（Resiliency 禁用项清除、PNG 隐写与伪造微软 PCA 2024 签名实样 · d69528e2）

* **攻击类型**：其他用户行为诱骗（恶意 Excel `.xll` 原生加载项鱼叉投递、诱饵表格释放掩护、Office 韧性禁用项清除与伪造数字签名块规避 · Initial Access / Execution / Defense Evasion） · 利用高情感关联的乌克兰语军事人员花名册命名附件 `dodatok.xll`（乌语“附件”），在微软拦截互联网宏后诱导受害者于 Excel 安全告警框中手动启用原生 DLL 加载项，并内嵌合法感 `.xlsx` 诱饵表格、反沙箱检测、Excel 禁用项清理及篡改微软签名结构的二阶段可执行文件
* **活跃时间与地区**：2025-10-01（MalwareBazaar 归档首次捕获时间；主 `.xll` PE 编译时间戳 `2025-09-22 13:16:47 UTC`，内嵌 `spreadsheet_xlsx` 文档修改时间为 `2025-09-05T12:39:42Z`） · 面向乌克兰语及军事相关目标群体；原档案未披露具体感染数量与涉案金额
* **涉事软件与样本**：
  * **恶意载体与内嵌组件**：`dodatok.xll`（x64 MinGW-w64 `GCC 12` 编译原生 Excel `.xll` DLL，实测体积 `285,696` 字节，导出入口 `xlAutoOpen` 及全套未剥离符号）；内嵌四组二进制资源对象：
    1. `spreadsheet_xlsx`（`8,880` 字节，SHA-256 `ab3ff2a36a5c34e90b76421e5ee68fc29e5f2b541341fc008e2083d9130d5d6d`，伪装乌克兰军事部队 `A4674` / `А7296` 人员名册诱饵工作簿）
    2. `runner_exe`（`63,272` 字节，SHA-256 `f616d6581acbe9f53317a6482e3efbf28643ce19554db2122f1d1285c0f854a6`，尾部偏移 `41,984` 处拼接伪造/挪用的微软 `WIN_CERTIFICATE` 块 `21,288` 字节，含 `Microsoft Windows Code Signing PCA 2024`、`Microsoft Root Certificate Authority 2010`、`Microsoft Time-Stamp PCA 2010`、`http://office.microsoft.com` 等链条信息，执行 `Resiliency\DisabledItems` 清理与环境校验）
    3. `loader_xll`（`27,648` 字节，SHA-256 `af79b600ad113df92a76bc51c61a9d775b11a146bc8dac326ae22107331443d5`，二阶段持久化 XLL 加载器）
    4. `Office_png`（`120,405` 字节，SHA-256 `e70dd343ea3897409deac26ca2b9dca09209d162e0dfe11e69f119527ffeb0bd`，`2000×1333` PNG 图像末尾 `IEND` 块之后附加 `83,984` 字节加密载荷数据）
  * **恶意家族**：`CABINETRAT` / `CABINETRAT-Excel-XLL`
  * **持久化与系统探测接口**：`schtasks /create /sc hourly /mo 12 /tn "%s" /tr "%s" /f /RL LIMITED /IT`、注册表 `Software\Microsoft\Office\%s\Excel\Resiliency\DisabledItems`、`SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\EXCEL.EXE`、`XLSTART` 自启目录及反虚拟机特征字 `VMware`、`VirtualBox`、`Parallels`、`Hyper-V`、`Microsoft Basic Display`
  * **SHA-256**：`d69528e2b06801383668e3ede868bad6dbad83a89bce0f1818a91c754001a58d`（加密归档包 ZIP SHA-256：`649004749142772e5ec915038ed09e35c31a87a95b1637fa9591fb19272f5a20`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/CABINETRAT-Excel-XLL_d69528e2b068_d69528e2b06801383668e3ede868bad6dbad83a89bce0f1818a91c754001a58d.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/CABINETRAT-Excel-XLL_d69528e2b0680138.xll`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以乌克兰语“附件”文件名绕过互联网宏禁令投递 `.xll`

* **行为序列与强迫交互**：
  1. 在微软对来自互联网的 Office 文档默认禁用 VBA 宏之后，攻击者改用原生 C/C++ 编译的 Microsoft Excel 加载项载体（`.xll`），通过鱼叉邮件等渠道向乌克兰目标投递名为 `dodatok.xll`（乌克兰语“附件”）的样本。
  2. 受害者双击附件触发 Excel 打开时，系统弹出标准 Excel 加载项安全警告框（“已阻止潜在安全隐患 / 对此会话启用此加载项”），诱导受众按常规附件开启习惯点击启用，从而直接触发原生导出的 `xlAutoOpen` 函数执行。
* **真实诱骗原话 / 界面文案**：

> **【外部投递诱饵文件名（原档案记录）】**
> * `"dodatok.xll"`（乌克兰语 `"додаток"` 转写，意为“附件”）

#### 阶段 2：释放并切换打开部队花名册 `.xlsx` 诱饵表格掩护视线

* **行为序列与强迫交互**：
  1. `xlAutoOpen` 执行后，调用内部模块 `SpawnXlsx` 与 `replaceXLLtoXLSX`，从 `.data` 节读取内嵌的正常办公电子表格 `spreadsheet_xlsx`（8,880 字节）并落地打开，同时调用 `deleteme` 清理原始 `.xll` 痕迹，令受害者误以为打开的只是一份普通的业务表格。
  2. 对内嵌 `spreadsheet_xlsx` 的静态解包证实，该诱饵文档（`xl/sharedStrings.xml`，共 62 个去重词条）伪造了一份包含编号、姓名、部队番号（`A4674`、`А7296`）与军衔（`СОЛДАТ`、`молодший сержант`、`капітан` 等）的乌克兰军事人员名单。
* **真实诱骗原话 / 界面文案**：

> **【内嵌诱饵工作簿 `spreadsheet_xlsx` 真实表头与首行样本（提取自本地实样 `xl/sharedStrings.xml`）】**
> * `"№"` | `"П.І.Б."` | `"в/ч"` | `"військове звання"`（乌克兰语：“序号 | 姓名全称 | 军事单位 | 军衔”）
> * `"РУДЕНКО Дмитро Вікторович"` | `"A4674"` | `"СОЛДАТ"`（乌克兰语：“鲁坚科·德米特罗·维克托罗维奇 | A4674 | 士兵”）

#### 阶段 3：反虚拟机探测、清除 Excel `DisabledItems` 禁用表与伪签名辅助执行

* **行为序列与强迫交互**：
  1. 加载项在内部执行反沙箱与反虚拟机环境检测，结合 `enum_disp_dev`（显示设备枚举）、`getsystemfirmwaretable`（固件表）、`global_mem_status` 与 `wine_func` 检测当前宿主是否存在 `VMware`、`VirtualBox`、`Parallels`、`Hyper-V` 或 `Microsoft Basic Display` 虚拟显示驱动特征。
  2. 随后释放并执行内嵌 `runner_exe`（63,272 字节）与持久化二阶段加载器 `loader_xll`（27,648 字节）：`runner_exe` 通过查询 `SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\EXCEL.EXE` 定位 Office 安装路径及版本号，进而枚举并删除 `Software\Microsoft\Office\%s\Excel\Resiliency\DisabledItems` 中的禁用条目，防止因异常退出而被 Excel 自动列入黑名单；同时 `runner_exe` 尾部偏移 `41,984` 字节处拼接了从微软官方文件复制/挪用的 `Microsoft Windows Code Signing PCA 2024` 证书块（21,288 字节），用以欺骗仅扫描证书字符串而未完成完整密码学验签的轻量检测工具。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段向用户展示的附加弹窗文字（上述操作均在后台调用原生 Windows API 静默完成）。

#### 阶段 4：构建 `XLSTART` 与每 12 小时计划任务持久化，解码 `Office_png` 隐写载荷

* **行为序列与强迫交互**：
  1. 样本借助 `WriteAutorunReg`、`RunOnce`、`MicrosoftOffice` / `MicrosoftExcelXLSTART` 路径部署与命令行 `schtasks /create /sc hourly /mo 12 /tn "%s" /tr "%s" /f /RL LIMITED /IT` 建立多路持久化驻留。
  2. 依据导出符号（`Office_png`、`decode_str_pic`、`decode_array_str_pic`、`g_obf_data`）与二进制结构核验，样本将 `Office_png`（`2000×1333` PNG 文件结束标志 `IEND` 后追加 `83,984` 字节密文数据）作为核心容器载体解码释放二阶段 `CABINETRAT` 远控功能（注：具体解密后的 C2 域名/IP 需对 `Office_png` 尾部数据及 `decode_str_pic` 算法进一步动态运行或逆向提取）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **PE 导出符号表、内嵌多阶段载荷布局与反禁用逻辑（提取自本地实样 `d69528e2...xll`）**：
  * 主 `.xll` 样本未进行符号剥离，直接暴露了模块化命名结构及各内嵌载荷精确偏移与哈希（以下仅列出静态逆向确认的符号与结构锚点）：
```text
PE Header         : x86-64 DLL (MinGW-w64 GCC 12 20220819) | 285,696 bytes | Compiled: 2025-09-22 13:16:47 UTC
Outer SecurityDir : offset=0, size=0 (outer .xll itself is unsigned)
Key Exports       : xlAutoOpen, SpawnXlsx, replaceXLLtoXLSX, DropFile, Runner, RunOnce,
                    CreateHourlyTask, WriteAutorunReg, deleteme, decode_str_pic, decode_array_str_pic
Embedded Blobs    :
  ├─ spreadsheet_xlsx (off 0x0bf80,  8,880 B, PK ZIP) -> Decoy Ukrainian Military Roster (unit A4674)
  ├─ runner_exe       (off 0x0e240, 63,272 B, PE64)   -> Appended WIN_CERTIFICATE (off 41984, 21288 B):
  │                                                      Microsoft Windows Code Signing PCA 2024 / PCA 2010
  ├─ Office_png       (off 0x1d980, 120,405 B, PNG)   -> 2000x1333 image + 83,984 B trailing payload after IEND
  └─ loader_xll       (off 0x3afe0, 27,648 B, PE64)   -> Secondary XLL (checkDebuggerFromPEB, decode_str_pic)
Registry & Task   : SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\EXCEL.EXE
                    Software\Microsoft\Office\%s\Excel\Resiliency\DisabledItems
                    schtasks /create /sc hourly /mo 12 /tn "%s" /tr "%s" /f /RL LIMITED /IT
Anti-VM Strings   : VMware | VirtualBox | Parallels | Hyper-V | Microsoft Basic Display
```
* **对抗原理与防御缓解**：
  * **对抗原理**：针对微软封堵网络来源 VBA 宏后的防御缺口，利用 Excel 对原生 `.xll` 加载项的支持，采用“外部诱饵文件替身（`SpawnXlsx`/`replaceXLLtoXLSX`）+ `DisabledItems` 韧性黑名单清理 + MinGW PE 尾部拼接微软真实证书块干扰签名检查 + PNG `IEND` 尾部加密载荷隐写”的组合设计规避静态与沙箱拦截。
  * **防御缓解**：在组织内网对非受信任路径或邮件来源的 `.xll` 加载项实施组策略阻断；对 PE 证书表执行完整 Authenticode 密码学摘要验签而非仅匹配证书颁发者字符串；对 `EXCEL.EXE` 或异常进程删除 `Excel\Resiliency\DisabledItems` 键值、向 `XLSTART` 写入 `.xll` 或调用 `schtasks` 创建定时任务的行为执行阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本归档记录及本地落盘实样静态逆向整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/d69528e2b06801383668e3ede868bad6dbad83a89bce0f1818a91c754001a58d/](https://bazaar.abuse.ch/sample/d69528e2b06801383668e3ede868bad6dbad83a89bce0f1818a91c754001a58d/)（来源池：`live_malwarebazaar`；原始文件名 `dodatok.xll`；捕获日期 `2025-10-01`；家族标签：`CABINETRAT`）
  * **SHA-256**：`d69528e2b06801383668e3ede868bad6dbad83a89bce0f1818a91c754001a58d`（原始加密归档 ZIP SHA-256：`649004749142772e5ec915038ed09e35c31a87a95b1637fa9591fb19272f5a20`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/CABINETRAT-Excel-XLL_d69528e2b068_d69528e2b06801383668e3ede868bad6dbad83a89bce0f1818a91c754001a58d.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/CABINETRAT-Excel-XLL_d69528e2b0680138.xll`
  * **关联本地历史归档路径**：[d69528e2b06801383668e3ede868bad6dbad83a89bce0f1818a91c754001a58d.xll](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/d69528e2b0680138/d69528e2b06801383668e3ede868bad6dbad83a89bce0f1818a91c754001a58d.xll)；[d69528e2b06801383668e3ede868bad6dbad83a89bce0f1818a91c754001a58d.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/d69528e2b06801383668e3ede868bad6dbad83a89bce0f1818a91c754001a58d.zip)
