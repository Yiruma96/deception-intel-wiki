# [sample] Web Receipt_.svg 伪造收据附件与仿 Azure SharePoint 预填邮箱钓鱼实样

* **攻击类型**：网页凭据钓鱼 · SVG 脚本走私（隐藏锚点激活与 URL Fragment 企业邮箱预填重定向）
* **活跃时间与地区**：2025-03-05 首次捕获（来源：MalwareBazaar） · 针对企业邮箱用户定向投递 · 单包实样大小 `1,307` 字节（纯文本 SVG 投递器）
* **涉事软件与样本**：
  * **恶意家族**：`Kratos-SVG-SharePoint-Phish`（Kratos SVG 钓鱼套件早期版本）
  * **原始交付文件名**：`Receipt_.svg`
  * **伪装对象 / 钓鱼域名**：Microsoft Azure SharePoint 在线文档 · `hxxps://azsharepointonlinem[.]faxstoragepro[.]com/MAZRA#jjimenez@perustn[.]com`
  * **测试桩残留路径**：`hxxp://localhost/kratos/panel-test`（由内置解码函数还原）
  * **样本 SHA-256**：`fa0f8f2150a17dc98c99f44e25419ed4e68010a5ad8a6418627e8a061854e477`
  * **本地样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/raw_archives/Kratos-SVG-SharePoint-Phish_fa0f8f2150a1_fa0f8f2150a17dc98c99f44e25419ed4e68010a5ad8a6418627e8a061854e477.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/payloads/Kratos-SVG-SharePoint-Phish_fa0f8f2150a17dc9.svg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：诱饵附件投递与脱机打开

* **行为序列与强迫交互**：
  1. 攻击者以付款收据为诱饵向目标企业员工发送名为 `Receipt_.svg` 的邮件附件，邮件正文与附件名称利用财务核对心理诱导收件人双击打开该 `.svg` 文件。
  2. 由于 SVG 本质为 XML 矢量图文档且样本大小仅 `1,307` 字节，文件首尾夹杂英文散文化 XML 注释且静态字节内不含任何 `<input type="password">` 表单控件，从而规避依赖关键字与表单标签的邮件网关静态扫描。
  3. 受害者双击附件后，系统默认调用本地浏览器以 `file://` 协议渲染打开该 SVG 文档。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段邮件正文具体话术；附件交付名称记录为 `Receipt_.svg`。

#### 阶段 2：内嵌脚本解码守卫与隐藏锚点跳板激活

* **行为序列与强迫交互**：
  1. 浏览器解析 SVG 文档后立即执行内嵌 `<script type="application/ecmascript">` 脚本。
  2. 脚本调用 `yoluqo()` 解码函数对混淆字符串 `seyuvo` 进行反转、噪声字符剔除与仿射变换解码；当返回值非空时，脚本随即执行双重跳转保障：一方面直接赋值 `window.location.href` 触发自动跳转，另一方面将原本隐藏的 `<a id="xicebi" href="" style="display:none;" target="_blank">` 锚点写入目标钓鱼 URL 并切换为 `style.display = "block"`，在自动跳转受阻时作为可点击跳板引导用户手动点击继续。
  3. 重定向链接在路径末尾拼接 URL Fragment `#jjimenez@perustn[.]com`，向落地页传递目标受害者的企业邮箱地址。

* **真实诱骗原话 / 界面文案**：同行为序列脱机跳板参照界面文案如下（说明：本样本 SVG 字节本身为自动跳转与隐藏锚点激活，以下为同类脱机 HTML/SVG 文档查看器跳板参照画面实景文字）：

> **【同行为序列参照界面 · 脱机文档查看器跳板卡片】**
> * `"Secure Document Viewer"`（安全文档查看器）
> * `"Click here to view document"`（点击此处查看文档）
> * `"(Mobile device detected)"`（检测到移动设备）
> * `"Protected content - Do not distribute"`（受保护内容 - 请勿分发）

![阶段 2 实景（同行为序列参照）：脱机 HTML/SVG 附件「Secure Document Viewer」前置点击跳板参照，画面显示虚线框卡片、蓝色 Click here to view document 按钮与 Protected content - Do not distribute 提示](../../assets/samples/web/a7184bef3952_offline_browser.png)

#### 阶段 3：跳转仿冒 Azure SharePoint 登录模态框与凭据输入

* **行为序列与强迫交互**：
  1. 浏览器跳转至钓鱼落地页 `hxxps://azsharepointonlinem[.]faxstoragepro[.]com/MAZRA#jjimenez@perustn[.]com`。
  2. 落地页读取 URL Fragment 中预填的企业邮箱 `jjimenez@perustn[.]com`，呈现高仿 Microsoft Azure SharePoint / Office 文档授权访问模态框，要求受害者仅需输入企业账号密码即可查看所谓的付款收据文档。
  3. 受害者在预填账号的“熟悉感”降低戒心后输入口令并点击提交。

* **真实诱骗原话 / 界面文案**：同行为序列企业文档口令验证模态框参照界面文案如下（注：本样本仅包含 SVG 重定向投递器，外部落地页源码未随单包归档，以下为同类预填企业邮箱的 Microsoft 文档口令验证模态框参照画面实景文字）：

> **【同行为序列参照界面 · 仿 Microsoft 文档预填邮箱口令弹窗】**
> * `"Protected from unauthorized access: Sign in with correct email credentials to view Document."`（受未授权访问保护：请使用正确的邮箱凭据登录以查看文档。）
> * `"Enter Password"`（输入密码）
> * `"View File"`（查看文件）

![阶段 3 实景（同行为序列参照）：解码渲染后的仿 Microsoft 文档预填邮箱口令验证模态框参照，画面显示绿色 Excel 图标、Protected from unauthorized access 提示、预填邮箱输入框、Enter Password 输入框与深绿色 View File 按钮](../../assets/samples/web/5102722bb679_offline_browser.png)

#### 阶段 4：凭据外传与跳转收割

* **行为序列与强迫交互**：
  1. 受害者提交企业邮箱密码后，外部钓鱼落地页将凭据回传至攻击者后台服务器。
  2. 在同类套件流程中，页面常在首次提交后故意提示密码错误诱使二次核对，或在窃取完成后重定向至真实微软官网以掩盖攻击痕迹。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **文件结构与伪装注释**：全篇为 `1,307` 字节明文 SVG（XML 头声明），根节点设置 `width="100%" height="100%" style="display:block; position:fixed; top:0; left:0;"`。首尾嵌入两条英文散文化 XML 注释用于文本混淆与哈希扰动：
  * `<!--  He composed a beautiful painting in the woods. . -->`
  * `<!--  A writer created a beautiful painting in the desert.  -->`
* **混淆解码守卫（`yoluqo` 仿射密码链）**：`<script type="application/ecmascript">` 内嵌如下核心解码逻辑，还原常量 `seyuvo`（实测解码结果为套件构建测试桩 `http://localhost/kratos/panel-test`，非空校验通过后触发主跳转）：
  ```javascript
  function yoluqo(str) {
    let riqufo = str.split("").reverse().join("");
    let wijuro = riqufo.replace(/[xqzmv]/g, "");
    let wakili = wijuro.split("-").map(hex => String.fromCharCode((parseInt(hex, 16) - 7) / 3)).join("");
    return wakili;
  }
  ```
* **隐藏锚点切换与邮箱预填**：DOM 中预置 `<a id="xicebi" href="" style="display:none;" target="_blank"></a>`；脚本执行解码守卫后，向 `window.location.href` 及 `document.getElementById("xicebi").href` 写入 `hxxps://azsharepointonlinem[.]faxstoragepro[.]com/MAZRA#jjimenez@perustn[.]com`，并将该锚点样式置为 `display:block`。
* **静态边界说明**：本地 SVG 样本字节内不含 `<input type="password">` 或 `<form>` 等登录表单控件，本文件仅承担脱机走私投递与带邮箱片段的钓鱼域重定向职责，实际密码采集界面位于外部落地页。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇为本地归档单包实样静态逆向分析，关联背景见父级事件 `[事件] 企业语音留言与DocuSign电子签SVG走私钓鱼及假MDM静默纳管.md`）。
* **真实下载样本**：
  * MalwareBazaar 样本归档：[`fa0f8f2150a17dc98c99f44e25419ed4e68010a5ad8a6418627e8a061854e477`](https://bazaar.abuse.ch/sample/fa0f8f2150a17dc98c99f44e25419ed4e68010a5ad8a6418627e8a061854e477/)
  * 本地样本总库原始压缩包：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/raw_archives/Kratos-SVG-SharePoint-Phish_fa0f8f2150a1_fa0f8f2150a17dc98c99f44e25419ed4e68010a5ad8a6418627e8a061854e477.zip`
  * 本地样本总库解包文件：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/payloads/Kratos-SVG-SharePoint-Phish_fa0f8f2150a17dc9.svg`
