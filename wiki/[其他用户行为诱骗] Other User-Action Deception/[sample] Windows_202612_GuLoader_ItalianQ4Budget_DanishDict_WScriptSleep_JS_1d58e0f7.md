# [sample] Windows 2026-12 GuLoader 意大利语第四季度预算双扩展 .pdf.js 丹麦语字典混淆实样（1d58e0f7）

* **攻击类型**：其他用户行为诱骗 · 伪 PDF 双扩展名财务文档投递与多态脚本加载（执行 / 防御规避）
* **活跃时间与地区**：2026-12-03 首次捕获（MalwareBazaar 归档，标签：`GuLoader`） · 原档案记录面向欧洲企业财务投递意大利语年度末季预算诱饵（同日并见数字伪 PDF 孪生变种 `233517945_4635442453pdf.js`）；具体受害数量与涉案金额未披露
* **涉事软件与样本**：
  * **诱饵脚本与载体**：原档案记录投递文件名 `Budgetperlultimotrimestredellanno..pdf.js`（意大利语“本年度最后季度预算”；实测体积 `251,087` 字节 / `1,920` 行明文 JScript，文件头魔数 `0x0d0a0d0a76617220` 即 `\r\n\r\nvar `）
  * **恶意家族与签名块**：情报归属 `GuLoader`（`GuLoader-DanishObf-JS`）；文件第 1845–1920 行附带 `// SIG //` Authenticode 签名块，内含证书主体 `O=Brune`、`OU=Beredskab Miljberedskaberne Preconsoidate`、`CN=Brune`（有效期 `2026-10-30` 至 `2027-10-30`）
  * **网络指标边界**：明文脚本层无硬编码 C2 URL，核心逻辑经十六进制异或解码后动态 `eval()` 执行
  * **SHA-256**：`1d58e0f729da9755a6cdfb0a3aee3eb0c7ee816afcae0ff16d2ba5dc49a3d71f`（本地原始归档 ZIP SHA-256：`2b69713d8c2752dd2a0df1e9e19a78aa6a4f3a60876fdc01ac1af8852439a550`，体积 `34,076` 字节）
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/GuLoader-DanishObf-JS_1d58e0f729da_1d58e0f729da9755a6cdfb0a3aee3eb0c7ee816afcae0ff16d2ba5dc49a3d71f.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/GuLoader-DanishObf-JS_1d58e0f729da9755.js`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：意大利语季度预算双扩展名 `.pdf.js` 投递与宿主接管

* **行为序列与强迫交互**：
  1. 攻击者借年末财务核算窗口向企业财务人员投递双扩展名脚本附件 `Budgetperlultimotrimestredellanno..pdf.js`，利用 Windows 默认隐藏已知扩展名的交互习惯使其外观近似 PDF 文档。
  2. 文件末尾附带 `// SIG //` 格式签名注释块以增强可信外观；受害者双击后由 `wscript.exe` 直接解释运行。
* **真实诱骗原话 / 界面文案**：

> **【伪装投递文件名（原档案记录）】**
> * `"Budgetperlultimotrimestredellanno..pdf.js"`（意大利语：“本年度最后一个季度预算..pdf.js”）
>
> **【签名块内嵌证书主体字段（解码自本地实样第 1845–1920 行 DER 证书）】**
> * `"O=Brune"` / `"OU=Beredskab Miljberedskaberne Preconsoidate"` / `"CN=Brune"`（签名证书组织、部门与公用名字段）

#### 阶段 2：丹麦语词典数组稀释、死代码分支与 `WScript.Sleep` 延时

* **行为序列与强迫交互**：
  1. 脚本首部定义大量丹麦语/英语长复合词数组与哑函数（如 `begyndelsestidspunktets`、`Undemagnetizable`、`Besatte`、`Pathometabolism`），夹杂无符号右移 `>>>`、`Math.tan`/`Math.atan` 不可达条件分支与大段多行伪装文本注释，大幅压低脚本特征密度。
  2. 实样第 104 行嵌入 `WScript.Sleep(152)` 延时调用以消耗或规避自动化沙箱静态超时窗口。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：十六进制异或解码、`eval()` 接管与静态边界

* **行为序列与强迫交互**：
  1. 解码函数 `Alkahestica`（第 1509–1772 行）按两字符步进读取十六进制编码串，经 `parseInt(..., 16)` 转换后与密钥串 `charCodeAt` 逐字节异或，再通过 `String.fromCharCode` 拼接至 `Understes` 变量。
  2. 第 1506 行调用 `eval(Thebes)` 执行重构后的二阶段载荷；静态边界说明：本 `.js` 实样为静默无界面加载器（无假密码框或银行登录 UI），明文字节层不含外联 URL，下游 `GuLoader` 加密 Shellcode 与 `AgentTesla`/`Remcos`/`FormBook` 窃密载荷归属依据原档案情报记录。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **脚本结构与解码机制锚点（核验自本地实样 `1d58e0f7...js`，251,087 字节）**：

```text
Format     : Plaintext JScript (1,920 lines, 251,087 bytes, magic: 0d0a0d0a76617220)
Sig Block  : // SIG // PKCS#7 block (L1845-1920, Subject CN=Brune)
Obfuscation: Danish/English dictionary arrays + dead arithmetic/bitshift branches + block-comment prose
AntiSandbox: WScript.Sleep(152) (L104)
Decoder    : Alkahestica() hex-pair parseInt(...,16) XOR key.charCodeAt -> String.fromCharCode -> eval(Thebes) (L1506)
```

* **对抗架构与防御缓解**：
  * **架构原理（执行 / 防御规避）**：通过双扩展名社工命名诱发点击，以海量自然语言字典变量、不可达分支和跨千行块注释掩盖核心 XOR 解码器，将实际外联地址与下载动作隐藏在加密字符串内，并附加自签形式签名块迷惑浅层规则。
  * **防御缓解措施**：在邮件网关与终端策略层面阻断 `.pdf.js` 等双扩展名脚本执行；对包含大规模无引用字典数组、`WScript.Sleep`、十六进制异或解码循环及 `eval()` 动态执行的 JScript 实施阻断，并校验证书链可信度而非仅信任 `// SIG //` 结构。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本档案记录及本地落盘实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/1d58e0f729da9755a6cdfb0a3aee3eb0c7ee816afcae0ff16d2ba5dc49a3d71f/](https://bazaar.abuse.ch/sample/1d58e0f729da9755a6cdfb0a3aee3eb0c7ee816afcae0ff16d2ba5dc49a3d71f/)
  * **SHA-256**：`1d58e0f729da9755a6cdfb0a3aee3eb0c7ee816afcae0ff16d2ba5dc49a3d71f`（本地归档 ZIP SHA-256：`2b69713d8c2752dd2a0df1e9e19a78aa6a4f3a60876fdc01ac1af8852439a550`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/GuLoader-DanishObf-JS_1d58e0f729da_1d58e0f729da9755a6cdfb0a3aee3eb0c7ee816afcae0ff16d2ba5dc49a3d71f.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/GuLoader-DanishObf-JS_1d58e0f729da9755.js`
