# [sample] Windows 2026-12 GuLoader 假 SWIFT 汇款回单 VBS（伪造签名块与词典混淆实样）

* **攻击类型**：其他用户行为诱骗 · 银行汇款回单脚本投递与多态混淆加载（执行 / 防御规避）
* **活跃时间与地区**：2026-12-03 首次捕获（MalwareBazaar 归档） · 面向外贸财务及 Windows 桌面终端（原档案记录同日配对脚本 `RFQ1100221-03122621.vbs`）；具体受害地区、发案数与涉案金额未披露
* **涉事软件与样本**：
  * **伪装载体**：原档案记录交付文件名 `50200060334576-SwiftAdvice.vbs`（纯文本 VBS 脚本，实测 `58,002` 字节 / `349` 行，头部拼接变量含 `Deltastraalens232`）
  * **恶意家族与边界说明**：情报归属 `GuLoader (CloudEye)`；脚本尾部附加伪造 Authenticode 签名块结构（非受信任数字签名）；注：本地脚本文本仅见混淆拼接、丹麦语词典注释与伪签名块，未见明文 SWIFT 话术、外联 URL 或密码弹窗 UI
  * **SHA-256**：`d2d23db49682fbe1e6fac6a6e7cca759a09ca1f788b5753e6a9d1f6a2077f6c7`（MD5：`5c4cbb58c84bc8a07994b4fa18d863b0`；原始归档 ZIP SHA-256：`b895f2cf6599a3e4091a09ad213506efb1a87831ee49ecba50f3685251308b63`，MD5：`22235ec90e88eb32d7912385db426ef3`，`30,374` 字节）
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/GuLoader_(CloudEye)_d2d23db49682_d2d23db49682fbe1e6fac6a6e7cca759a09ca1f788b5753e6a9d1f6a2077f6c7.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/GuLoader_(CloudEye)_d2d23db49682fbe1.vbs`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：商业汇款通知名义脚本投递

* **行为序列与强迫交互**：
  1. 攻击者面向企业财务或外贸人员投递以银行 SWIFT 汇款通知命名的 VBS 脚本 `50200060334576-SwiftAdvice.vbs`，借助资金到账核查迫切心理诱导受害者双击打开。
* **真实诱骗原话 / 界面文案**：

> **【金融回单诱饵文件名（原档案记录）】**
> * `"50200060334576-SwiftAdvice.vbs"`（仿银行 SWIFT 汇款通知编号的脚本文件名）

#### 阶段 2：伪造签名块掩护与反混淆加载

* **行为序列与强迫交互**：
  1. 脚本利用末尾伪造的数字签名注释块欺骗浅层安全检查；受害者双击后经 `wscript.exe` 拼接并还原受字符串替换保护的 PowerShell 指令，进而加载加密 `GuLoader` 壳体向系统进程内存注入下游窃密木马（本脚本不含前置密码框界面）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **静态结构与对抗机制（核验自本地实样 `d2d23db4...vbs`，`58,002` 字节）**：
  * **多维静态特征稀释与伪签名掩护（执行 / 防御规避）**：脚本在组装出的命令模板中以特定占位子串替代关键字符（如 `Caps` 替换字符 `o`），夹杂大段丹麦语词典散文注释与恒假数学谓词死代码稀释特征比例，并在文件尾部附加格式仿真的 `'' SIG ''` 签名块标记欺骗未校验完整信任链的静态引擎。
* **防御缓解措施**：严格要求代码签名验证必须经过系统级完整信任链与吊销校验，禁止依据文本注释块豁免脚本扫描；对同时包含高频词典填充、无效数学死分支与单子串替换特征的邮件 VBS 附件实施静态阻断，并在行为侧拦截 `wscript.exe` 派生 PowerShell 执行内存注入。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本档案记录及本地落盘实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/d2d23db49682fbe1e6fac6a6e7cca759a09ca1f788b5753e6a9d1f6a2077f6c7/](https://bazaar.abuse.ch/sample/d2d23db49682fbe1e6fac6a6e7cca759a09ca1f788b5753e6a9d1f6a2077f6c7/)（来源池：`live_malwarebazaar`）
  * **SHA-256**：`d2d23db49682fbe1e6fac6a6e7cca759a09ca1f788b5753e6a9d1f6a2077f6c7`（MD5：`5c4cbb58c84bc8a07994b4fa18d863b0`；原始归档 ZIP SHA-256：`b895f2cf6599a3e4091a09ad213506efb1a87831ee49ecba50f3685251308b63`，MD5：`22235ec90e88eb32d7912385db426ef3`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/GuLoader_(CloudEye)_d2d23db49682_d2d23db49682fbe1e6fac6a6e7cca759a09ca1f788b5753e6a9d1f6a2077f6c7.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/GuLoader_(CloudEye)_d2d23db49682fbe1.vbs`
