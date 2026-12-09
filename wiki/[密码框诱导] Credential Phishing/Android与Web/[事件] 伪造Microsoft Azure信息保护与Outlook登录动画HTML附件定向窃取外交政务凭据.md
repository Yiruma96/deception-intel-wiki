# [事件] 伪造Microsoft Azure信息保护与Outlook登录动画HTML附件定向窃取外交政务凭据

* **攻击类型**：密码框诱导（Credential Phishing） · 定向鱼叉式 HTML 附件钓鱼、高仿 Outlook Web 登录动画与 Microsoft Azure Information Protection (AIP) 加密文档解锁伪装、SaaS 表单平台凭据回传；关联 B2B 采购订单 PDF 外链跳板至被黑 WordPress 站点仿冒 Outlook O365 登录页
* **活跃时间与地区**：主事件面向欧洲外交及政府机构人员投递（原档案未披露具体起止日期、投递总量与受影响人员规模）；关联实测在野样本 `O365-PDF-CompromisedWP-Phish`（`2b2185b4`）于 `2024-09-21` 首次捕获，滥用巴西被黑 WordPress 站点路径实施 B2B 采购钓鱼
* **涉事软件与样本**：
  * **仿冒品牌与平台**：Microsoft Outlook Web、Microsoft Azure Information Protection (AIP)、Microsoft 365 (O365)、Adobe PDF 在线文档查看器（关联实样）
  * **诱饵载体与文件**：伪装俄乌和谈或欧盟薪资新规等敏感主题 HTML 钓鱼附件（内嵌约 2.6 MB 模糊化 PDF 底图）；关联实样 `PO.pdf`（`57,684` 字节，由 GPL Ghostscript 9.52 生成）
  * **涉诈域名与回传通道**：合法无服务器表单平台 `formcarry[.]com`（通过 `XMLHttpRequest` 接收窃取凭据）；关联实样外链 `hxxps://romacul[.]com[.]br/workshop/wp-content/mail[.]outlookoffice365[.]com[.]html`（滥用巴西被黑合法域 `romacul[.]com[.]br`）
  * **恶意家族**：`O365-PDF-CompromisedWP-Phish`（关联实样）
  * **本地落盘实样哈希**：SHA-256 `2b2185b4b4e1182d3bef95fc79cf92406f2f4df513a30bef3c715874eb02444f`（样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/raw_archives/O365-PDF-CompromisedWP-Phish_2b2185b4b4e1_2b2185b4b4e1182d3bef95fc79cf92406f2f4df513a30bef3c715874eb02444f.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/payloads/O365-PDF-CompromisedWP-Phish_2b2185b4b4e1182d.pdf`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：鱼叉邮件投递与敏感议题 / 商业单据诱饵触达

* **行为序列与强迫交互**：
  1. **主事件（外交政务 HTML 附件路线）**：攻击者向欧洲外交及政府机构人员发送定向鱼叉邮件，随信投递高仿真 HTML 钓鱼附件，附件文件名伪装为俄乌和谈或欧盟薪资新规等敏感政务主题，诱导收件人在本地浏览器中打开附件。
  2. **关联变体（B2B 采购订单 PDF 外链跳板 `2b2185b4`）**：攻击者向企业采购人员投递名为 `PO.pdf`（57,684 字节）的采购订单诱饵 PDF，文件内不含本地密码输入框，而是嵌入 `/URI` 外链，诱导收件人点击在线查看所谓的加密采购订单。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 附件文件名及邮件主题伪装为俄乌和谈或欧盟薪资新规等敏感外交与政务议题；关联 `PO.pdf` 实样则以采购订单名义诱导收件人点击链接「在线查看加密订单」。

#### 阶段 2：本地加载过渡动画与加密文档遮罩铺垫

* **行为序列与强迫交互**：
  1. **主事件（3 秒高仿 Outlook Web 过渡动画）**：受害者在浏览器打开离线 HTML 附件后，页面首先自动播放持续约 3 秒的高仿 Outlook Web 登录加载过渡动画，依次轮播登录状态提示，随后底层渲染一张经过 CSS 模糊滤镜处理的 2.6 MB 内嵌 PDF 文档底图，并锁定页面滚动。
  2. **关联实样（假 PDF 在线查看器与被黑域路径伪装）**：在 `PO.pdf`（`2b2185b4`）实样链路中，受害者点击文档内 `/URI` 后跳转至被黑巴西合法 WordPress 站点路径 `hxxps://romacul[.]com[.]br/workshop/wp-content/mail[.]outlookoffice365[.]com[.]html`，通过在 URL 末段文件名写入 `mail.outlookoffice365.com.html` 误导快速扫视地址栏的用户；脱机渲染前置界面则展示带表格与红色 `APPROVED` 印章的模糊扫描单据底图，叠加红色 PDF 图标与蓝色引导按钮，诱导进一步解锁文档。
* **真实诱骗原话 / 界面文案**：

> **【HTML 过渡动画状态文案（主事件）】**
> * `"Signing in..."`（正在登录……）
> * `"Verifying credentials..."`（正在验证凭据……）
> * `"Opening mailbox..."`（正在打开邮箱……）
>
> **【前置 PDF 遮罩界面文案（关联实样 `2b2185b4b4e1` 实拍）】**
> * `"Secured PDF Online Document"`（受保护的 PDF 在线文档）
> * `"View On Adobe"`（在 Adobe 上查看）
> * `"APPROVED"`（底图印章：已批准）

![阶段 2 实景（本机实拍）：关联实样 PO.pdf（2b2185b4b4e1）前置诱饵页脱机浏览器渲染画面，展示含表格与红色 APPROVED 印章的模糊扫描单据、红色 PDF 图标、“Secured PDF Online Document”提示及蓝色“View On Adobe”按钮](../../assets/samples/web/2b2185b4b4e1_offline_browser.png)

#### 阶段 3：预填目标邮箱的 AIP / 文档解锁登录模态框强迫交互

* **行为序列与强迫交互**：
  1. 在模糊化 PDF 文档遮罩之上，HTML 页面弹出仿冒 **Microsoft Azure Information Protection (AIP)** 文档受保护凭据验证弹窗（关联 PDF 链路则展示对应的受保护文档登录解锁模态框）。
  2. 页面在 HTML 中直接将受害者的真实政务/企业邮箱地址预填充至可见与隐藏表单域，仅要求受害者输入邮箱密码并校验密码最小长度，制造“系统已识别本机企业会话、仅需输入口令完成文档解密/二次核验”的真实感。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（主事件 AIP 弹窗）】**
> * 弹窗仿冒 Microsoft Azure Information Protection (AIP) 受保护文档凭据验证界面，显示预填好的受害者真实政务邮箱并要求输入密码以解除文档保护。
>
> **【同序列加密文档登录框文案（关联机制实拍参照 `db7d62a6f2ef`）】**
> * `"Adobe PDF"`
> * `"SIGN IN TO VIEW DOCUMENT"`（登录以查看文档）
> * `"Password"`（密码输入框占位符）
> * `"View Document"`（查看文档按钮）

![阶段 3 实景（本机实拍 · 同序列机制参照）：脱机浏览器渲染的模糊单据与预填邮箱解锁模态框参照画面，背景为模糊发票文档，弹窗居中显示“SIGN IN TO VIEW DOCUMENT”、预填邮箱地址输入框、Password 输入框及红色“View Document”按钮](../../assets/samples/web/db7d62a6f2ef_offline_browser.png)

#### 阶段 4：SaaS 表单中转回传凭据与去模糊延时感知

* **行为序列与强迫交互**：
  1. 受害者点击提交后，脚本不向攻击者自建恶意域名发送请求，而是通过 `XMLHttpRequest` 将预填邮箱与明文密码提交至合法无服务器表单平台 `formcarry[.]com`，规避传统网络层域名信誉拦截。
  2. 一旦收到 `formcarry[.]com` 上游返回的确认响应，页面立即撤销背景 2.6 MB 内嵌 PDF 的 CSS 模糊滤镜并恢复页面滚动，使受害者误以为“身份验证已通过且文档正常解锁”，从而大幅延迟其对凭据泄露的感知；关联 B2B 采购钓鱼链路则在假 Outlook O365 登录页收割 M365 凭据后用于下游 BEC 商业邮件诈骗。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **主事件 HTML 附件特征**：
  * 单文件自包含约 `2.6 MB` 内嵌 PDF 文档底图数据，结合 CSS 模糊滤镜与 `overflow` 滚动锁定控制阅读状态；
  * 内置约 3 秒定时器驱动 Outlook Web 登录状态动画切换（`Signing in...` → `Verifying credentials...` → `Opening mailbox...`）；
  * 在可见 `<input>` 与隐藏表单域预填受害者定向邮箱地址，前端校验密码最小长度；
  * 借助 `XMLHttpRequest` 将凭据 POST 至合法 SaaS 表单服务 `formcarry[.]com`，收到成功响应后动态移除模糊样式与滚动限制。
* **关联实样 `PO.pdf`（SHA-256 `2b2185b4b4e1182d3bef95fc79cf92406f2f4df513a30bef3c715874eb02444f`）静态实证**：
  * 文件大小 `57,684` 字节，由 `GPL Ghostscript 9.52` 生成；
  * 静态结构校验确认 PDF 本体不含密码输入框（`has_pwd_input=false`），仅通过 `/URI` 动作跳转外部着陆页；
  * `/URI` 目标地址为 `hxxps://romacul[.]com[.]br/workshop/wp-content/mail[.]outlookoffice365[.]com[.]html`，采用“合法被黑巴西 WordPress 域名 + `/wp-content/` 目录 + 末段伪域名文件名 `mail.outlookoffice365.com.html`”的双重混淆结构。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原归档未附外部网页报道 URL（本档案依据既有事件档案及关联本地在野样本实测逆向材料整理）。
* **真实下载样本**：
  * **关联实样 `O365-PDF-CompromisedWP-Phish`（`PO.pdf`）**（来源池：`live_malwarebazaar`，首次捕获 `2024-09-21`）
    * 完整 SHA-256：`2b2185b4b4e1182d3bef95fc79cf92406f2f4df513a30bef3c715874eb02444f`
    * 样本总库归档路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/raw_archives/O365-PDF-CompromisedWP-Phish_2b2185b4b4e1_2b2185b4b4e1182d3bef95fc79cf92406f2f4df513a30bef3c715874eb02444f.zip`
    * 样本总库解包路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/payloads/O365-PDF-CompromisedWP-Phish_2b2185b4b4e1182d.pdf`
    * 本地实验库路径：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2b2185b4b4e1182d\2b2185b4b4e1182d3bef95fc79cf92406f2f4df513a30bef3c715874eb02444f.pdf`
