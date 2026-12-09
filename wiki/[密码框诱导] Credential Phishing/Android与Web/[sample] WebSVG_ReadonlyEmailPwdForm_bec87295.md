# [sample] WebSVG_ReadonlyEmailPwdForm_bec87295（仿 Excel Online 采购单只读预填企业邮箱凭据钓鱼 SVG 实样）

* **攻击类型**：密码框诱导（SVG 容器内嵌 `<foreignObject>` XHTML 登录表单 · 只读锁定目标邮箱 + 混淆脚本表单窃密）
* **活跃时间与地区**：2025-03-04（MalwareBazaar 首次捕获）· 针对台湾制造/企业邮箱目标 `hawtuoh.com.tw`（预填账号 `victoria@hawtuoh.com.tw`）· 单页 SVG 体积约 222–228 KB（磁盘解包实样 226,357 字节）
* **涉事软件与样本**：伪装平台为 Microsoft Excel Online Viewer（页面右上角含 Microsoft 徽标、左上角嵌入 `Excel Online Viewer` 图标与采购单表格底图 `PURCHASE ORDER - Excel`）；动态外链图床与 Logo 接口包括 `i[.]gyazo[.]com/60b10aff72d152ee6ffe48e49dcb2fad.png` 及 Clearbit Logo 接口（`logo[.]clearbit[.]com/...`）；成功后/多次失败后跳转合法微软支持页面（`support[.]microsoft[.]com/en-us/office/fix-onedrive-sync-problems-...`）及第三方回传脚本（`www[.]trektohimalayas[.]com/...ext.php`）；恶意家族归类 `SVG-ReadonlyPwdPhish`；原始情报关联文件名 `Order List Items selected___PDF.svg`；SHA-256 `bec872956a19247bcb657c4af919d2adc577160c06e58849a38d2fa15e837b63`；本地样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/raw_archives/SVG-ReadonlyPwdPhish_bec872956a19_bec872956a19247bcb657c4af919d2adc577160c06e58849a38d2fa15e837b63.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/payloads/SVG-ReadonlyPwdPhish_bec872956a19247b.svg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：SVG 采购单底图渲染与显隐延迟加载

* **行为序列与强迫交互**：
  1. 受害者收到并打开恶意 SVG 附件，浏览器渲染 `<svg>` 容器时，核心界面元素预先包裹在 `<g class="hidden-until-rendered">`（CSS 设定 `display: none`）中以规避部分仅提取初始 DOM 可见元素的静态检测。
  2. 触发 `DOMContentLoaded` 事件后，尾部脚本将 `.hidden-until-rendered` 改为 `display: block`，呈现高仿 `PURCHASE ORDER - Excel` 黄色高亮表头采购单底图（表格内可见 `Quote Number: 24855`、`From: Jon Najeski` 及紧固件报价行项）。
  3. 同步在 `<foreignObject>` 内居中弹出深绿色（`#02723b`）`Excel Online Viewer` 登录模态框，底部禁用文本选中（`user-select: none`），营造受保护加密采购单的视觉假象。
* **真实诱骗原话 / 界面文案**：

> **【背景采购单与弹窗标题文案】**
> * `"PURCHASE ORDER - Excel"`（背景表格窗口标题：采购订单 - Excel）
> * `"Sign in with HAWTUOH email to download."`（主登录提示：使用 HAWTUOH 邮箱登录以下载。）
> * `"Enter your password"`（密码框占位提示：请输入您的密码）
> * `"View Document"`（主行动按钮：查看文档）

![阶段 1–2 实景（本机实拍）：脱机浏览器渲染该 SVG 样本（SHA-256 前缀 bec872956a19），可见背景采购单 Excel 表格、中央深绿色 Excel Online Viewer 模态框、Sign in with HAWTUOH email to download. 提示、只读预填邮箱 victoria@hawtuoh.com.tw、密码输入框及蓝色 View Document 按钮](../../assets/samples/web/bec872956a19_offline_browser.png)

#### 阶段 2：只读预填企业邮箱锁定与口令输入诱骗

* **行为序列与强迫交互**：
  1. 页面加载时运行内联函数 `changebase()`，将 Base64 字符串 `"dmljdG9yaWFAaGF3dHVvaC5jb20udHc="` 解码为 `victoria@hawtuoh.com.tw`，自动填入账号框 `<input id="emailit" type="email" readonly="readonly" />`，并在标题动态提取或显示目标企业域名标识 `HAWTUOH`。
  2. 由于邮箱框被 `readonly="readonly"` 锁定不可修改，受害者易产生“该采购单确系定向加密发给自己”的信任错觉，随即在 `<input id="password" type="password">` 中输入真实企业邮箱密码并点击 `View Document` 按钮（调用 `submitData()`）。
  3. 同时，模态框右上角通过外链 `https://i.gyazo.com/60b10aff72d152ee6ffe48e49dcb2fad.png` 与 Clearbit Logo 接口动态拉取品牌图标，减少本地图像特征指纹。
* **真实诱骗原话 / 界面文案**：

> **【表单预填与前端校验提示文案】**
> * `"victoria@hawtuoh.com.tw"`（只读预填目标企业邮箱）
> * `"Email cannot be empty."`（空邮箱拦截提示）
> * `"Password cannot be empty."`（空密码拦截提示）
> * `"Invalid Password... Please try again."`（密码错误/长度不足或提交失败伪装报错提示）

#### 阶段 3：混淆脚本外传凭据与多次重输诱导重定向

* **行为序列与强迫交互**：
  1. 用户点击 `View Document` 后，高度混淆的 `<script><![CDATA[ ... ]]></script>` 对输入的邮箱与密码分别调用 `utf8_to_b64()` 执行 UTF-8 转 Base64 编码，并通过 `POST`（`application/x-www-form-urlencoded`）外传至后端 PHP 接口（`...ext.php`）。
  2. 脚本内置失败计数变量 `failedAttempts`：当输入密码过短或提交返回时，调用 `showError()` 弹出红色半透明横幅提示密码错误并立即清空密码框（`value = ''`）强制聚焦重输，以此二次校验或收割关联密码。
  3. 达到预设失败次数阈值后，脚本通过 `window.location.href` 将页面跳转至微软官方支持文章 `https://support.microsoft.com/en-us/office/fix-onedrive-sync-problems-...`，掩盖异常并结束钓鱼流程。
* **真实诱骗原话 / 界面文案**：本阶段重输提示同上表 `"Invalid Password... Please try again."`。

---

### 真实样本静态逆向与代码对抗特征

* **延迟显隐与 SVG `<foreignObject>` 表单嵌套**：CSS 隐藏主容器 `.hidden-until-rendered { display: none; }`，待 `DOMContentLoaded` 触发后再批量改为 `display: block`；`<foreignObject>` 内部直接声明只读邮箱框与密码框并从 Gyazo 图床加载图标：

```xml
<g class="hidden-until-rendered">
  <rect width="100%" height="100%" fill="#1a361f" />
  <image href="data:image/png;base64,..." x="0" y="0" width="1900" height="900" onclick="handleClick()"/>
  <foreignObject x="600" y="120" width="600" height="700">
    <div xmlns="http://www.w3.org/1999/xhtml">
      <div class="login-form">
        <div class="logos">
          <img id="companyLogo1" src="data:image/png;base64,..." alt="Company Logo" />
          <img id="companyLogo2" src="https://i.gyazo.com/60b10aff72d152ee6ffe48e49dcb2fad.png" alt="Logo" />
        </div>
        <h2><span id="signtxt">Sign in with <span id="logoname"> </span> to download.</span></h2>
        <input id="emailit" type="email" placeholder="Email" readonly="readonly" />
        <input id="password" type="password" placeholder="Enter your password" />
        <button id="myButton" onclick="submitData()">View Document</button>
      </div>
    </div>
  </foreignObject>
</g>
```

* **Base64 预填邮箱与混淆字符串表循环外传**：通过 `atob` 还原目标邮箱并写入只读输入框，随后在 `<![CDATA[` 混淆控制流中完成长度校验、Base64 编码外传、`failedAttempts` 递增清空密码及 `window.location.href` 重定向：

```javascript
function changebase() {
    const base64Email = "dmljdG9yaWFAaGF3dHVvaC5jb20udHc=";
    const decodedEmail = atob(base64Email);
    document.getElementById('emailit').value = decodedEmail;
}
changebase();
...
// 混淆字符串表（_0x403d）提取关键常量与控制流分支：
// 'POST', 'application/x-www-form-urlencoded', 'ext.php',
// 'Email cannot be empty.', 'Password cannot be empty.', 'Invalid Password... Please try again.',
// 'https://logo.clearbit.com/', 'https://support.microsoft.com/en-us/office/fix-onedrive-sync-problems-...'
case '2': _0x363e7b['value'] = ''; continue;
case '3': showError(...); continue;
case '4': if (failedAttempts ...) { window['location']['href'] = ...; return; } continue;
case '5': failedAttempts++; continue;
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页分析报告（本案为 MalwareBazaar 在野捕获单包实样本地静态逆向归档）
* **真实下载样本**：
  * MalwareBazaar 在野捕获实样（捕获日期 `2025-03-04`，SHA-256：`bec872956a19247bcb657c4af919d2adc577160c06e58849a38d2fa15e837b63`）
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/raw_archives/SVG-ReadonlyPwdPhish_bec872956a19_bec872956a19247bcb657c4af919d2adc577160c06e58849a38d2fa15e837b63.zip` 与 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/payloads/SVG-ReadonlyPwdPhish_bec872956a19247b.svg`
