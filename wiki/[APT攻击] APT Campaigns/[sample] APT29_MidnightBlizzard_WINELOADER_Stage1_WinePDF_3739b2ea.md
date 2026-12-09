# [sample] 俄 SVR APT29（Midnight Blizzard）外交品酒会 WINELOADER 一阶段 wine.pdf（驻印使馆邀请函 PDF 外链引流实样）

* **攻击类型**：APT 外交鱼叉钓鱼 · 冒充驻外使馆活动邀请函的 PDF 外链注解引流（投递一阶段载体）
* **活跃时间与地区**：2024-03-02（首次捕获/归档，文档内诱饵活动日期为 `Friday, February 2th`） · 面向欧洲驻外使馆外交人员定向投递 · 归属俄罗斯对外情报局（SVR）关联 APT29（Midnight Blizzard / Cozy Bear） · 与同日二阶段 `wine.hta`（`1c759307`）及三周后德国政党晚宴 `invite.hta`（`a0f183ea`）构成同系列外交鱼叉样本链
* **涉事软件与样本**：伪装邮件附件 `wine.pdf`（41,311 字节，`%PDF-1.5`） · 冒充身份 `The Ambassador of India`（印度大使馆公函编号 `No. 15/634/2024`） · 恶意跳转域名 `hxxps://seeceafcleaners[.]co[.]uk/wine[.]php`（利用被攻陷的英国保洁公司合法站点作一阶段中转） · 恶意家族 `APT29 (Midnight Blizzard / WINELOADER)` · SHA-256：`3739b2eae11c8367b576869b68d502b97676fb68d18cc0045f661fbe354afcb9` · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/APT29_(Midnight_Blizzard_WINELOA_3739b2eae11c_3739b2eae11c8367b576869b68d502b97676fb68d18cc0045f661fbe354afcb9.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/APT29_(Midnight_Blizzard_WINELOA_3739b2eae11c8367.pdf`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冒充外交使馆发送品酒会鱼叉附件

* **行为序列与强迫交互**：
  1. 攻击者冒充印度驻外使馆，向欧洲外交机构人员发送品酒会邀请主题的鱼叉邮件，并附带名为 `wine.pdf`（41,311 字节）的 PDF 邀请函附件。
  2. 邮件本身不直接附带可疑可执行文件，亦不在正文暴露恶意脚本，而是以常规外交礼宾文档诱导收件人打开 PDF 查阅活动安排。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：PDF 正文假借使馆问卷诱导点击外链注解

* **行为序列与强迫交互**：
  1. 外交官打开 `wine.pdf` 后，文档顶部显示公函编号 `No. 15/634/2024` 及配图（PDF 内嵌 3 张 `DCTDecode` 图像对象），正文以印度大使名义邀请外交使团工作人员参加在印度官邸举办的品酒活动。
  2. 正文声称参会须为每位员工填写问卷并回传，并引导收件人点击文档中指向“活动信息与参会表格官网”的链接。
  3. 当收件人点击文档内嵌的 3 处 `/Annot/Subtype/Link` 链接区域（分别位于坐标 `[56.693 472.939 155.707 496.089]`、`[56.693 357.189 117.207 380.339]` 与 `[477.793 380.339 538.657 403.489]`）时，PDF 阅读器触发 `/URI` 跳转至被攻陷的英国合法中小企业站点 `hxxps://seeceafcleaners[.]co[.]uk/wine[.]php`。
* **真实诱骗原话 / 界面文案**：

> **【PDF 伪造外交邀请函正文（`wine.pdf` 第 1 页原文）】**
> * `"No. 15/634/2024"`（中文直译：「第 15/634/2024 号」）
> * `"The Ambassador of India has the pleasure to invite the staff of the Diplomatic mission for a wine tasting event that will take place at the Indian Residence, on Friday, February 2th."`（中文直译：「印度大使荣幸邀请外交使团全体工作人员参加将于 2 月 2 日星期五在印度官邸举行的品酒活动。」）
> * `"To participate in the event, please fill out a questionnaire for each employee and send it by a return email within the next few days. Invitations will be send in due time."`（中文直译：「如需参加活动，请在未来几天内为每位员工填写一份问卷并通过回复邮件寄回。正式请柬将适时发出。」）
> * `"You can find all the necessary information about the event, as well as the form for participation on our website."`（中文直译：「您可以在我们的网站上找到有关该活动的全部必要信息以及参会报名表。」）

#### 阶段 3：中转站引流下载并触发二阶段 WINELOADER 载荷

* **行为序列与强迫交互**：
  1. 受害者访问 `hxxps://seeceafcleaners[.]co[.]uk/wine[.]php` 后，由被攻陷站点下发包含二阶段 HTA 载荷的压缩包（与同日捕获的 `wine.hta` `1c759307` 构成配对投递链）。
  2. 受害者解压并运行其中的 `wine.hta` 后，由 `mshta.exe` 渲染内嵌图文品酒会邀请函，同时在后台静默释放并侧载 `WINELOADER` 模块化后门（具体二阶段脚本与落地页响应超出本 PDF 单包静态边界）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **PDF 注释链接与图像结构静态提取（实样 `3739b2ea...pdf`，41,311 字节，`%PDF-1.5`）**：
  * 文档中 `/OpenAction[1 0 R /XYZ null null 0]` 仅用于打开第 1 页的视图定位，真正承载外部引流逻辑的是页面内嵌的 3 个 `/Annot/Subtype/Link` 注释对象，全部指向同一被黑英国站点 `wine.php`：
```text
/OpenAction[1 0 R /XYZ null null 0]
/Annots[
/Annot/Subtype/Link/Border[0 0 0]/Rect[56.693 472.939 155.707 496.089]/A<</Type/Action/S/URI/URI(https://seeceafcleaners.co.uk/wine.php)>>
/Annot/Subtype/Link/Border[0 0 0]/Rect[56.693 357.189 117.207 380.339]/A<</Type/Action/S/URI/URI(https://seeceafcleaners.co.uk/wine.php)>>
/Annot/Subtype/Link/Border[0 0 0]/Rect[477.793 380.339 538.657 403.489]/A<</Type/Action/S/URI/URI(https://seeceafcleaners.co.uk/wine.php)>>
```
  * PDF 字体与媒体资源包含 `BAAAAA+JamrulNormal`、`CAAAAA+DejaVuSans` 字体以及 3 组带透明遮罩（`/SMask`）的 `DCTDecode` JPEG 图像（尺寸分别为 `184x117`、`330x93`、`152x211`），用于模拟正式大使馆公函视觉排版。
* **静态对抗特征**：
  * **无本地恶意载荷**：PDF 本体不包含任何 JavaScript（`/JS`）或内嵌可执行流（`/EmbeddedFile`），完全依赖人工阅读后的社交工程点击跳出至外部网页。
  * **高信誉被黑中小站点中转**：利用 `seeceafcleaners[.]co[.]uk`（英国合法保洁企业域名）充当一阶段分流节点，绕过邮件网关与纯文本链接黑名单对新注册恶意域名的拦截。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇由原样本归档记录及本地实样静态逆向直接整理，关联父级事件档案 `wiki/[APT攻击] APT Campaigns/[APT] APT29 Cozy Bear假冒外交品酒会与政党晚宴PDF诱饵投放WINELOADER后门.md`）
* **真实下载样本**：
  * 来源池：`live_malwarebazaar` · SHA-256：`3739b2eae11c8367b576869b68d502b97676fb68d18cc0045f661fbe354afcb9`
  * 本地样本总库原始归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/APT29_(Midnight_Blizzard_WINELOA_3739b2eae11c_3739b2eae11c8367b576869b68d502b97676fb68d18cc0045f661fbe354afcb9.zip`
  * 本地样本总库解包实样：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/APT29_(Midnight_Blizzard_WINELOA_3739b2eae11c8367.pdf`
