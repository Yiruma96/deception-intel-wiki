# [sample] Windows 2026-11 SnakeKeylogger 询价单膨胀脚本 RFQ_PR 5711772177.JS（健身 Emoji 与数学粗体注释填充实样 · 53a91582）

* **攻击类型**：其他用户行为诱骗（恶意脚本附件投递与多字节注释膨胀静态逃逸 / Script Loader & Payload Padding Evasion）
* **活跃时间与地区**：2026-11-05 首次捕获（MalwareBazaar 归档） · 面向外贸企业 Windows 桌面终端；公开样本档案未披露具体受害地区、感染数量与涉案金额
* **涉事软件与样本**：
  * **原始交付文件名**：`RFQ_PR 5711772177.JS`（Windows WSH JScript 脚本，实测 `3,855,304` 字节，无代码签名）
  * **恶意家族归属**：`SnakeKeylogger`（依据原档案与 MalwareBazaar 归档标签；注：本地单跳投递脚本可见字节中未直接包含家族名称或明文外联 URL）
  * **混淆标识符与调用接口**：`CUSFSYWNZNBTAVKY` 随机前缀标识符、俄语词片段 `обработки`、`\u2633` 字符拆分序列、`ActiveXObject`、`WScript.CreateObject`、`WScript.Shell`
  * **SHA-256**：`53a91582b441830289f2fecb415dafd0c749650f9da21362f71ab7b4d2c5289a`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/SnakeKeylogger_53a91582b441_53a91582b441830289f2fecb415dafd0c749650f9da21362f71ab7b4d2c5289a.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/SnakeKeylogger_53a91582b4418302.js`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以采购询价单命名投递膨胀 JScript 附件

* **行为序列与强迫交互**：
  1. 依据原档案记录，攻击者以外贸企业采购询价单（RFQ）为诱饵，投递名为 `RFQ_PR 5711772177.JS` 的明文 JScript 脚本（3,855,304 字节）。
  2. 脚本采用多字节 Unicode 注释、海量随机标识符与虚拟 JSON 数组将文件体积膨胀至约 3.86 MB（约 3.68 MiB），借大体积文本噪声稀释常规邮件网关与静态查杀的启发式特征。
* **真实诱骗原话 / 界面文案**：原文未披露投递邮件正文与对话话术（文件层面以 `"RFQ_PR 5711772177.JS"` 进行采购询价单命名伪装）。

#### 阶段 2：诱导双击触发 Windows 脚本宿主解释执行

* **行为序列与强迫交互**：
  1. 受害者双击运行脚本后，Windows 默认由 `wscript.exe` 解析执行；宿主引擎直接跳过 `/* ... */` 注释与冗余 JSON 结构体，快速进入有效 COM 对象实例化逻辑。
  2. 脚本通过字符串切分与拼接动态还原关键组件名，调用 `WScript.CreateObject` 与 `ActiveXObject` 建立本地命令及流处理环境。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向用户的界面提示文案（静态可见异常捕获分支仅包含系统级错误回显占位）。

#### 阶段 3：静默释放与加载后续窃密载荷

* **行为序列与强迫交互**：
  1. 依据本地实样静态特征，脚本内置 `WScript.Shell` 及文件/流操作对象创建逻辑，并通过隐匿窗口参数调用命令行完成本地脚本或载荷落地准备。
  2. 静态分析边界说明：本样本仅覆盖首跳 JScript 投递器，可见字节中未出现明文 C2 URL 或登录框/密码输入 UI，后续载荷解密与落盘需在隔离沙箱动态执行还原。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：`SnakeKeylogger` 凭据窃取与数据回传

* **行为序列与强迫交互**：
  1. 依据原档案与 MalwareBazaar 情报归属，落地后的 `SnakeKeylogger` 载荷进一步实施键盘记录、剪贴板监控及浏览器/邮件客户端凭据窃取，并将窃密数据外传至攻击者接收端。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **多形态体积膨胀与字符混淆架构（提取自本地实样 `53a91582...js`，3,855,304 字节）**：
  * **头部注释与 Unicode 噪声**：文件起始由 6 行健身励志主题块注释（包含哑铃、火焰 Emoji 与数学粗体字母 `𝐄𝐍𝐃 𝐎𝐅 CUSFSYWNZNBTAVKY 𝐅𝐈𝐓𝐍𝐄𝐒𝐒 𝐇𝐄𝐀𝐃𝐄𝐑`）构成；全文共嵌入 1,065 处 `/* ... */` 块注释（合计 961,943 字符，占全文件约 25.0%）。
  * **标识符与字符串填充**：全文高频重复随机前缀 `CUSFSYWNZNBTAVKY`（7,685 次）及俄语片段 `обработки`；并利用 `\u2633` 序列（39,000 次）做字符拆拼以隐藏 COM ProgID，文件尾部填充以 x86 指令助记符命名的冗余 JSON 对象数组（如 `WAITPKG`、`XSAVES`）。
* **非功能性结构摘要与防御缓解**：

```text
Header Comment   : /* 🔥💪 𝐄𝐍𝐃 𝐎𝐅 CUSFSYWNZNBTAVKY 𝐅𝐈𝐓𝐍𝐄𝐒𝐒 𝐇𝐄𝐀𝐃𝐄𝐑 - 𝐒𝐓𝐀𝐘 𝐒𝐓𝐑𝐎𝐍𝐆 💪🔥 ... */
Filler & Split   : 1,065 block comments (~25.0% volume) + 39,000 "\u2633" split tokens + dummy functions
Execution Pattern: String reassembly -> ActiveXObject / WScript.CreateObject / WScript.Shell (hidden run)
Trailing Chaff   : Large JSON array keyed with x86 mnemonic suffixes (WAITPKG4444 .. XSAVES4444)
```

  * **防御缓解**：端侧脚本门控应先剥离块注释与冗余 Unicode 填充符后再计算语义密度，对出现异常高比例无意义注释、重复随机令牌前缀及动态拼接 `ActiveXObject` 的 `.js` 附件直接拦截，并在行为层阻断 `wscript.exe` 派生异常命令行进程。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地实样 `SnakeKeylogger_53a91582b4418302.js` 静态核验整理）
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/53a91582b441830289f2fecb415dafd0c749650f9da21362f71ab7b4d2c5289a/](https://bazaar.abuse.ch/sample/53a91582b441830289f2fecb415dafd0c749650f9da21362f71ab7b4d2c5289a/)（来源池：`live_malwarebazaar`；原档案记录交付名 `RFQ_PR 5711772177.JS`）
  * **SHA-256**：`53a91582b441830289f2fecb415dafd0c749650f9da21362f71ab7b4d2c5289a`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/SnakeKeylogger_53a91582b441_53a91582b441830289f2fecb415dafd0c749650f9da21362f71ab7b4d2c5289a.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/SnakeKeylogger_53a91582b4418302.js`
  * **关联本地历史归档路径**：[53a91582b441830289f2fecb415dafd0c749650f9da21362f71ab7b4d2c5289a.js](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/53a91582b4418302/53a91582b441830289f2fecb415dafd0c749650f9da21362f71ab7b4d2c5289a.js)；[53a91582b441830289f2fecb415dafd0c749650f9da21362f71ab7b4d2c5289a.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/53a91582b441830289f2fecb415dafd0c749650f9da21362f71ab7b4d2c5289a.zip)
