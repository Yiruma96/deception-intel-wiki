# [sample] 2026-05 多层混淆与反分析 HTML 壳释放 Cloudflare Turnstile 门控高仿微软 365 凭据钓鱼样本

* **攻击类型**：Web 凭据钓鱼（Credential Phishing）· 反沙箱/反调试 JS 混淆壳 + Cloudflare Turnstile 人机校验门控 + 高仿 Microsoft 365 登录与 2FA 窃密套件
* **活跃时间与地区**：2026-05-27 首次捕获（MalwareBazaar 在野样本）· 单样本 HTML 体积 605,532 字节（含 452,127 字节 XOR 加密载荷与 335,049 字节内嵌登录页），内嵌最终 PDF 诱饵重定向目标为 `Mitsui Holdings.pdf`
* **涉事软件与样本**：
  * 伪装品牌与诱饵：暗色 Cloudflare Turnstile 人类身份核验页、AI ChatBot 诱饵占位壳、高仿 Microsoft 365 登录界面（引用 `aadcdn.msauth.net` 官方图标与 SVG 背景）及 PDF 文档查看页
  * 静态反调试跳板域名：`https://alibaba.com`（命中 `debugger` 耗时检测时强制替换跳转的目标页面）
  * 远端门控验证接口：`https://as65cj.crimiwa.sa.com/lani!82fa4a`（Turnstile 回调校验门控）
  * 地理定位与外传 C2：`https://get.geojs.io/v1/ip/geo.json`；`https://mAMoZ7D8KIBUVlocRsHX0846xxKfRdncienMQmEptpaf1QmAaaeA.nudrinea.biz.id/hbCSCoApjWtHdLFdcOUHqRtsiukBFHFXLILUTWTAYGNYSMZNEFFBHOEZKOZNISBWFNTGOPGLSUXTOPRRS`
  * 最终诱饵跳转地址：`https://phonecloudhub.com/sites/default/files/Mitsui%20Holdings.pdf`
  * 样本 SHA-256：`77f91d200d7ad4f237fa69968853a63f657b961be3d6081b02f61e2ebd127553`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/raw_archives/AntiSandbox-AlibabaPhish_77f91d200d7a_77f91d200d7ad4f237fa69968853a63f657b961be3d6081b02f61e2ebd127553.zip` 与 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/payloads/AntiSandbox-AlibabaPhish_77f91d200d7ad4f2.html`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：首层拆分字符串解码与反自动化/反调试环境自毁

* **行为序列与强迫交互**：
  1. 受害者打开 605,532 字节的 HTML 样本后，首层脚本通过字符串拼接 `tg = 'ev'+'al'` 与数组合并 `dq = ['a','t','o','b'].join('')` 动态获取 `globalThis.eval` 与 `globalThis.atob` 执行内嵌 Base64 反分析脚本。
  2. 该层首先检查 `navigator.webdriver`、`window.callPhantom`、`window._phantom` 以及 `navigator.userAgent.includes("Burp")`，一旦命中自动化分析或代理抓包特征，立即执行 `window.location.href = "about:blank"` 清空页面退出。
  3. 对通过首轮检查的浏览器，脚本注册 `keydown` 监听拦截 `F12`（123）、`Ctrl+U`、`Ctrl+Shift+I/C/J/K`、`Ctrl+H` 与 macOS `Cmd+Opt+I/C`、`Cmd+U` 快捷键并禁用右键 `contextmenu`，同时每 100 毫秒执行 `debugger` 时间差探测（`performance.now()` 间隔大于 100 毫秒即判定开启开发者工具并跳转 `https://alibaba.com`）。
* **真实诱骗原话 / 界面文案**：本阶段为静态反分析与环境探测阶段，尚未向用户展示诱骗正文。

#### 阶段 2：XOR 解密释放暗色 Cloudflare Turnstile 门控验证页

* **行为序列与强迫交互**：
  1. 绕过反分析检测后，脚本调用自定义 XOR 解码函数 `ejGTLYkUkV(..., "mzW6Oz4CW8")` 解密 452,127 字节的二阶段 HTML 并通过 `document.write` 写入文档，随即删除当前 `<script>` 节点以清除调用痕迹。
  2. 二阶段页面将原本可被调用的 `"AI ChatBot"` 占位界面隐藏在函数 `xjATqvubYO()` 中未触发，真实向用户渲染暗黑背景的 Cloudflare Turnstile 验证框（`sitekey: "0x4AAAAAACGx_6d4_ExiyILY"`），要求受害者完成点击验证以确认“人类身份”。
* **真实诱骗原话 / 界面文案**：

> **【二阶段人机验证门控提示】**
> * `"Finalize the required step to confirm your human identity."`（完成所需步骤以确认您的人类身份。）

![阶段 2 参照（同机制界面参照 · 脱机 HTML 前置点击门控卡片）：对应本样本在释放正式登录框前先以交互门控确认人工操作再解码加载后续界面的流转结构（画面实景：Secure Document Viewer 虚线提示卡片，含蓝色 Click here to view document 按钮及 Protected content - Do not distribute 提示）](../../assets/samples/web/a7184bef3952_offline_browser.png)

#### 阶段 3：远端门控放行与高仿 Microsoft 365 账号口令及 2FA 框展开

* **行为序列与强迫交互**：
  1. 受害者通过 Turnstile 验证后，回调函数向 `https://as65cj.crimiwa.sa.com/lani!82fa4a` 发起 `GET` 请求；当服务端返回 `"0"` 时，页面立即执行 `document.write(atob(...))` 注入 335,049 字节的第三阶段凭据钓鱼页。
  2. 该页面在静态阶段将 `<title>` 设为零宽字符 `&#8203;`，加载 `aadcdn.msauth.net` 微软官方登录背景图（`4_eae2dd7eb3a55636dc2d74f4fa4c386e.svg`）与 Microsoft 徽标，结合 URL 查询参数（若为 Base64 编码邮箱则自动解码）呈现文档查看式登录卡片，依次引导输入邮箱（`Email, phone, or Skype`）、口令（`Enter password`）及后续二次验证邮箱或 OTP 验证码（`Code`），并在输入异常或首轮提交时提示重试。
* **真实诱骗原话 / 界面文案**：

> **【高仿 Microsoft 365 登录与二次核验界面文案】**
> * `"Sign in"`（登录）
> * `"Email, phone, or Skype"`（电子邮件、电话或 Skype——账号输入框占位符）
> * `"Please, provide a valid email."`（请提供有效的电子邮件地址。）
> * `"Enter password"` / `"Password"`（输入密码 / 密码）
> * `"Code"` / `"Try Again"`（验证码 / 重试——二次验证与重输引导文案）

![阶段 3 参照（同机制界面参照 · 高仿微软风格企业邮箱口令验证框）：对应第三阶段解密注入后的密码输入与文档访问诱导界面结构（画面实景：居中白色登录卡片，显示 Enter password 标题、加密文档访问提示、Password 输入框、蓝色 Download 按钮及底部 Terms of use 与 Privacy & cookies 页脚）](../../assets/samples/web/8f04100e8545_offline_browser.png)

#### 阶段 4：地理信息富化、AES-CBC 加密回传与 PDF 诱饵收尾跳转

* **行为序列与强迫交互**：
  1. 受害者交互触发 `sendemailpdf` 相关逻辑后，脚本向 `https://get.geojs.io/v1/ip/geo.json` 查询受害者公网 IP 与国家信息，并检测浏览器类型。
  2. 脚本使用 `CryptoJS.AES.encrypt`（CBC 模式、Pkcs7 填充、硬编码密钥与 IV 均为 `1234567890123456`）对窃取的邮箱、密码及 2FA 状态进行前端加密，并通过 `$.ajax` 搭配 `randexp.js` 生成的随机路由拼接发送至 `https://mAMoZ7D8KIBUVlocRsHX0846xxKfRdncienMQmEptpaf1QmAaaeA.nudrinea.biz.id/hbCSCoApjWtHdLFdcOUHqRtsiukBFHFXLILUTWTAYGNYSMZNEFFBHOEZKOZNISBWFNTGOPGLSUXTOPRRS` + 随机后缀。
  3. 凭据外传完成后，脚本预设重定向目标 `https://phonecloudhub.com/sites/default/files/Mitsui%20Holdings.pdf` 以掩盖钓鱼过程。
* **真实诱骗原话 / 界面文案**：本阶段为后台加密回传与自动跳转过程，无独立新增诱骗文案。

---

### 真实样本静态逆向与代码对抗特征

* **四层嵌套与反沙箱核心逻辑**（摘自本地样本 `AntiSandbox-AlibabaPhish_77f91d200d7ad4f2.html`）：
  * 首层动态拆分 `eval`/`atob`，解码段检测无头浏览器与 `Burp` 代理并基于 `debugger` 耗时将调试会话重定向至 `https://alibaba.com`；第二层采用逐字节异或 `ejGTLYkUkV(..., "mzW6Oz4CW8")` 解密 Turnstile 门控页，并在内层继续嵌套 `atob` 与 AES-CBC 加密回传：

```javascript
// 首层：动态拼装 globalThis['eval'] 与 globalThis['atob']
tg = 'ev'+'al';
dq = ['a', 't', 'o', 'b'].join('');
const mj = globalThis[globalThis.tg];
const eb = globalThis[globalThis.dq];

// 解密后执行的反自动化 / 反 Burp / 反调试门控
if (
  navigator.webdriver ||
  window.callPhantom ||
  window._phantom ||
  navigator.userAgent.includes("Burp")
) {
  window.location.href = "about:blank";
  return;
}
// 定时 debugger 时间差探测：若触发断点则强制跳转 alibaba.com 迷惑分析人员
const iNdMkkmaFB = performance.now();
debugger;
const IWXDaRgAgJ = performance.now();
if (IWXDaRgAgJ - iNdMkkmaFB > 100 && !PUvLYyKBNn) {
  window.location.replace("https://alibaba.com");
}
```

```javascript
// 二层：异或解码器与自毁清理
function ejGTLYkUkV(NERzxJdwTi, CYONABRwTx) {
  let vQApjBFFHC = '';
  NERzxJdwTi = atob(NERzxJdwTi);
  let UIXcHEjDla = CYONABRwTx.length;
  for (let i = 0; i < NERzxJdwTi.length; i++) {
    vQApjBFFHC += String.fromCharCode(NERzxJdwTi.charCodeAt(i) ^ CYONABRwTx.charCodeAt(i % UIXcHEjDla));
  }
  return vQApjBFFHC;
}
var JNhbKBseuH = ejGTLYkUkV(`...`, `mzW6Oz4CW8`);
document.write(JNhbKBseuH);
var vLZVbKYMyZ = document.currentScript;
vLZVbKYMyZ.parentNode.removeChild(vLZVbKYMyZ);
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本档案基于本地捕获在野恶意样本静态逆向拆解撰写）。
* **真实下载样本**：
  * MalwareBazaar 在野样本池捕获实样 | SHA-256：`77f91d200d7ad4f237fa69968853a63f657b961be3d6081b02f61e2ebd127553`
  * 本地样本总库归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/raw_archives/AntiSandbox-AlibabaPhish_77f91d200d7a_77f91d200d7ad4f237fa69968853a63f657b961be3d6081b02f61e2ebd127553.zip`
  * 本地样本总库载荷：[AntiSandbox-AlibabaPhish_77f91d200d7ad4f2.html](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/payloads/AntiSandbox-AlibabaPhish_77f91d200d7ad4f2.html)
