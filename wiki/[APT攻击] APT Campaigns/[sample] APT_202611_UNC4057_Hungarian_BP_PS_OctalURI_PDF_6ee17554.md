# [sample] APT 2026-11 UNC4057 匈牙利语定向诱饵 BP_PS_kapcsolata.pdf（八进制转义 /URI 规避提取实样）

* **攻击类型**：APT 国家级鱼叉钓鱼（匈牙利语内部联络文档 PDF 诱饵 · 八进制转义 `/URI` 规避邮件网关静态 URL 提取与逐受害者追踪跳转）
* **活跃时间与地区**：2026-11-05（首次捕获，`live_malwarebazaar`） · 匈牙利（`HUN`）定向政企目标（Cross-Platform PDF 载体） · 原旧档案未披露具体投递份数与感染规模
* **涉事软件与样本**：诱饵文档 `BP_PS_kapcsolata.pdf`（`543,825` 字节，6 页，元数据生成工具 `Adobe PDF Services` / 创建工具 `Microsoft Word 2019` / 作者字段 `Leah Berry`）；追踪组织 `UNC4057-OctalPDF-Phish`（情报标签：`apt, HUN, pdf, UNC4057`；挂载父页 `[[[APT] APT29 Cozy Bear假冒外交品酒会与政党晚宴PDF诱饵投放WINELOADER后门]]`）；解码后外链指标（已去活）`hxxps://deducationist[.]com/rejets_6bc7c1/zibethdisowntexter[.]php?Sabo=vsbejyf63fwhrvbhk4u8wy7gerh`；SHA-256 `6ee17554545ebe2c31f1462e2758e1e16b0b5aacef1274ff6c57345b79eab1e2`；样本总库路径 `样本总库_All_Samples/05_APT与其他_APT_and_Other/Cross-Platform/malicious_samples/raw_archives/UNC4057-OctalPDF-Phish_6ee17554545e_6ee17554545ebe2c31f1462e2758e1e16b0b5aacef1274ff6c57345b79eab1e2.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Cross-Platform/malicious_samples/payloads/UNC4057-OctalPDF-Phish_6ee17554545ebe2c.pdf`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以匈牙利语内部联络文档名义投递并规避邮件网关检测

* **行为序列与强迫交互**：
  1. 攻击者以 `BP_PS_kapcsolata.pdf`（匈牙利语意为“BP 与 PS 联络/关联文件”）作为鱼叉邮件诱饵附件投递至匈牙利定向目标。
  2. 文档内的恶意跳转动作对完整 URL 实施 PDF 八进制转义编码，使未执行 PDF 词法反转义的邮件安全网关与正则提取器无法直接匹配明文 `https://` 特征，从而放行附件送达收件人。
* **真实诱骗原话 / 界面文案**：

> **【文档文件名伪装】**
> * `"BP_PS_kapcsolata.pdf"`（匈牙利语直译：「BP 与 PS 联络/关联文件」）

#### 阶段 2：诱导打开 6 页 PDF 并点击带受害者专属追踪令牌的链接

* **行为序列与强迫交互**：
  1. 目标收件人打开共 6 页的 PDF 文档后，点击文档内嵌入的超链接注释（`/Annots` `/URI`）。
  2. PDF 阅读器自动解析八进制转义字符，将受害者浏览器重定向至携带逐受害者独立追踪参数（`?Sabo=vsbejyf63fwhrvbhk4u8wy7gerh`）的 `deducationist[.]com` 远端 PHP 门户，由服务端依据一次性令牌控制后续凭据收割或载荷投递。
  3. 静态分析边界说明：由于 PDF 正文内容流经过压缩编码（`printable_ratio = 0.73`），文档页面内的具体匈牙利语正文诱导文案以及远端站点的后续载荷投递（如是否最终落入 WINELOADER 后门）无法仅凭外层未解压字节直接核验；文档自身亦不含密码输入框（`has_pwd_input = false`）。
* **真实诱骗原话 / 界面文案**：原文未披露解压后的具体页面正文话术。

---

### 真实样本静态逆向与代码对抗特征

* **文档元数据与结构特征**：文件大小 `543,825` 字节，共 `6` 页，`printable_ratio = 0.73`；PDF 元数据记录由 `Adobe PDF Services` 生成、经 `Microsoft Word 2019` 创建，作者元数据为 `'Leah Berry'`。
* **PDF 八进制转义 `/URI` 逃逸实证**：
  * 文档在 `/Annots` `/URI` 字段中将 `:`（`\072`）、`/`（`\057`）、`.`（`\056`）、`_`（`\137`）、`?`（`\077`）、`=`（`\075`）全部替换为八进制转义序列：
```text
https\072\057\057deducationist\056com\057rejets\1376bc7c1\057zibethdisowntexter\056php\077Sabo\075vsbejyf63fwhrvbhk4u8wy7gerh
```
  * 词法规范解码后对应去活 URL（附一对一定向追踪参数 `?Sabo=`）：
```text
hxxps://deducationist[.]com/rejets_6bc7c1/zibethdisowntexter[.]php?Sabo=vsbejyf63fwhrvbhk4u8wy7gerh
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无新增外部网页 URL（原档案归档来源为 `live_malwarebazaar`，挂载关联事件页：`[[[APT] APT29 Cozy Bear假冒外交品酒会与政党晚宴PDF诱饵投放WINELOADER后门]]`）。
* **真实下载样本**：
  * 完整 SHA-256：`6ee17554545ebe2c31f1462e2758e1e16b0b5aacef1274ff6c57345b79eab1e2`
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Cross-Platform/malicious_samples/raw_archives/UNC4057-OctalPDF-Phish_6ee17554545e_6ee17554545ebe2c31f1462e2758e1e16b0b5aacef1274ff6c57345b79eab1e2.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Cross-Platform/malicious_samples/payloads/UNC4057-OctalPDF-Phish_6ee17554545ebe2c.pdf`
  * 本地维基归档实样路径：`诱骗类调研wiki/corpus/samples/unpacked/6ee17554545ebe2c/6ee17554545ebe2c31f1462e2758e1e16b0b5aacef1274ff6c57345b79eab1e2.pdf`
