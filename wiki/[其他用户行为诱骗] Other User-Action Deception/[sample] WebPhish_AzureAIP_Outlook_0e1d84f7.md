# [sample] WebPhish_AzureAIP_Outlook_0e1d84f7（仿冒 Outlook 与 Azure AIP 外交定向 HTML 密码窃取附件）

* **攻击类型**：离线 HTML 附件钓鱼与加密文档密码框诱导（Offline HTML Attachment Phishing / Fake Azure AIP Document Decryption Modal） · 以俄乌和谈与欧盟薪资新规为诱饵，依次播放高仿 Outlook 登录过场与 Microsoft Azure Information Protection (AIP) 加密文档解锁界面，借合法第三方表单平台回传凭据并在收到响应后取消背景模糊
* **活跃时间与地区**：2026-09-30 首次捕获（MalwareBazaar） · 定向针对匈牙利外交部（`mfa.gov.hu`）外交政务人员；磁盘实样体积 `2,619,517` 字节，原档案未披露投递总量与实际失陷规模
* **涉事软件与样本**：
  * **诱饵文件名与网页标题**：原档案关联文件名 `Peace Negotiations between Russia and Ukraine.html`；HTML `<title>` 为 `Salary. New rules for accrual in the EU`
  * **定向预填目标账号**：`Laszlo.Tudesze@mfa.gov.hu`（同步写入可见 `#username` 与隐藏 `#username2` 表单域）
  * **仿冒品牌与界面组件**：Microsoft Outlook Web（`.outlook-splash-layout`）、Microsoft Azure Information Protection（`.aip-notification-bar`、`.aip-vertical-window`）
  * **恶意家族**：`AzureAIP-DiplomacyPhish`
  * **凭据回传与引用域**：合法 SaaS 表单平台 `hxxps://formcarry[.]com/s/FJIv01quska`（界面隐私声明与操作按钮链接指向 `https://microsoft.com`）
  * **SHA-256**：`0e1d84f7df558a05afe6c9484b246f374032f35fdf8de962c4690412eeeaeada`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/raw_archives/AzureAIP-DiplomacyPhish_0e1d84f7df55_0e1d84f7df558a05afe6c9484b246f374032f35fdf8de962c4690412eeeaeada.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/payloads/AzureAIP-DiplomacyPhish_0e1d84f7df558a05.html`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：外交政务敏感主题 HTML 附件投递与 Outlook 过场欺骗

* **行为序列与强迫交互**：
  1. 攻击者以俄乌和谈文件名（`Peace Negotiations between Russia and Ukraine.html`）与欧盟薪资新规网页标题（`Salary. New rules for accrual in the EU`）投递离线 HTML 附件，规避针对外部钓鱼 URL 的网关过滤。
  2. 受害者在浏览器中打开该本地文件后，页面首先全屏展示仿冒 Outlook 登录加载界面（`#splashScreen`），通过 1 秒步进定时器在约 3 秒内依次切换三段状态文案，随后隐藏过场页并切换至受保护文档提示界面。
* **真实诱骗原话 / 界面文案**：

> **【仿冒 Outlook 过渡动画状态文案（`#splashScreen`）】**
> * `"Outlook"`（仿冒品牌抬头）
> * `"Signing in..."`（英语：“正在登录……”）
> * `"Verifying credentials..."`（英语：“正在验证凭据……”）
> * `"Opening mailbox..."`（英语：“正在打开邮箱……”）

#### 阶段 2：模糊内嵌 PDF 遮罩渲染与 Azure AIP 加密文档登录强迫交互

* **行为序列与强迫交互**：
  1. 过场结束后，底层容器 `#xxx` 渲染内嵌 PNG 文档底图并施加 CSS 模糊滤镜（`filter: blur(4px)`），前景叠加 `#loginScreen` 提示条与仿冒 Microsoft Azure Information Protection 垂直登录卡片。
  2. 表单将受害者外交官邮箱 `Laszlo.Tudesze@mfa.gov.hu` 预填至可见 `#username` 与隐藏 `#username2` 字段，要求输入口令并点击 `"Sign in"`；前端校验口令长度不足 4 位时弹出错误框并强制重聚焦密码框。
* **真实诱骗原话 / 界面文案**：

> **【仿冒 Azure AIP 通知栏与登录窗口文案（`#loginScreen`）】**
> * `"This PDF-file is protected with Azure Information Protection"` / `"Confirming your credentials"`（英语：“此 PDF 文件受 Azure 信息保护保护 / 正在确认您的凭据”）
> * `"Your access is managed by Microsoft's security policy. You need to get permission."` / `"View Permissions"`（英语：“您的访问受 Microsoft 安全策略管理。您需要获取权限。/ 查看权限”）
> * `"Microsoft Azure Information Protection"`（蓝色顶部品牌标识）
> * `"This is a protected document."` / `"You use your account to access it. Confirm your account."`（英语：“这是一个受保护的文档。您需使用您的账户访问它，请确认您的账户。”）
> * `"Email"`（预填 `Laszlo.Tudesze@mfa.gov.hu`） / `"Password"` / `"Sign in"`（英语：“电子邮件 / 密码 / 登录”）
> * `"Learn about PDF documents protected by Microsoft Azure Information Protection"`（英语：“了解受 Microsoft Azure 信息保护保护的 PDF 文档”）
> * `"Microsoft respects your privacy. To learn more please read our privacy statement. Microsoft Corporation, One Microsoft Way Redmond, WA 98052"`（英语：“Microsoft 尊重您的隐私……”，仿冒底部隐私声明）
>
> **【前端口令长度校验错误弹窗】**
> * `"Incorrect password."`（英语：“密码错误。”）

#### 阶段 3：借合法 SaaS 表单平台回传凭据与去模糊掩盖窃密

* **行为序列与强迫交互**：
  1. 口令通过前端长度校验后，页面向合法第三方无服务器表单服务 `hxxps://formcarry[.]com/s/FJIv01quska` 发送跨源 POST 请求，外传可见邮箱、隐藏邮箱字段及明文口令，借助合法平台信誉规避域拦截。
  2. 监听返回文本包含 `"Thank You!"` 时，页面隐藏 `#loginScreen` 遮罩、清除背景模糊滤镜（`filter: none`）并恢复滚动，使受害者误以为密码已成功解锁文档；若请求异常或未返回确认文本，则弹窗提示重试并清空表单。
* **真实诱骗原话 / 界面文案**：

> **【外传异常或失败重试弹窗文案】**
> * `"Error, try again!"`（英语：“出错，请重试！”）

---

### 真实样本静态逆向与代码对抗特征

* **自包含离线视图结构与模糊遮罩锚点**：
  * 全样本为 `2,619,517` 字节明文 HTML，内嵌 `2,602,564` 字符 Base64 PNG 底图（含 `gpt-image-2.0` / `OpenAI Media Service` 的 C2PA 元数据）；本地归档文本每 76 字节位置附近可见 Quoted-Printable 风格的 `=` 字符截断或替换痕迹（如 `=pening mailbox...`、`enc=deURIComponent`）。
  * 以下为剥离可执行外传脚本后的非功能性 HTML/CSS 结构标记：
```html
<title>Salary. New rules for accrual in the EU</title>
<style>
  .background { width: 800px; height: 1130px; filter: blur(4px); z-index: 1; }
</style>
<div class="background" id="xxx"></div>
<div class="outlook-splash-layout fade-element" id="splashScreen">...</div>
<div class="aip-page-wrapper hidden" id="loginScreen">
  <input type="text" id="username" value="Laszlo.Tudesze@mfa.gov.hu" />
  <input type="hidden" id="username2" name="username2" value="Laszlo.Tudesze@mfa.gov.hu" />
  <input type="password" id="password" />
</div>
```
* **对抗架构与防御缓解概念**：
  * **交互欺骗架构（凭据访问 / 防御规避）**：通过离线附件绕过域名信誉扫描，叠加 3 秒品牌过场、预填政务邮箱、合法 SaaS 表单中转与成功响应后移除模糊的感知闭环，降低目标对离线文件采集域口令的怀疑。
  * **防御缓解措施**：端侧与邮件网关应对本地 HTML 附件内嵌微软/Azure AIP 品牌元素、预填组织邮箱及 `<input type="password">` 的组合实施高风险拦截，并阻断本地页面向外部第三方表单平台提交敏感凭据。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原档案记录与本地落盘 HTML 实样静态核验整理）。
* **真实下载样本**：
  * **来源池与情报标签**：`live_malwarebazaar` · 家族 `AzureAIP-DiplomacyPhish` · 关联交付文件名 `Peace Negotiations between Russia and Ukraine.html`（捕获日期 `2026-09-30`）
  * **完整 SHA-256**：`0e1d84f7df558a05afe6c9484b246f374032f35fdf8de962c4690412eeeaeada`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/raw_archives/AzureAIP-DiplomacyPhish_0e1d84f7df55_0e1d84f7df558a05afe6c9484b246f374032f35fdf8de962c4690412eeeaeada.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/payloads/AzureAIP-DiplomacyPhish_0e1d84f7df558a05.html`
  * **关联本地历史归档路径**：[0e1d84f7df558a05afe6c9484b246f374032f35fdf8de962c4690412eeeaeada.html](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/0e1d84f7df558a05/0e1d84f7df558a05afe6c9484b246f374032f35fdf8de962c4690412eeeaeada.html)；[0e1d84f7df558a05afe6c9484b246f374032f35fdf8de962c4690412eeeaeada.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/0e1d84f7df558a05afe6c9484b246f374032f35fdf8de962c4690412eeeaeada.zip)（归档密码 `infected`）
