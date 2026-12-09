# [sample] Windows 2026-12 VIPKeylogger 土耳其采购单 JS：跨家族商业加壳模板与 LuaJIT 双阶段释放实样（531d2890）

* **攻击类型**：其他用户行为诱骗（双扩展名采购单 JScript 社工投递、跨家族商业加壳模板 Tokenizer 膨胀与嵌入式 LuaJIT 运行时静默拉起 · Initial Access / Execution / Defense Evasion）
* **活跃时间与地区**：2026-12-04 首次捕获（MalwareBazaar 归档，情报标签 `js, VIPKeylogger`） · 依据原样本归档记录，投递诱饵面向土耳其企业采购部门（脚本内嵌入塞尔维亚语数学哥特花体与西里尔文抗分析填充，与前一日西语样本 `c2619dc2` 及第 40 波 `RemcosRAT` 样本 `89e34df6` 共享同一商业加壳模板）；具体发案数、感染量与涉案金额未披露
* **涉事软件与样本**：记录原始投递文件名 `PS2026-1658 SATIN ALMA SİPARİŞ FORMU PDF.JS`（纯文本 JScript，体积 `4,264,874` 字节 / `4,233,613` UTF-8 字符，文件头魔数 `0x2f2a200d`） · 恶意家族情报标注 `VIPKeylogger` / `VIPKeylogger-CaaS-JS` · 内嵌解密子载荷：1) `AHONIAKO` -> `%USERPROFILE%\XPjmBUQ`（`703,878` 字节混淆 Lua VM 脚本，SHA-256：`aa0684e4058348cf8ccdcece68680a3353bbad2a479b6498630f9f3a5cbab894`）；2) `halalus` -> `%USERPROFILE%\QUBmjPX.exe`（`18,400` 字节 x64 PE 可执行体，SHA-256：`3363428cf180eeb7efe46b3f0a2a729a13e79b4d860ea72715a75d7d6504ef0d`）；3) `UUUGF`（`311,548` 字节 x64 DLL，含 `fothk` 节与 `188,076` 字节附加数据，SHA-256：`7fd08c1ca5acaf10425a2e9a48e4f7fd1d2e2aabdce5e4f20cb6b0668781c192`；另定义路径 `%USERPROFILE%\libluajit.dll`、`%USERPROFILE%\vcruntime140.dll`、`%USERPROFILE%\QUBmjPX.mui`） · 样本 SHA-256：`531d2890b61913ae41df49d6fc8cf3ae8c02294067e0eaeeb6de9b13a76c6f75`（MD5：`e525c45ee180fe94684459c419b9ba3a`；加密归档 ZIP SHA-256：`8dbf691dc34853be525d7de802ddf6d700da66ad9085de6a64fb76439178fea9`，MD5：`5de7c7200ee73f2b70923d988f02a6e7`，体积 `1,941,809` 字节） · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/VIPKeylogger-CaaS-JS_531d2890b619_531d2890b61913ae41df49d6fc8cf3ae8c02294067e0eaeeb6de9b13a76c6f75.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/VIPKeylogger-CaaS-JS_531d2890b61913ae.js`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：土耳其语采购订单双扩展名附件投递

* **行为序列与强迫交互**：
  1. 依据原样本归档记录，攻击者向土耳其企业采购人员投递命名为 `PS2026-1658 SATIN ALMA SİPARİŞ FORMU PDF.JS` 的 `4.26 MB` 恶意脚本，利用“采购订单（SATIN ALMA SİPARİŞ FORMU）”商务主题及伪 PDF 后缀诱导双击，触发系统默认 `wscript.exe` 解析执行。
  2. 本地 `.js` 实样为纯命令行脚本投递器，内部不含假密码弹窗、钓鱼登录页或面向用户的弹窗文本；原始交付文件名来自归档元数据记录，解包后的样本字节本身不含外部邮件正文。
* **真实诱骗原话 / 界面文案**：（投递邮件正文未披露，仅在原档案记录交付文件名伪装）

> **【原文转述话术】**
> * 原样本档案记录以土耳其语企业采购单并附伪 PDF 后缀命名投递脚本：`PS2026-1658 SATIN ALMA SİPARİŞ FORMU PDF.JS`（土耳其语，意为“PS2026-1658 采购订单表格 PDF”）。

#### 阶段 2：跨家族复用商业加壳器（CaaS）与非 BMP 字符膨胀对抗

* **行为序列与强迫交互**：
  1. 与同期西语变种 `c2619dc2` 及第 40 波 `RemcosRAT`（`89e34df6`）一致，本样本头部及代码间隙密集堆叠 `/* ... */` 块注释，内嵌固定模板的塞尔维亚语数学哥特体标语与 Emoji 组合（如 `🐺🌌 QUBmjPX - 𝕸𝕰𝕾𝕰𝕮 𝕵𝕰 𝕹𝕬𝕾𝕰 𝕺𝕽𝖀𝕵𝕰 🌌🐺 ⚡🩸`、`🎯🏆 QUBmjPX - 𝕻𝕺𝕭𝕰𝕯𝕬 𝕵𝕰 𝕹𝕬𝕾𝕰 𝕻𝕽𝕬𝖁𝕺 🏆🎯`）及 `◢◣◥◤` 制表符分割条。
  2. 代码区同步注入庞大伪装字典 `$QUBmjPXL["QUBmjPX"]`（含数十条塞尔维亚语风土文本）、数百个 `junkFunc_*` / `arr_*` / `str_*` / `unicode_*` 无效声明与重复的 `$QUBmjPX="СрпQUBmjPXски..."` 干扰语句，将脚本膨胀至 `4.26 MB`，证实同一地下商业加壳服务同时向 `VIPKeylogger` 与 `RemcosRAT` 客户供应对抗分词器与文件大小限制的封装模板。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（塞尔维亚语花体与 Emoji 块注释仅作静态体积与分词器干扰，不展示于受害者界面）。

#### 阶段 3：WSH 剥离干扰符解码释放 LuaJIT 运行时与加密脚本并静默拉起

* **行为序列与强迫交互**：
  1. 与被尾部截断的 `c2619dc2` 不同，本样本包含完整执行尾部：先实例化 `WScript.Shell` 与 `Scripting.FileSystemObject`，读取 `%USERPROFILE%` 并声明四个落地路径：`TAXIELYOKUM = %USERPROFILE%\XPjmBUQ`、`ELOULYASMAYL = %USERPROFILE%\QUBmjPX.exe`、`ELDLLLSMAYL = %USERPROFILE%\libluajit.dll` 与 `ELDLRUNYOO = %USERPROFILE%\vcruntime140.dll`。
  2. 通过剔除 `\u2653`（♓）与 `?`、`!`、`~`、空格、`#`、`$`、`%`、`^`、`&`、`*`、`>` 后调用字符串反转函数 `QUBmjPXWC`，再交由 `Microsoft.XMLDOM`（`bin.base64`）与 `ADODB.Stream` 依次写出多阶段载荷：
     - **第一载荷（`AHONIAKO`）**：解码为 `703,878` 字节混淆 Lua VM 脚本（`local hcoLo = "FVkGQM3jIoo0..."`，尾部采用虚拟化调度器 `return{[XR(-8040)]=N,[XR(-7900)]=r}end)()end)(...)`），保存至 `%USERPROFILE%\XPjmBUQ`；
     - **第二载荷（`halalus`）**：解码为 `18,400` 字节 x64 PE 可执行文件（SHA-256 `3363428cf180eeb7efe46b3f0a2a729a13e79b4d860ea72715a75d7d6504ef0d`，PE 编译时间戳 `2025-05-19T10:55:55`），保存至 `%USERPROFILE%\QUBmjPX.exe`；
     - **第三载荷（`UUUGF` 与 `ELDLRUNYOO`）**：脚本内嵌 `311,548` 字节 x64 DLL `UUUGF`（含 `fothk` 节与 `188,076` 字节附加覆盖区，SHA-256 `7fd08c1ca5acaf10425a2e9a48e4f7fd1d2e2aabdce5e4f20cb6b0668781c192`），随后尝试经 `QUBmjPXIDH.SaveToFile(ELDLRUNYOO, 2)` 写出 `vcruntime140.dll`（注：实测该处变量引用了未赋值的 `QUBmjPXPST` 而非 `UUUGF`，体现加壳器生成时的变量映射错位）。
  3. 落盘后通过 `WScript.CreateObject("WScript.Shell").Run("%USERPROFILE%\\QUBmjPX.exe %USERPROFILE%\\XPjmBUQ", 0, false)` 以隐藏窗口（`0`）方式拉起自定义可执行体解释运行 Lua VM 载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：情报标注的下游窃密归属与静态边界

* **行为序列与强迫交互**：
  1. 依据原档案与 MalwareBazaar 归档标签，该双阶段 LuaJIT/Lua VM 加载链最终投递 `VIPKeylogger` 实施按键记录与浏览器/邮箱凭据窃取。
  2. 静态边界说明：JScript 解码器及外部壳层不含明文 C2 URL/IP、凭据输入框或 WinAPI 键盘钩子调用；核心恶意逻辑被进一步封装于经过 Lua VM 字节码虚拟化保护的 `703,878` 字节脚本 `AHONIAKO` 内部。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **本地实样关键还原链路（提取自 `VIPKeylogger-CaaS-JS_531d2890b61913ae.js`，`4,264,874` 字节）**：

```javascript
/*
   🐺🌌 QUBmjPX - 𝕸𝕰𝕾𝕰𝕮 𝕵𝕰 𝕹𝕬𝕾𝕰 𝕺𝕽𝖀𝕵𝕰 🌌🐺
   ⚡🩸 QUBmjPX - 𝕾𝕰𝕹𝕶𝕰 𝕾𝖀 𝕹𝕬𝕾𝕰 𝕹𝕬𝕶𝕬𝕹𝕰 🩸⚡
   ◢◣◥◤◢◣◥◤◢◣◥◤◢◣◥◤◢◣◥◤◢◣◥◤◢◣◥◤◢◣◥◤◢◣◥◤◢◣◥◤◢◣◥◤◢◣◥◤ */

// 核心释放与执行序列（去除干扰注释、\u2653 与塞尔维亚语填充后）：
TAXIELYOKUM  = QUBmjPXUX + "\\XPjmBUQ";          // %USERPROFILE%\XPjmBUQ (703,878 B Lua VM)
ELOULYASMAYL = QUBmjPXUX + "\\QUBmjPX.exe";      // %USERPROFILE%\QUBmjPX.exe (18,400 B x64 PE)
ELDLLLSMAYL  = QUBmjPXUX + "\\libluajit.dll";
ELDLRUNYOO   = QUBmjPXUX + "\\vcruntime140.dll";

// QUBmjPXWC() 对剔除 ?!~#$%^&*> 与空格的字符串执行反转，由 XMLDOM(bin.base64) + ADODB.Stream 写出
b.SaveToFile(TAXIELYOKUM, 2);
ASS.SaveToFile(ELOULYASMAYL, 2);
QUBmjPXIDH.SaveToFile(ELDLRUNYOO, 2);
QUBmjPXTY = WScript.CreateObject("WScript.Shell");
QUBmjPXTY.Run(ELOULYASMAYL + " " + TAXIELYOKUM, 0, false);
```

* **静态结构与对抗机理分析**：
  * **商业加壳器（CaaS）跨家族同源性**：将随机前缀（如 `UMbLkgf` / `QUBmjPX`）注入固定模板的塞尔维亚语哥特花体注释、风土文本字典与大量 `junkFunc_*` 函数中，通过更换外层 `\u2651` / `\u2653` 噪声字符与反转字符串函数名即可批量生产多语种变体，同时为远控木马与键盘记录器提供统一免杀包装。
  * **嵌套解释器降维逃逸（JScript -> LuaJIT/Lua VM）**：不直接在 JScript 中调用 `MSXML2.XMLHTTP` 下载远端 EXE 或注入进程，而是将主载荷转译为 `703 KB` 的自定义 VM 保护 Lua 脚本并自带解释器释放至 `%USERPROFILE%`，规避传统基于 WSH 外连与 PowerShell 下载链的静态和行为特征规则。
* **防御缓解措施**：
  * 在脚本分析前先剥离非执行块注释与高冗余死代码，将“超高比例非 BMP 数学字母/Emoji 注释 + `XMLDOM(bin.base64)` + `ADODB.Stream` 多文件释放 + `WScript.Shell.Run(..., 0, false)`”直接纳入高危投递器静态判定模型。
  * 终端侧严格监控 `wscript.exe` 向 `%USERPROFILE%` 根目录直接释放并静默启动未知 `.exe` 与 `.dll`（包括伪装 `libluajit.dll`、`vcruntime140.dll`）的异常进程链。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本归档记录及本地落盘 `4.26 MB` 实样反混淆静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/531d2890b61913ae41df49d6fc8cf3ae8c02294067e0eaeeb6de9b13a76c6f75/](https://bazaar.abuse.ch/sample/531d2890b61913ae41df49d6fc8cf3ae8c02294067e0eaeeb6de9b13a76c6f75/)（来源池：`live_malwarebazaar` · 标签：`js, VIPKeylogger` · 记录交付名：`PS2026-1658 SATIN ALMA SİPARİŞ FORMU PDF.JS`）
  * **完整 SHA-256 与校验**：解包 `.js` SHA-256 `531d2890b61913ae41df49d6fc8cf3ae8c02294067e0eaeeb6de9b13a76c6f75`（MD5：`e525c45ee180fe94684459c419b9ba3a`，`4,264,874` 字节）；原始加密归档 ZIP SHA-256 `8dbf691dc34853be525d7de802ddf6d700da66ad9085de6a64fb76439178fea9`（MD5：`5de7c7200ee73f2b70923d988f02a6e7`，`1,941,809` 字节）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/VIPKeylogger-CaaS-JS_531d2890b619_531d2890b61913ae41df49d6fc8cf3ae8c02294067e0eaeeb6de9b13a76c6f75.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/VIPKeylogger-CaaS-JS_531d2890b61913ae.js`
  * **关联本地历史归档路径**：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\531d2890b61913ae\531d2890b61913ae41df49d6fc8cf3ae8c02294067e0eaeeb6de9b13a76c6f75.js`；`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\531d2890b61913ae41df49d6fc8cf3ae8c02294067e0eaeeb6de9b13a76c6f75.zip`
