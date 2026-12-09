# [事件] 滥用浏览器本地内存Blob URI动态渲染无外部域名办公登录框窃取企业凭据案

* **攻击类型**：基于浏览器内存 Blob URI 的 HTML 走私钓鱼（HTML Smuggling via `blob:` URL Phishing）
* **活跃时间与地区**：2024年8月（Trustwave SpiderLabs 捕获实样，邮件截图时间戳 `8/20/24, 14:54`；2024年9月24日正式披露）· 全球企业与个人金融用户
* **涉事软件与样本**：
  * **仿冒品牌**：American Express（美国运通，主分析样本）、DocuSign、Microsoft（同批次追加样本）
  * **伪造发件人与主题**：显示名 `American Express`，邮箱 `AmericanExpMail-C-988410@cardmember.com`，主题 `APPROVAL REQUIRED: We've credited your American Express account`，邮件内附虚假参考号 `Amex Reference Number: C-436427107`
  * **多跳基础设施与 IOC URL**：
    * 首跳重定向器：`hxxps://www[.]imperauto[.]com[.]br/tmp/Y8Z57m`
    * 二级重定向器：`hxxps://csp[.]wsiz[.]pl/wp-admin/one[.]htm`
    * 云存储载荷托管（Cloudflare R2 公共存储桶）：`hxxps://pub-bbe243ba90f4462ea7249d1206164f64[.]r2[.]dev/index[.]html`
    * 浏览器本地内存渲染地址：`blob:hxxps://pub-bbe243ba90f4462ea7249d1206164f64[.]r2[.]dev/013a95bc-e14b-40b6-9524-762cfa05262b`
    * 凭据回传接收端：`hxxps://hyp[.]ekspar[.]com[.]tr/class/tmp/amex-fix2/res[.]php`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒品牌加密通知邮件投递与首跳诱导

* **行为序列与强迫交互**：
  1. 2024年8月，Trustwave SpiderLabs 邮件安全团队截获一封高度仿冒美国运通（American Express）加密通知格式的钓鱼邮件。邮件在发件栏展示 `"American Express"`，使用看似具备业务关联性的伪造地址 `AmericanExpMail-C-988410@cardmember.com`。
  2. 邮件正文模拟官方“加密安全消息”界面，伪造参考编号 `C-436427107`，声称有一笔待批准入账的账户贷记金额（pending credit），要求持卡人点击深蓝色 `"View Your Message"` 按钮进行审批查看；底部还完整照搬美国运通客服免责声明、官网链接提示及版权年份信息以降低收件人戒心。
  3. 当鼠标悬停在 `"View Your Message"` 按钮上时，浏览器/邮件客户端左下角暴露出的实际跳转地址为被入侵或滥用的外部重定向链接 `https://www.imperauto.com.br/tmp/Y8Z57m`。
* **真实诱骗原话 / 界面文案**：

> **【仿冒美国运通（American Express）加密通知邮件全文（2024-08-20 实图）】**
> * 邮件主题：`"APPROVAL REQUIRED: We've credited your American Express account"`（“需要批准：我们已向您的美国运通账户入账”）
> * 顶部横幅与正文：
>   * `"We've credited your American Express account"`
>   * `"This is a secure, encrypted message"`（“这是一封安全的加密消息”）
>   * `"Amex Reference Number: C-436427107"`
>   * `"Dear Card Member, You have new message from American Express Encryption Technology"`（“尊敬的持卡会员，您有一条来自美国运通加密技术的新消息”）
>   * 按钮文案：`"View Your Message"`（“查看您的消息”）
>   * 按钮下方提示：`"Pending credit will be posted after your approval"`（“待入账款项将在您批准后记入账户”）
>   * `"We regret any inconvenience you may have experienced. Thank you for the opportunity to assist in this matter. Sincerely, American Express"`

![阶段 1 实景（报告原图）：仿冒美国运通加密消息的钓鱼邮件截图，左下角红框标出按钮实际指向的重定向地址 imperauto.com.br/tmp/Y8Z57m](../../assets/report_screenshots/p2_cred/www-trustwave-com-ba943b6a98_2a62f8d3.png)

#### 阶段 2：多级重定向并落地至 Cloudflare R2 公共存储桶

* **行为序列与强迫交互**：
  1. 受害者点击邮件中的 `"View Your Message"` 按钮后，浏览器首先访问第一跳重定向器 `hxxps://www[.]imperauto[.]com[.]br/tmp/Y8Z57m`。
  2. 该站点随后将请求转发至第二个简易重定向器 `hxxps://csp[.]wsiz[.]pl/wp-admin/one[.]htm`，以此分散特征并规避单一链接信誉封禁。
  3. 经过两级跳转后，受害者最终落地至托管在 Cloudflare R2 公共对象存储桶中的静态 HTML 文件：`hxxps://pub-bbe243ba90f4462ea7249d1206164f64[.]r2[.]dev/index[.]html`。该 HTML 本身不包含任何可见钓鱼表单，仅负责加载外部恶意 JavaScript 脚本。
* **真实诱骗原话 / 界面文案**：原文未披露重定向跳板页界面文字（跳板页为透明跳转逻辑，无可见用户交互文本）。

#### 阶段 3：客户端浏览器内存解码并生成 `blob:` URI 动态渲染登录页

* **行为序列与强迫交互**：
  1. 当 `index.html` 加载的外部 JavaScript 在受害者浏览器中就绪执行时，脚本从变量 `encodedHtml` 中读取一段超长的 Base64 编码字符串，并在客户端本地调用 `atob()` 将其解码还原为完整的 HTML 钓鱼网页源码（`decodedHtml`）。
  2. 脚本随即在浏览器内存中创建一个类型为 `'text/html'` 的不可变二进制大对象（`myBlob`），并通过 `window.URL.createObjectURL()` 为其生成仅存在于当前浏览器本地内存中的临时对象 URL（形如 `blob:hxxps://pub-bbe243ba90f4462ea7249d1206164f64[.]r2[.]dev/013a95bc-e14b-40b6-9524-762cfa05262b`）。
  3. 脚本通过 `window.location.href = url;` 将当前标签页直接导航至该 `blob:` 地址，在浏览器窗口内瞬间渲染出高仿品牌登录/验证页面，并在 100 毫秒后利用 `setTimeout()` 撤销（revoke）该 Blob URL 以释放内存、消除溯源痕迹。由于最终钓鱼页面完全在本地客户端生成而非从远程服务器下载静态 HTML，邮件扫描器与传统网络侧终端防护极难直接捕获落地钓鱼页内容。
* **真实诱骗原话 / 界面文案**：原文未披露解码后各仿冒登录页内全部提示语，界面整体像素级复刻目标品牌认证页（Trustwave 同步观测到使用同款 Blob URI 走私手法的 **American Express**、**DocuSign** 与 **Microsoft** 高仿登录页）。

#### 阶段 4：收集用户凭据并异步提交至外部 PHP 接收端

* **行为序列与强迫交互**：
  1. 受害者在地址栏仅显示 `blob:https://...` 的伪造品牌登录/审批页面中输入账号、密码或卡密信息并点击提交。
  2. 表单将受害者输入的敏感凭据外传至攻击者后台接收脚本 `hxxps://hyp[.]ekspar[.]com[.]tr/class/tmp/amex-fix2/res[.]php` 完成收割。
* **真实诱骗原话 / 界面文案**：原文未披露表单提交后的回显提示文案。

---

### 真实样本静态逆向与代码对抗特征

1. **HTML 走私与 Blob URI 客户端重构流程（Trustwave SpiderLabs 逆向还原）**：
   Cloudflare R2 托管的 `index.html` 仅负责引入外部 JS；核心 JS 在 `$(document).ready(function() { ... })` 生命周期内按以下固定顺序在浏览器内存完成钓鱼页面构造与销毁：
   * **Base64 载荷存储与解码**：变量 `encodedHtml` 保存整页仿冒登录页的 Base64 编码，通过 `decodedHtml = atob(encodedHtml)` 在客户端还原为明文 HTML。
   * **Blob 对象构造与 URI 映射**：调用 `openFileURL('text/html', decodedHtml)`，在内部构造 `myBlob`（`text/html` MIME 类型）并执行 `window.URL.createObjectURL()` 生成形如 `blob:https://<bucket>.r2.dev/<uuid>` 的本地引用路径。
   * **原地导航与 100ms 瞬时销毁**：执行 `window.location.href = url;` 覆盖当前视图呈现高仿登录页，同时设置 `setTimeout()` 延迟 **100 毫秒**调用撤销接口注销 Blob URL 以释放内存，规避安全工具的事后抓取与沙箱回溯。
2. **网络侧 IOC 指标（Trustwave 披露）**：
   * 一级跳板：`hxxps://www[.]imperauto[.]com[.]br/tmp/Y8Z57m`
   * 二级跳板：`hxxps://csp[.]wsiz[.]pl/wp-admin/one[.]htm`
   * R2 托管：`hxxps://pub-bbe243ba90f4462ea7249d1206164f64[.]r2[.]dev/index[.]html`
   * 内存页面示例：`blob:hxxps://pub-bbe243ba90f4462ea7249d1206164f64[.]r2[.]dev/013a95bc-e14b-40b6-9524-762cfa05262b`
   * 窃密回传点：`hxxps://hyp[.]ekspar[.]com[.]tr/class/tmp/amex-fix2/res[.]php`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [HTML Smuggling: How Blob URLs are Abused to Deliver Phishing Content - Trustwave SpiderLabs](https://www.trustwave.com/en-us/resources/blogs/spiderlabs-blog/html-smuggling-how-blob-urls-are-abused-to-deliver-phishing-content)
