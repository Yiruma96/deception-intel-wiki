# [sample] Windows 2026-12 GuLoader 马来西亚大学公文编号 .js 丹麦语数组与尾部签名块混淆实样（b713b4f4）

* **攻击类型**：其他用户行为诱骗 · 高校公文编号命名脚本投递与尾部签名块掩护（执行 / 防御规避）
* **活跃时间与地区**：2026-12-03 首次捕获（MalwareBazaar 归档，标签：`GuLoader, js`） · 原档案记录面向马来西亚玛拉工艺大学（UiTM）2026 年度公文编号伪装主题（与同日意大利语预算样本 `1d58e0f7` 架构同源）；具体受害人数与涉案金额未披露
* **涉事软件与样本**：
  * **诱饵脚本与载体**：原档案记录投递文件名 `UiTM-2026-02619pdf.js`（实测体积 `250,457` 字节 / `1,920` 行明文 JScript，文件头魔数 `0x0d0a0d0a76617220` 即 `\r\n\r\nvar `）
  * **恶意家族与签名块**：情报归属 `GuLoader`（`GuLoader-ForgedSig-JS`）；文件第 1845–1920 行附带 `// SIG //` Authenticode 签名块，内含自签风格证书主体 `O=Fllesklasser`、`OU=Jekasts Gastroatrophia`、`CN=Fllesklasser`（有效期 `2026-10-26` 至 `2027-10-26`）
  * **网络指标边界**：明文脚本层无硬编码 C2 URL，内层逻辑经十六进制异或解码后交由 `eval()` 动态执行
  * **SHA-256**：`b713b4f45549b058a23f8eb056caa669b544311ef989972409cda2e88e7f2bd3`（本地原始归档 ZIP SHA-256：`7fb801f561565c70a9166c848c4a9bbb2888721531f18bec1f60387914bcca80`，体积 `33,956` 字节）
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/GuLoader-ForgedSig-JS_b713b4f45549_b713b4f45549b058a23f8eb056caa669b544311ef989972409cda2e88e7f2bd3.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/GuLoader-ForgedSig-JS_b713b4f45549b058.js`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高校公文编号 `.js` 投递与尾部签名块外观掩护

* **行为序列与强迫交互**：
  1. 攻击者以高校机构文件编号及 `pdf.js` 结尾命名脚本 `UiTM-2026-02619pdf.js`，借助行政公文核查场景诱骗目标用户双击打开。
  2. 脚本末尾附加 WSH 标准注释形式的 `// SIG // ... // SIG // End signature block` 数据块（内嵌非可信第三方自签式证书主体 `Fllesklasser`），试图绕过仅检查文件是否包含签名注释块的浅层静态规则；用户双击后由 `wscript.exe` 直接执行。
* **真实诱骗原话 / 界面文案**：

> **【伪装投递文件名（原档案记录）】**
> * `"UiTM-2026-02619pdf.js"`（冒充马来西亚玛拉工艺大学 UiTM 2026 年度公文编号）
>
> **【签名块内嵌证书主体字段（解码自本地实样第 1845–1920 行 DER 证书）】**
> * `"O=Fllesklasser"` / `"OU=Jekasts Gastroatrophia"` / `"CN=Fllesklasser"`（签名证书组织、部门与公用名字段）

#### 阶段 2：北欧词典数组混淆、位运算哑代码与延时干扰

* **行为序列与强迫交互**：
  1. 主体代码填充丹麦语/英语词典数组（如 `begyndelsestidspunktets`、`Undemagnetizable`、`Besatte` 含 `Vaabenstyringssystems`）与不可达位运算分支（如 `4130649 >>> 7157133`）及大量跨行伪装块注释，掩盖有效指令流。
  2. 第 104 行插入 `WScript.Sleep(152)` 延时调用，拖延或扰动沙箱执行节奏。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：十六进制异或解密、`eval()` 执行与静态边界

* **行为序列与强迫交互**：
  1. 解密函数 `beathe`（第 1509–1772 行）按两字符截取十六进制序列，通过 `parseInt(..., 16)` 与密钥字符串 `charCodeAt` 逐字节异或后经 `String.fromCharCode` 重构为 `Maaleresultatets` 变量内容。
  2. 第 1506 行调用 `eval(Inspektrers)` 执行内存重构脚本；静态边界说明：本 `.js` 实样属静默后台加载器（无假密码弹窗或银行覆盖界面），明文字节层无直接外联 URL，下游 `GuLoader` 壳体注入与窃密载荷归属依据原档案情报标签。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **脚本结构与签名块锚点（核验自本地实样 `b713b4f4...js`，250,457 字节）**：

```text
Format     : Plaintext JScript (1,920 lines, 250,457 bytes, magic: 0d0a0d0a76617220)
Sig Block  : // SIG // PKCS#7 block (L1845-1920, Subject CN=Fllesklasser, OU=Jekasts Gastroatrophia)
Obfuscation: Danish/English dictionary arrays + dummy bitshifts (4130649 >>> 7157133) + block comments
AntiSandbox: WScript.Sleep(152) (L104)
Decoder    : beathe() hex-pair parseInt(...,16) XOR key.charCodeAt -> String.fromCharCode -> eval(Inspektrers) (L1506)
```

* **对抗架构与防御缓解**：
  * **架构原理（执行 / 防御规避）**：在多态词典混淆模板外围附加具备合法格式与随机丹麦语主体名的 `// SIG //` 签名块，利用静态规则对“存在签名头尾标记”的宽松放行策略降低拦截率。
  * **防御缓解措施**：严格实施代码签名信任链校验，禁止仅凭 `// SIG //` 文本块存在即豁免扫描；对同时包含高比例无用字典数组、位运算哑代码、`WScript.Sleep`、异或解码循环与 `eval()` 调用的 `.js` 附件直接拦截。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本档案记录及本地落盘实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/b713b4f45549b058a23f8eb056caa669b544311ef989972409cda2e88e7f2bd3/](https://bazaar.abuse.ch/sample/b713b4f45549b058a23f8eb056caa669b544311ef989972409cda2e88e7f2bd3/)
  * **SHA-256**：`b713b4f45549b058a23f8eb056caa669b544311ef989972409cda2e88e7f2bd3`（本地归档 ZIP SHA-256：`7fb801f561565c70a9166c848c4a9bbb2888721531f18bec1f60387914bcca80`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/GuLoader-ForgedSig-JS_b713b4f45549_b713b4f45549b058a23f8eb056caa669b544311ef989972409cda2e88e7f2bd3.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/GuLoader-ForgedSig-JS_b713b4f45549b058.js`
