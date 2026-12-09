# [sample] UNC4057 欧洲政策简报 Euro50_Compact_Concept_Note_Revised_2026.pdf（八进制转义 /URI 规避实样）

* **攻击类型**：APT 定向鱼叉钓鱼 · 冒充欧洲宏观政策概念书的 PDF 附件及八进制转义 `/URI` 链接规避检测
* **活跃时间与地区**：2026-11-16（首次捕获/归档） · 面向匈牙利及欧洲政经智库与政策机构定向投递（样本标签 `HUN`） · 归属追踪编号 `UNC4057` · 原文未披露具体发案数量与感染规模
* **涉事软件与样本**：伪装政策简报附件 `Euro50_Compact_Concept_Note_Revised_2026.pdf`（519,279 字节，6 页，`%PDF-1.4` 格式，由 Microsoft Word 2016 生成） · 归属家族 `UNC4057` · 八进制编码落地跳转 URL `hxxps://swiftoak[.]com/colobus_24e89e/freestpewitsatoms[.]php?AT=cbjey723fvbnwl8fgrevhbnwa3dj28f4hkg`（含 35 位逐目标追踪令牌 `AT=`） · 无内嵌密码输入框（`has_pwd_input=false`） · SHA-256：`30f70aff08c856d470933a9d1f0d8387723ebd7141c0131e85808ba22ed7e633` · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/UNC4057_30f70aff08c8_30f70aff08c856d470933a9d1f0d8387723ebd7141c0131e85808ba22ed7e633.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/UNC4057_30f70aff08c856d4.pdf`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以修订版欧洲政策简报投递鱼叉 PDF 附件

* **行为序列与强迫交互**：
  1. 攻击者以欧洲政经智库与政策界关注的宏观议题为掩护，将 6 页、519 KB 的高保真政策简报命名为 `Euro50_Compact_Concept_Note_Revised_2026.pdf` 定向发送至匈牙利等欧洲目标邮箱。
  2. 文档内部不含传统 `/JS` 脚本或 `/EmbeddedFile` 可执行附件，而是将外部链接动作藏入 `/Annot /Subtype /Link` 注释对象中，并对 `/URI` 字符串关键分隔符进行八进制转义，以逃避基于明文 `https://` 正则提取的邮件网关审查。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导点击文档超链接触发规范解码并携带专属令牌跳转

* **行为序列与强迫交互**：
  1. 受害者在 Adobe Acrobat 或 Chrome 等符合 PDF 规范的阅读器中打开这份 6 页政策文档后，阅读器自动将八进制转义序列 `\072\057\057`（`://`）、`\056`（`.`）、`\137`（`_`）、`\077`（`?`）与 `\075`（`=`）反序列化还原。
  2. 当收件人点击文档内预设的参考或下载超链接注释区域时，浏览器随即携带目标专属追踪令牌参数 `AT=cbjey723fvbnwl8fgrevhbnwa3dj28f4hkg` 访问远端落地页 `hxxps://swiftoak[.]com/colobus_24e89e/freestpewitsatoms[.]php`，由服务端依据追踪令牌判定目标身份并投递后续钓鱼页面或二阶段载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（本地核验显示 PDF 正文页面未包含可直接提取的明文文本或 UI 密码输入框）。

---

### 真实样本静态逆向与代码对抗特征

* **PDF 八进制转义 `/URI` 注释对象静态提取（实样 `30f70aff...pdf`，519,279 字节，`%PDF-1.4`）**：
  * 样本内嵌多处 `/Annot /Subtype /Link` 的 `/URI` 字段均采用标准 PDF 八进制字符转义语法混淆完整域名与参数：
```text
原始字节流：
/URI (https\072\057\057swiftoak\056com\057colobus\13724e89e\057freestpewitsatoms\056php\077AT\075cbjey723fvbnwl8fgrevhbnwa3dj28f4hkg)

规范解码后：
https://swiftoak[.]com/colobus_24e89e/freestpewitsatoms[.]php?AT=cbjey723fvbnwl8fgrevhbnwa3dj28f4hkg
```
* **静态对抗与分析边界特征**：
  * **PDF 语法层八进制转义绕过**：刻意对标准 ASCII 符号（`:` `/` `.` `_` `?` `=`）使用 `\ddd` 八进制编码，使未完整实现 PDF 字符串反序列化的静态 URL 抽取器与安全网关返回空链接清单。
  * **逐目标追踪令牌**：URL 末尾附带 35 位随机标识 `AT=cbjey723fvbnwl8fgrevhbnwa3dj28f4hkg`，用于统计点击回执及面向特定受害者下发差异化响应。
  * **分析边界说明**：样本欺骗链止于外链注释跳转，文件自身不包含本地登录表单或内嵌二进制载荷，远端 PHP 落地页实际返回内容需结合动态访问上下文进一步核验。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇由原样本归档记录及本地实样静态核验整理，关联父级事件档案 `wiki/[APT攻击] APT Campaigns/[APT] APT28（Forest Blizzard）Operation RoundPress Webmail XSS静默窃密.md`）
* **真实下载样本**：
  * 来源池：`live_malwarebazaar` · SHA-256：`30f70aff08c856d470933a9d1f0d8387723ebd7141c0131e85808ba22ed7e633`
  * 本地样本总库原始归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/UNC4057_30f70aff08c8_30f70aff08c856d470933a9d1f0d8387723ebd7141c0131e85808ba22ed7e633.zip`
  * 本地样本总库解包实样：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/UNC4057_30f70aff08c856d4.pdf`
