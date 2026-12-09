# [sample] Web ACHStub_XNZSCHPTIF.svg 银行回单诱饵与 Google DoubleClick 开放重定向钓鱼实样

* **攻击类型**：网页凭据钓鱼 · SVG 脚本走私（滥用广告联盟开放重定向跳板与企业邮箱预填）
* **活跃时间与地区**：2025-08-25 首次捕获（来源：MalwareBazaar） · 伪装美国 ACH 银行转账回单定向投放 · 单包实样大小 `2,293` 字节（纯文本 SVG 投递器）
* **涉事软件与样本**：
  * **恶意家族**：`Kratos-SVG-DoubleClick-Phish`（Kratos SVG 钓鱼套件演进变种）
  * **原始交付文件名**：`ACHStub_XNZSCHPTIF.svg`
  * **滥用白域跳板**：`adclick[.]g[.]doubleclick[.]net/pcs/click?xai=...&adurl=...`（Google DoubleClick 广告点击追踪域）
  * **终局钓鱼域名与预填邮箱**：`hxxps://0z1[.]irtickli[.]com/oVeNZAkenTon/#Xjessica[.]mason@puffer[.]com`
  * **测试桩残留路径**：`hxxp://localhost/kratos/panel-test`（由内置仿射密码解码还原）
  * **样本 SHA-256**：`25657c170ef416de6eeb41082ada598435d18c790ebbdadcf7321d818bdb07ad`
  * **本地样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/raw_archives/Kratos-SVG-DoubleClick-Phish_25657c170ef4_25657c170ef416de6eeb41082ada598435d18c790ebbdadcf7321d818bdb07ad.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/payloads/Kratos-SVG-DoubleClick-Phish_25657c170ef416de.svg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪造银行回单诱饵投递与脱机打开

* **行为序列与强迫交互**：
  1. 攻击者以美国 ACH 银行转账回单为名投递名为 `ACHStub_XNZSCHPTIF.svg` 的邮件附件，利用收款核对或账务确认的业务紧迫感诱导企业员工打开附件。
  2. SVG 文档静态字节内不含任何 `<input type="password">` 表单或 `ACH` 明文提示词，仅包含脚本与英文散文注释，规避静态关键字规则查杀。
  3. 受害者双击附件后由本地浏览器渲染打开。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段邮件正文具体话术；附件原始交付名称记录为 `ACHStub_XNZSCHPTIF.svg`。

#### 阶段 2：内嵌解码守卫触发与 Google DoubleClick 白域跳板重定向

* **行为序列与强迫交互**：
  1. 浏览器执行内嵌 `<script type="application/ecmascript">`，调用 `yoluqo()` 对内置十六进制串 `seyuvo` 执行反转、剔除 `[xqzmv]` 噪声字符与 `(hex - 7) / 3` 仿射逆变换；当校验通过时，脚本激活重定向流程。
  2. 与 2025 年 3 月早期版本直连仿冒域不同，本变种将 `window.location.href` 及隐藏锚点 `<a id="xicebi">` 指向高信誉白域 `adclick[.]g[.]doubleclick[.]net/pcs/click`，通过 `adurl=` 参数携带终局钓鱼网址 `hxxps://0z1[.]irtickli[.]com/oVeNZAkenTon/#Xjessica[.]mason@puffer[.]com`，绕过仅校验首跳域名信誉的邮件网关与防火墙。
  3. 同步将原本 `display:none` 的隐藏锚点切换为 `display:block`，确保自动跳转被阻断时仍保留可点击链接。

* **真实诱骗原话 / 界面文案**：同行为序列脱机跳板参照界面文案如下（说明：本样本通过脚本与白域开放重定向自动外跳，以下为同类脱机 HTML/SVG 文档查看器跳板参照画面实景文字）：

> **【同行为序列参照界面 · 脱机文档查看器跳板卡片】**
> * `"Secure Document Viewer"`（安全文档查看器）
> * `"Click here to view document"`（点击此处查看文档）
> * `"(Mobile device detected)"`（检测到移动设备）
> * `"Protected content - Do not distribute"`（受保护内容 - 请勿分发）

![阶段 2 实景（同行为序列参照）：脱机 HTML/SVG 附件「Secure Document Viewer」前置点击跳板参照，画面显示虚线框卡片、蓝色 Click here to view document 按钮与 Protected content - Do not distribute 提示](../../assets/samples/web/a7184bef3952_offline_browser.png)

#### 阶段 3：到达终局钓鱼页与预填邮箱口令验证

* **行为序列与强迫交互**：
  1. Google DoubleClick 点击追踪接口完成开放重定向，将受害者浏览器无缝跳转至 `hxxps://0z1[.]irtickli[.]com/oVeNZAkenTon/#Xjessica[.]mason@puffer[.]com`。
  2. 落地页解析 URL Fragment 中的受害者邮箱，在伪装的企业文档验证模态框中自动预填账号，引导受害者输入登录密码解锁所谓的转账回单文件。

* **真实诱骗原话 / 界面文案**：同行为序列企业文档口令验证模态框参照界面文案如下（注：本样本仅包含 SVG 跳转投递器，终局落地页未随单包归档，以下为同类预填邮箱文档密码验证页参照画面实景文字）：

> **【同行为序列参照界面 · 预填邮箱文档密码验证页】**
> * `"Enter password"`（输入密码）
> * `"This is a secured Document. Login to Access Document!"`（这是一个受保护文档。请登录以访问文档！）
> * `"Password"`（密码）
> * `"Scanned Document02901.pdf"`（扫描文档占位文件名）
> * `"Download"` / `"Terms of use"` / `"Privacy & cookies"`（下载 / 使用条款 / 隐私与 Cookie）

![阶段 3 实景（同行为序列参照）：解码渲染后的企业账号文档口令验证页参照，画面显示预填邮箱、Enter password 提示、Password 下划线输入框、Scanned Document02901.pdf 文件名与蓝色 Download 按钮，底部附带 Terms of use 与 Privacy & cookies 链接](../../assets/samples/web/8f04100e8545_offline_browser.png)

#### 阶段 4：凭据收割与会话劫持

* **行为序列与强迫交互**：
  1. 受害者输入密码并提交后，恶意落地页收集企业邮箱口令并回传至攻击者服务端。
  2. 攻击者随后接管受害者企业邮箱账户，实施商业邮件诈骗或内部横向渗透。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Kratos 套件跨代际复用指纹**：与 2025-03 捕获的 `Receipt_.svg`（`fa0f8f21`）共享完全一致的 SVG 根节点属性、隐藏锚点 `<a id="xicebi" href="" style="display:none;" target="_blank"></a>`、散文混淆注释（`He composed a beautiful painting in the woods.` / `A writer created a beautiful painting in the desert.`）以及相同的解码函数 `yoluqo()` 与常量 `seyuvo`（实测解码得到测试桩 URL `http://localhost/kratos/panel-test`）。
* **Google 广告开放重定向链路**：在 `if (qoruza)` 控制流守卫下，将目标 URL 封装于 `https://adclick.g.doubleclick.net/pcs/click?xai=...&sig=...&fbs_aeid=[gw_fbsaeid]&urlfix=1&adurl=` 参数之中，终端目标为 `https://0z1.irtickli.com/oVeNZAkenTon/#Xjessica.mason@puffer.com`。
* **静态边界说明**：全文件 `2,293` 字节明文 SVG 内无任何 `<input type="password">` 或登录表单元素，且 `ACH` 银行回单语境来自原始交付文件名与归档记录，SVG 文本正文未出现 `ACH` 字样。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇为本地归档单包实样静态逆向分析，关联背景见父级事件 `[事件] Rockstar 2FA（Storm-1575）OneDrive快捷方式与汽车诱饵AiTM套件.md`）。
* **真实下载样本**：
  * MalwareBazaar 样本归档：[`25657c170ef416de6eeb41082ada598435d18c790ebbdadcf7321d818bdb07ad`](https://bazaar.abuse.ch/sample/25657c170ef416de6eeb41082ada598435d18c790ebbdadcf7321d818bdb07ad/)
  * 本地样本总库原始压缩包：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/raw_archives/Kratos-SVG-DoubleClick-Phish_25657c170ef4_25657c170ef416de6eeb41082ada598435d18c790ebbdadcf7321d818bdb07ad.zip`
  * 本地样本总库解包文件：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/payloads/Kratos-SVG-DoubleClick-Phish_25657c170ef416de.svg`
