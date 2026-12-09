# [sample] Windows_RemcosRAT_202612_AccountLedger_559MB_FrakturEmoji_JS_89e34df6（2026-12 财务总账 Account Ledger_Dec2026.JS：塞尔维亚语哥特花体与 Unicode 符号膨胀加载器实样）

* **攻击类型**：其他用户行为诱骗（Initial Access / Execution / Defense Evasion） · 年终财务总账命名伪装与多字节花体注释膨胀 JScript 投递器
* **活跃时间与地区**：2026-12-05 首次捕获（MalwareBazaar 归档，标签 `RemcosRAT`） · 面向企业财务办公场景的 Windows 终端；具体波及国家、感染数量与涉案金额未披露
* **涉事软件与样本**：
  * **记录交付文件名与体积**：`Account Ledger_Dec2026.JS`（UTF-8 纯文本 JScript 脚本，实测体积 `5,725,289` 字节，约 `5.46 MiB` / `5.59 MB`；加密归档 ZIP 体积 `2,822,986` 字节）
  * **恶意家族标注**：`RemcosRAT`（注：家族归属与交付文件名源自原档案及 MalwareBazaar 标签；外层实样不含假密码输入框或明文外联 URL）
  * **混淆与执行特征**：全篇夹杂 `2,599` 段塞尔维亚语数学粗体哥特花体（Mathematical Bold Fraktur）、暗黑 Emoji 与块绘图字符（`◢◣`/`▄▀`/`▞▚`）组成的 `/* ... */` 块注释（约 `1.44 MB`），主体约 `4.28 MB` 为重复垃圾赋值（`$kAocUQMkcE`、`Српски` 字符串与伪造邮件格式占位串）及编码载荷，通过剥离 `\u2651` 符号还原 `Scripting.FileSystemObject`、`Microsoft.XMLDOM`、`ADODB.Stream` 与 `WScript.Shell` 等 COM 组件
  * **样本 SHA-256**：`89e34df6d978c8adac8b7a9f0075245bad410c2aeeccada0d40de4f4109b90e3`（加密归档 ZIP SHA-256：`9b22c1608a2795304d0ef73b2c05f5e6d8b461be027b664bdbd6d6a942b8e572`）
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/RemcosRAT_89e34df6d978_89e34df6d978c8adac8b7a9f0075245bad410c2aeeccada0d40de4f4109b90e3.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/RemcosRAT_89e34df6d978c8ad.js`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：年终财务总账命名伪装投递

* **行为序列与强迫交互**：
  1. 依据原档案记录，攻击者在年末结账期将脚本伪装为财务总账文件 `Account Ledger_Dec2026.JS` 进行投递，诱导企业财务人员双击并由 Windows Script Host（`wscript.exe`）直接解析执行。
  2. 文件内部不含任何可视化界面、密码弹窗或交互式授权提示。
* **真实诱骗原话 / 界面文案**：

> **【诱饵文件名伪装（源自原档案记录）】**
> * `"Account Ledger_Dec2026.JS"`（英语：“2026 年 12 月账目总账.JS”）

#### 阶段 2：多字节哥特花体注释与垃圾数据混合膨胀

* **行为序列与强迫交互**：
  1. 实样内部穿插 `2,599` 段多字节 Unicode 块注释（每字符 UTF-8 占 4 字节），结合大量重复垃圾字符串变量赋值与伪造邮箱格式串（`<kAocUQMkcE.kAocUQMkcE@kAocUQMkcE.ir>`），将脚本总体积放大至 `5.73 MB`（`5,725,289` 字节），借此规避存在文件大小截断阈值的邮件网关与静态沙箱深度扫描。
  2. `wscript.exe` 执行时自动跳过全部注释块，快速聚焦核心执行逻辑。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的诱骗话术。

#### 阶段 3：符号分隔 COM 组件还原与载荷投递

* **行为序列与强迫交互**：
  1. 脚本利用非常见符号 `\u2651` 作为内嵌噪声插入对象标识串，运行期经字符串切分重组出 `WScript.Shell`、`ADODB.Stream`、`Scripting.FileSystemObject` 与 `Microsoft.XMLDOM` 等 Windows 系统组件接口。
  2. 依据原档案及 MalwareBazaar 情报归类，解密载荷用于落地并运行 `RemcosRAT` 远控木马以窃取财务凭据；静态外层实样中未检出明文外联 URL。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **高体积花体注释洪泛与符号切割架构（提取自本地实样静态核验）**：
  * **体积膨胀结构**：全文件 `5,725,289` 字节中，约 `1.44 MB` 为 `/* ... */` 块注释（含塞尔维亚语暗黑主题短语的 Mathematical Bold Fraktur 字体、蝙蝠/狼/骷髅 Emoji 与块绘图框线），约 `4.28 MB` 为冗余数组/字符串赋值与编码数据体；以下仅保留非功能性注释特征锚点：

```text
/* ▄▀...
   🦇🌑 kAocUQMkcE - 𝕾𝕰𝖓𝕶𝕰 𝕹𝕺́𝕮𝕴 𝕾𝕿𝕴𝖅𝖀 🦇🌑
   🐺🔥 kAocUQMkcE - 𝕯𝖎𝖛𝖑𝖏𝖎 𝕮𝖔𝖕𝖔𝖗 𝕾𝖊 𝕭𝖚𝖉𝖎 🔥🐺
   ...（共 2,599 段块注释，主体编码载荷与冗余赋值已省略）... */
```

  * **对抗原理与防御缓解措施**：攻击者同时利用“超 5 MB 文件体积规避网关扫描”与“生僻 Unicode 分隔符切割 COM ProgID”逃避静态字符串匹配。防御侧应在网关与终端预处理器中先剥离 `/* ... */` 注释与冗余死赋值后再做规则匹配，默认拦截来自外发邮件或压缩包的 `.js`/`.jse` 附件，并对 `wscript.exe` 异常实例化 `ADODB.Stream` 与 `WScript.Shell` 的行为链实施阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地落盘实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/89e34df6d978c8adac8b7a9f0075245bad410c2aeeccada0d40de4f4109b90e3/](https://bazaar.abuse.ch/sample/89e34df6d978c8adac8b7a9f0075245bad410c2aeeccada0d40de4f4109b90e3/)（来源池：`live_malwarebazaar` · 记录交付名 `Account Ledger_Dec2026.JS`）
  * **完整 SHA-256**：`89e34df6d978c8adac8b7a9f0075245bad410c2aeeccada0d40de4f4109b90e3`（加密归档 ZIP SHA-256：`9b22c1608a2795304d0ef73b2c05f5e6d8b461be027b664bdbd6d6a942b8e572`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/RemcosRAT_89e34df6d978_89e34df6d978c8adac8b7a9f0075245bad410c2aeeccada0d40de4f4109b90e3.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/RemcosRAT_89e34df6d978c8ad.js`
  * **关联本地历史归档路径**：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\89e34df6d978c8ad\89e34df6d978c8adac8b7a9f0075245bad410c2aeeccada0d40de4f4109b90e3.js`；`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\89e34df6d978c8adac8b7a9f0075245bad410c2aeeccada0d40de4f4109b90e3.zip`
