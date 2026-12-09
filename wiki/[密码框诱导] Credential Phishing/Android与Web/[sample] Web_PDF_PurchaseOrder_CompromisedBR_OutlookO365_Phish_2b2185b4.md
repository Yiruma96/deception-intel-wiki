# [sample] Web 采购订单 PO.pdf 凭据钓鱼（滥用被黑巴西网站路径伪装 mail.outlookoffice365.com.html 实样）

* **攻击类型**：Web 凭据钓鱼（Credential Phishing）· B2B 采购订单 PDF 诱饵内嵌 `/URI` 跳转 + 失陷巴西商业站点路径与文件名伪装（`mail.outlookoffice365.com.html`）
* **活跃时间与地区**：首次捕获于 2024-09-21（来源池 `live_malwarebazaar`）；外部跳转端点寄生于被入侵的巴西合法商业网站（`romacul.com.br`）；单样本文件大小 `57,684` 字节
* **涉事软件与样本**：
  * **原始交付文件名**：`PO.pdf`
  * **恶意家族**：`O365-PDF-CompromisedWP-Phish`
  * **伪装品牌与界面**：Adobe PDF（`"Secured PDF Online Document"` / `"View On Adobe"`）及 Microsoft Outlook / Office 365
  * **文档生成元数据**：`Creator: Chromium` / `Producer: GPL Ghostscript 9.52`
  * **PDF 内嵌 `/URI` 钓鱼地址**：`hxxps://romacul[.]com[.]br/workshop/wp-content/mail[.]outlookoffice365[.]com[.]html`
  * **关联父级事件**：`[事件] 伪造Microsoft Azure信息保护与Outlook登录动画HTML附件定向窃取外交政务凭据`
  * **SHA-256**：`2b2185b4b4e1182d3bef95fc79cf92406f2f4df513a30bef3c715874eb02444f`
  * **本地样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/raw_archives/O365-PDF-CompromisedWP-Phish_2b2185b4b4e1_2b2185b4b4e1182d3bef95fc79cf92406f2f4df513a30bef3c715874eb02444f.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/payloads/O365-PDF-CompromisedWP-Phish_2b2185b4b4e1182d.pdf`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：采购订单 PDF 诱饵投递与模糊商业单据界面展示

* **行为序列与强迫交互**：
  1. 攻击者以 B2B 采购订单（Purchase Order）为业务由头向目标企业采购或财务人员投递附件 `PO.pdf`。
  2. 受害者打开这份单页 PDF 后，画面展示一张刻意模糊处理的商业单据/汇款通知图像：隐约可见 `Supply`、`Qty`、`Unit`、`Price` 表格以及醒目的红色 `APPROVED` 核准印章，正中央叠加红色 Adobe PDF 图标、提示标题与蓝色 `"View On Adobe"` 按钮，诱导收件人点击前往“在线安全查看加密订单”。
* **真实诱骗原话 / 界面文案**：

> **【PDF 诱饵页叠加提示文案】**
> * 中心提示标题：`"Secured PDF Online Document"`（受保护的在线 PDF 文档）
> * 行动按钮文案：`"View On Adobe"`（在 Adobe 上查看）
> * 背景模糊扫描单据可见字样：`"APPROVED"`（已批准）

![阶段 1 实景（本机实拍，SHA-256 前缀 2b2185b4b4e1）：PO.pdf 打开后呈现模糊处理过的供货表格与带红色 APPROVED 印章的扫描文档图像，中央叠加红色 PDF 图标、"Secured PDF Online Document" 标题及蓝色 "View On Adobe" 诱导按钮](../../assets/samples/web/2b2185b4b4e1_offline_browser.png)

#### 阶段 2：点击按钮通过 `/URI` 跳往失陷巴西站点的品牌伪装路径

* **行为序列与强迫交互**：
  1. 受害者点击 `"View On Adobe"` 按钮区域后，PDF 内嵌的 `/URI` 超链接将其引导至被黑巴西合法站点 WordPress 目录下的钓鱼页：`hxxps://romacul[.]com[.]br/workshop/wp-content/mail[.]outlookoffice365[.]com[.]html`。
  2. 攻击者一方面借助合法域 `romacul.com.br` 的长期域名信誉规避链接拦截，另一方面在 URL 末段文件名中写入 `mail.outlookoffice365.com.html`，欺骗在浏览器地址栏仅快速扫视末尾字符的企业人员。
* **真实诱骗原话 / 界面文案**：本阶段为 PDF `/URI` 链接跳转，末段路径以 `mail.outlookoffice365.com.html` 冒充微软办公邮箱域名。

#### 阶段 3：外部着陆页伪造加密文档/邮箱解锁框收割 M365 凭据（基于外链边界与同序列参照）

* **行为序列与强迫交互**：
  1. 需明确说明：本地 `PO.pdf` 本体不含密码输入控件（`has_pwd_input=false`），实际的邮箱与密码采集发生在被黑 WordPress 站点托管的外部着陆页（`mail.outlookoffice365.com.html` 远端页面未落盘，仅作外链行为边界记录）。
  2. 在该类在线单据/Outlook 凭据钓鱼落地页中，通常会以模糊单据作为背景遮罩，弹出要求输入企业 M365 邮箱与密码的登录框，窃取账号后用于下游商业邮件诈骗（BEC）。
* **真实诱骗原话 / 界面文案**：外部着陆页原话未包含在本地 PDF 样本内；同序列加密 PDF 解锁登录模态框常见引导文案如 `"ADOBE PDF — SIGN IN TO VIEW DOCUMENT"`（登录以查看文档）与 `"View Document"`（见同序列参照截图）。

![阶段 3 实景（同序列真实样本参照，用于说明点击按钮后外部着陆页展开的加密文档解锁弹窗形态）：模糊发票背景上弹出登录模态框，显示 "Adobe PDF"、"SIGN IN TO VIEW DOCUMENT"、邮箱框、密码框及红色 "View Document" 按钮](../../assets/samples/web/db7d62a6f2ef_offline_browser.png)

---

### 真实样本静态逆向与代码对抗特征

* **Chromium 打印转换生成的无脚本 PDF 跳板**：样本由 `Chromium` 经 `GPL Ghostscript 9.52` 导出为单页静态 PDF，将模糊发票底图与伪造的 `View On Adobe` 按钮栅格化/排版后，仅通过标准 PDF `/URI` 注解指向外部失陷站点：

```text
/Producer (GPL Ghostscript 9.52)
/Creator  (Chromium)
/URI (https://romacul.com.br/workshop/wp-content/mail.outlookoffice365.com.html)
```

* **失陷 WordPress 宿主与末段文件名欺骗**：外链地址组合了正常巴西企业域 `romacul[.]com[.]br`、典型 WordPress 失陷目录 `/workshop/wp-content/` 以及仿冒微软邮箱域名的静态文件名 `mail[.]outlookoffice365[.]com[.]html`，同时利用域名白信誉与路径品牌词进行双层掩护。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无（本篇为基于本地在野捕获实样字节级逆向的独立样本分析档案，样本来源池为 `live_malwarebazaar`）
* **真实下载样本**：
  * `MalwareBazaar` 捕获实样（`live_malwarebazaar`，`2024-09-21`）｜完整 SHA-256：`2b2185b4b4e1182d3bef95fc79cf92406f2f4df513a30bef3c715874eb02444f`
  * 本地归档路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/raw_archives/O365-PDF-CompromisedWP-Phish_2b2185b4b4e1_2b2185b4b4e1182d3bef95fc79cf92406f2f4df513a30bef3c715874eb02444f.zip`
  * 本地解包载荷路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/payloads/O365-PDF-CompromisedWP-Phish_2b2185b4b4e1182d.pdf`
