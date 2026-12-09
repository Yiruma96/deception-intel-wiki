# [sample] Windows 2026-12 VIPKeylogger 西语信息核查 4.98 MB JS：塞尔维亚语哥特花体、Emoji Tokenizer 膨胀与末尾截断实样（c2619dc2）

* **攻击类型**：其他用户行为诱骗（西语商务/政务信息核查命名 JScript 社工投递、非 BMP 字符 Tokenizer 膨胀对抗与嵌入式 Lua VM 载荷释放 · Initial Access / Defense Evasion）
* **活跃时间与地区**：2026-12-03 首次捕获（MalwareBazaar 归档，情报标签 `js, VIPKeylogger`） · 依据原样本归档记录，投递诱饵面向西班牙语收件人（注释与死代码填充使用塞尔维亚语西里尔文与数学哥特体）；具体发案数、感染量与涉案金额未披露
* **涉事软件与样本**：记录原始投递文件名 `SOLICITUD DE INFORMACIÓN 3– DICIEMBRE DE 2026.JS`（纯文本 JScript，本地实样体积 `4,985,952` 字节 / `4,949,444` UTF-8 字符，文件头魔数 `0x2f2a200d` 即 `/* \r\n`；脚本内含 `2,550` 段块注释且尾部载荷赋值处于未闭合截断状态） · 恶意家族情报标注 `VIPKeylogger` / `VIPKeylogger-CaaS-JS` · 内嵌解密子载荷（释放路径 `%USERPROFILE%\fgklbMU`）：`693,686` 字节混淆 Lua VM 脚本（SHA-256：`1745d4c2245f38a34b7c6a2c51911d2aa42ad3d30b2d0c6dc2c0dba9eb639346`） · 脚本声明目标路径：`%USERPROFILE%\UMbLkgf.exe`、`%USERPROFILE%\lua51.dll`、`%USERPROFILE%\UMbLkgf.mui` · 样本 SHA-256：`c2619dc228b02a140bdd6dda5d8246ebfc73738c67f82e9e5ed3494e0cc47642`（MD5：`92f3d880e3100d515a9f9bbefdc579e1`；加密归档 ZIP SHA-256：`7502ccf04ffc6bd97b76bf98e9699f9934e32e2ee72715a9feb1554a75930344`，MD5：`483ca0ea32b1590d18627afd80858fee`，体积 `2,367,370` 字节） · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/VIPKeylogger-CaaS-JS_c2619dc228b0_c2619dc228b02a140bdd6dda5d8246ebfc73738c67f82e9e5ed3494e0cc47642.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/VIPKeylogger-CaaS-JS_c2619dc228b02a14.js`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：西语“信息核查申请”命名 JScript 附件投递

* **行为序列与强迫交互**：
  1. 依据原样本归档与 MalwareBazaar 收录情报，攻击者以商务/政务“信息核查申请”为主题向目标投递命名为 `SOLICITUD DE INFORMACIÓN 3– DICIEMBRE DE 2026.JS` 的近 `5 MB` JScript 附件，诱导收件人双击经 Windows Script Host（`wscript.exe`）打开运行。
  2. 本地 `.js` 实样为纯脚本文件，内部不包含任何假密码输入框、钓鱼网页表单或面向终端用户的弹窗提示语；该文件名诱饵信息源自归档元数据记录，解包后的样本字节本身仅保存代码及注释，未记录外部投递邮件正文。
* **真实诱骗原话 / 界面文案**：（投递邮件正文未披露，仅在原档案记录交付文件名伪装）

> **【原文转述话术】**
> * 原样本档案记录以西班牙语商务/政务信息核查主题命名投递脚本：`SOLICITUD DE INFORMACIÓN 3– DICIEMBRE DE 2026.JS`（西班牙语，意为“2026年12月信息申请/核查单”）。

#### 阶段 2：非 BMP 数学哥特花体、Emoji 块注释与海量死代码膨胀规避

* **行为序列与强迫交互**：
  1. 实样开头、中间代码间隙与末尾共嵌入 `2,550` 段 `/* ... */` 块注释（合计 `1,448,430` 个字符），大量重复包含 4 字节 UTF-8 非 BMP Unicode 数学哥特体（Mathematical Fraktur）标语（如 `𝕾𝕰𝖓𝕶𝕰 𝕹𝕺́𝕮𝕴 𝕾𝕿𝕴𝖅𝖀`、`𝕶𝕽𝕬𝕯𝕺𝕸 𝕾𝕰 𝕹𝕰 𝕻𝖗𝖔𝖑𝖆𝖟𝖎`）、蝙蝠/月蚀/匕首/血滴/骷髅等 Emoji（`🦇🌑🗡️🩸🐺⛰️🌙💀`）以及制表符分割条（`▄▀▄▀`、`▞▚`、`◢◣`）。
  2. 非注释代码区同样充斥批量死变量与无害塞尔维亚语字符串：包含大型伪装配置对象 `$UMbLkgfL["UMbLkgf"]`（内嵌 `<UMbLkgf.UMbLkgf@UMbLkgf.ir>` 占位数与 `✦ Добродошли у Србију,лепа земљо ✦` 等数十条塞尔维亚语风土文本）、数百个 `arr_*` / `obj_*` / `str_*` / `unicode_*` / `junkFunc_*` / `UMbLkgfGF00025()` 无效声明，以及高频穿插的 `$UMbLkgf="СрпUMbLkgfски..."` 干扰赋值，刻意将脚本膨胀至 `4.98 MB`，使文本安全网关受限于文件大小阈值跳过扫描，并耗尽基于字符切片或常规分词器（Tokenizer）的 AI 检测上下文窗口。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（注释与代码中的塞尔维亚语及哥特花体文本属于面向安全引擎与分词器的对抗性填充噪声，非面向受害者展示的 UI 文案）。

#### 阶段 3：WSH 噪声剥离、反转 Base64 解码与残缺载荷截断边界

* **行为序列与强迫交互**：
  1. 剥离对抗噪声后，有效 JScript 逻辑实例化 `WScript.Shell` 与 `Scripting.FileSystemObject`，读取 `%USERPROFILE%` 并构造预定落地路径：`TAXIELYOKUM` 指向 `%USERPROFILE%\fgklbMU`（标识符 `UMbLkgf` 字符串反转）、`ELOULYASMAYL` 指向 `%USERPROFILE%\UMbLkgf.exe`、`ELDLLLSMAYL` 指向 `%USERPROFILE%\lua51.dll`；另包含一条永假死分支（判断 `"BBBBBSTBBBBB" === "YESSSSSSSS"`）用于掩护的 `%USERPROFILE%\UMbLkgf.mui` 随机整数写入逻辑。
  2. 脚本利用 `Microsoft.XMLDOM`（设置节点 `dataType = "bin.base64"`）与 `ADODB.Stream` 解码并写出内嵌载荷：先通过字符串清洗剔除 `\u2651`（♈）及 `?`、`!`、`~`、空格、`#`、`$`、`%`、`^`、`&`、`*`、`>` 等干扰符，再调用反转函数 `UMbLkgfGF00129`（`.split("").reverse().join("")`）还原变量 `AHONIAKO`，解码出 `693,686` 字节的混淆 Lua VM 脚本（SHA-256 `1745d4c2245f38a34b7c6a2c51911d2aa42ad3d30b2d0c6dc2c0dba9eb639346`），经 `b.SaveToFile(TAXIELYOKUM, 2)` 写入 `%USERPROFILE%\fgklbMU`。
  3. 实测静态边界：**第二段嵌入载荷 `halalus`（已含 `690,194` 个有效编码字符，对应反转后前缀 `...AAAA=`）在文件尾部被直接截断**——其后紧接换行与末尾 `/* ◢◣... */` 块注释，缺失字符串闭合引号 `")`、缺失 `UMbLkgf.exe` 与 `lua51.dll` 的 `SaveToFile` 落盘语句以及 `WScript.Shell.Run` 拉起调用（同类完整未截断模板可见于次日捕获的同源样本 `531d2890`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：情报标注的下游窃密归属与静态可核验边界

* **行为序列与强迫交互**：
  1. 依据原档案与 MalwareBazaar 情报标注，该批跨语种商业加壳服务（Crypter-as-a-Service）投递的下游载荷对应 `VIPKeylogger` 窃密木马，目标为记录受害者键盘输入及窃取浏览器/邮件凭据。
  2. 静态可核验边界说明：本地 `4,985,952` 字节实样内部仅包含上述抗分析膨胀外衣、WSH 解码器以及一段未执行即被截断的混淆 Lua VM 脚本（`local BrPp = "..."`），样本字节层不存在明文 URL、C2 域名/IP、键盘钩子 WinAPI 字符串（如 `SetWindowsHookEx`）或任何密码输入 UI。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **本地实样多态注释膨胀与有效载荷解码片段（提取自 `VIPKeylogger-CaaS-JS_c2619dc228b02a14.js`，`4,985,952` 字节）**：

```javascript
/*
   🦇🌑 UMbLkgf - 𝕾𝕰𝖓𝕶𝕰 𝕹𝕺́𝕮𝕴 𝕾𝕿𝕴𝖅𝖀 🦇🌑
   🗡️🩸 UMbLkgf - 𝕶𝕽𝕬𝕯𝕺𝕸 𝕾𝕰 𝕹𝕰 𝕻𝖗𝖔𝖑𝖆𝖟𝖎 🩸🗡️
   ▄▀▄▀▄▀▄▀▄▀▄▀▄▀▄▀▄▀▄▀▄▀▄▀▄▀▄▀▄▀▄▀▄▀▄▀▄▀▄▀▄▀▄▀▄▀▄▀▄▀▄▀▄▀▄▀▄▀▄▀▄▀▄▀▄▀ */

// 关键有效解码逻辑（剔除 /*...*/ 注释、\u2651 与塞尔维亚语垃圾赋值后）：
ERTERYUP = "WScript.Shell";
MNHHCRXTUIOP = new ActiveXObject(ERTERYUP);
UMbLkgfUX = MNHHCRXTUIOP.ExpandEnvironmentStrings("%USERPROFILE%");
TAXIELYOKUM = UMbLkgfUX + "\\" + UMbLkgfGF00129("UMbLkgf"); // %USERPROFILE%\fgklbMU
ELOULYASMAYL = UMbLkgfUX + "\\UMbLkgf.exe";
ELDLLLSMAYL  = UMbLkgfUX + "\\lua51.dll";

E = (new ActiveXObject("Microsoft.XMLDOM")).createElement("t");
E.dataType = "bin.base64";
// AHONIAKO 剔除 ?!~#$%^&*> 与空格并反转后，经 ADODB.Stream 写出 693,686 B Lua VM 脚本：
// 头：local BrPp = "EjFAtW7Br9Yo7xicfEhKE3fGUjFAtW7..."
// 尾：return{[Gx(55162)]=B;[Gx(55052)]=x}end)()end)(...)
b = new ActiveXObject("ADODB.Stream");
b.Type = 1; b.Open(); b.Write(E.nodeTypedValue); b.Position = 0;
b.SaveToFile(TAXIELYOKUM, 2);
// 注：随后的 halalus 字符串在编码中段被截断，未闭合引号及缺失 Run() 调用。
```

* **静态结构与对抗机理分析**：
  * **Tokenizer 上下文耗尽（Token Flooding）**：海量 4 字节 UTF-8 非 BMP 数学哥特花体与 Emoji 在常用 BPE 分词器下往往拆分为 `2`~`4` 个 Token/字符，配合 `2,550` 段块注释及数百个重复塞尔维亚语字符串与垃圾函数，导致按前部截断扫描的轻量模型或静态规则在进入有效 WSH 解码区前即超出上下文长度预算。
  * **多符号穿插 + 反转 Base64**：有效载荷字符串同时嵌入 `\u2651`（Unicode 占星符号 `♈`）以及 `?!~#$%^&*> ` 共 `11` 种标点分隔符，并在 Base64 编码后整串反转存储，规避针对 `TVqQ`（`MZ`）或 `local ` 等常规 Base64 前缀的正则匹配。
* **防御缓解措施**：
  * 对待检 `.js` / `.jse` 脚本执行前必须在词法预处理阶段完整剥离 `/* ... */` 块注释与无效变量赋值，再将含非 BMP 数学字母/Emoji 注释膨胀且携带 `Microsoft.XMLDOM`（`bin.base64`）与 `ADODB.Stream` 的多兆字节脚本直接判定为高危加壳投递器。
  * 邮件与下载边界严格阻断 `.js` 双扩展名附件落地并限制非授权进程调用 `wscript.exe`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本归档记录及本地落盘 `4.98 MB` 实样反混淆静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/c2619dc228b02a140bdd6dda5d8246ebfc73738c67f82e9e5ed3494e0cc47642/](https://bazaar.abuse.ch/sample/c2619dc228b02a140bdd6dda5d8246ebfc73738c67f82e9e5ed3494e0cc47642/)（来源池：`live_malwarebazaar` · 标签：`js, VIPKeylogger` · 记录交付名：`SOLICITUD DE INFORMACIÓN 3– DICIEMBRE DE 2026.JS`）
  * **完整 SHA-256 与校验**：解包 `.js` SHA-256 `c2619dc228b02a140bdd6dda5d8246ebfc73738c67f82e9e5ed3494e0cc47642`（MD5：`92f3d880e3100d515a9f9bbefdc579e1`，`4,985,952` 字节）；原始加密归档 ZIP SHA-256 `7502ccf04ffc6bd97b76bf98e9699f9934e32e2ee72715a9feb1554a75930344`（MD5：`483ca0ea32b1590d18627afd80858fee`，`2,367,370` 字节）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/VIPKeylogger-CaaS-JS_c2619dc228b0_c2619dc228b02a140bdd6dda5d8246ebfc73738c67f82e9e5ed3494e0cc47642.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/VIPKeylogger-CaaS-JS_c2619dc228b02a14.js`
  * **关联本地历史归档路径**：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c2619dc228b02a14\c2619dc228b02a140bdd6dda5d8246ebfc73738c67f82e9e5ed3494e0cc47642.js`；`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c2619dc228b02a140bdd6dda5d8246ebfc73738c67f82e9e5ed3494e0cc47642.zip`
