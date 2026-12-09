# [sample] WebPhish_OneMomentStealthLoader_c169def5（仿安全校验等待页 One moment, please... 与七项反自动化指纹门控表单提交器）

* **攻击类型**：Web 隐蔽过渡页与反沙箱门控（Interstitial Cloaking Gate & Anti-Sandbox Fingerprinting）· 仿安全等待界面、浏览器自动化指纹探测与隐藏表单/XHR 分流
* **活跃时间与地区**：2025–2026 年捕获 · Web 跨地区分发（加载页面为英语提示；关联投递载荷参数指向 `futurebuilders4c[.]com/futurebuilders4c.zip`）；原始档案未披露具体受害规模与涉案金额
* **涉事软件与样本**：
  * **伪装界面**：绿色系安全校验加载页（网页标题 `One moment, please...`，内嵌绿色旋转 SVG `<title>Loader</title>`；体积 `11,860` 字节）
  * **恶意家族**：`StealthLoader-Phish`
  * **交互端点与载荷参数**：相对路径接口 `/z0f76a1d14fd21a8fb5fd0d03e0fdc3d3cedae52f`；参数 `pdata=https%3A%2F%2Ffuturebuilders4c.com%2Ffuturebuilders4c.zip`、`wsidchk=7038108`、`ts=1784638022`、`id=7fa3b767c460b54a2be4d49030b349c7`（探测失败上报时 `id=a6105c0a611b41b08f1209506350279e`）
  * **SHA-256**：`c169def52ddb42d1d8db954e2d8c77a8faad74474df430a146e4373871bd93bf`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/raw_archives/StealthLoader-Phish_c169def52ddb_c169def52ddb42d1d8db954e2d8c77a8faad74474df430a146e4373871bd93bf.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/payloads/StealthLoader-Phish_c169def52ddb42d1.html`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿安全校验等待过渡页渲染与用户安抚

* **行为序列与强迫交互**：
  1. 受害者访问恶意链接或打开钓鱼过渡页后，浏览器呈现类似安全网关或防护盾（如常见 WAF/SSO 校验）的极简等待页面。
  2. 页面展示绿色叶片状旋转 SVG 动画（`<title>Loader</title>`）及居中的请求核验提示文案，利用“正在核验请求”的常规等待体验降低受害者对后续跳转或下载的警觉，同时 `<head>` 内置每 `5,000` 毫秒触发一次 `window.location.reload()` 的兜底刷新循环。
* **真实诱骗原话 / 界面文案**：

> **【过渡等待页标题与前台提示文案】**
> * `"One moment, please..."`（英语，网页 `<title>`：“请稍候……”）
> * `"Loader"`（英语，SVG 加载图标 `<title>`：“加载器”）
> * `"Please wait while your request is being verified..."`（英语，页面主体居中绿色提示：“正在验证您的请求，请稍候……”）

#### 阶段 2：混淆脚本执行七项浏览器自动化与沙箱环境指纹检测

* **行为序列与强迫交互**：
  1. 页面触发 `DOMContentLoaded`（或 IE 兼容 `onreadystatechange`）后，经 `1,000` 毫秒延迟执行经过字符串数组旋转混淆的校验函数。
  2. 脚本调用 `a0z` 对象中定义的 7 项浏览器环境检测原语，排查当前访问端是否为安全沙箱、无头浏览器或爬虫：
     - `webdriverCheck`：检测 `'webdriver' in window || !!navigator.webdriver`；
     - `userAgentCheck`：正则匹配 `/headless|bytespider/i`；
     - `appVersionCheck`：正则匹配 `/headless/i`；
     - `pluginArraySpoofing`：校验 `PluginArray.prototype === navigator.plugins.__proto__` 及首项原型一致性；
     - `mimeTypeArraySpoofing`：校验 `MimeTypeArray.prototype === navigator.mimeTypes.__proto__` 及首项原型一致性；
     - `noLanguage`：检测 `!navigator.language || navigator.languages.length === 0`；
     - `zeroOuterDimensions`：检测 `window.outerHeight === 0 && window.outerWidth === 0`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（环境检测逻辑在混淆脚本后台静默完成）。

#### 阶段 3：按指纹检测结果分流上报或隐藏表单提交跳转

* **行为序列与强迫交互**：
  1. 若 7 项检测中有任意一项触发（`failedChecks.length > 0`），脚本判定访问端疑似沙箱或分析爬虫，立即构造 `XMLHttpRequest` `GET` 请求上报至 `/z0f76a1d14fd21a8fb5fd0d03e0fdc3d3cedae52f`，携带 `id=a6105c0a611b41b08f1209506350279e`、`ts=1784638022`、`wsidchk=7038108`、`pdata=https%3A%2F%2Ffuturebuilders4c.com%2Ffuturebuilders4c.zip` 及全部命中的 `failedChecks` 名称，而不提交主跳转表单（使分析端停留在无害的等待页或被分流至空响应）。
  2. 若全部检测均通过（判定为真实人工浏览器用户），脚本在 `<div id="dejhivjjd1iw">` 内动态创建 `style="display:none;"` 的隐藏 `<form>`，填入 `wsidchk=7038108`、`pdata=https%3A%2F%2Ffuturebuilders4c.com%2Ffuturebuilders4c.zip`、`id=7fa3b767c460b54a2be4d49030b349c7` 与 `ts=1784638022`，并自动调用 `form.submit()` 提交 `GET` 请求至 `/z0f76a1d14fd21a8fb5fd0d03e0fdc3d3cedae52f`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（整个请求分流与表单提交通过隐藏 DOM 自动完成）。

#### 阶段 4：下游跳转目标与载荷投递边界

* **行为序列与强迫交互**：
  1. 服务端 `/z0f76a1d14fd21a8fb5fd0d03e0fdc3d3cedae52f` 校验 `wsidchk` 与 `ts` 后，可依据 `pdata` 指向的 `futurebuilders4c[.]com/futurebuilders4c.zip` 或服务端动态响应继续向真实访客下发下一阶段压缩包载荷或跳转页面。
  2. 静态实测边界说明：本 11,860 字节本地 HTML 页面本身不含任何 `<input type="password">` 凭据输入框，亦未内嵌明文最终钓鱼页面代码；其完整攻击效果依赖服务端接口 `/z0f76a1d14fd21a8fb5fd0d03e0fdc3d3cedae52f` 与外部地址 `futurebuilders4c[.]com/futurebuilders4c.zip` 的运行期联动。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（下游服务端返回页及 ZIP 包未包含在当前单文件样本中）。

---

### 真实样本静态逆向与代码对抗特征

* **自动重载兜底与 `javascript-obfuscator` 字符串数组混淆**：
  * 头部设置 5 秒自动刷新定时器，主脚本采用自校验正则防篡改（`(((.+)+)+)+$`）与旋转偏移字符串表 `a0s()`（偏移基准 `0xe0`），并将 `wsidchk` 校验值拆分为 `(+!+[]...)` JSFuck 风格算术表达式（计算结果 `3551846 + 3486262 = 7038108`）：
```javascript
setTimeout(function(){
    window.location.reload();
}, 5000);
```
* **反自动化检测矩阵与分流提交逻辑（还原后核心片段）**：
```javascript
var a0z = {
  'webdriverCheck': function() { return 'webdriver' in window || !!navigator.webdriver; },
  'userAgentCheck': function() { return /headless|bytespider/i.test(navigator.userAgent); },
  'appVersionCheck': function() { return /headless/i.test(navigator.appVersion); },
  'pluginArraySpoofing': function() { /* 校验 PluginArray.prototype 与 navigator.plugins.__proto__ */ },
  'mimeTypeArraySpoofing': function() { /* 校验 MimeTypeArray.prototype 与 navigator.mimeTypes.__proto__ */ },
  'noLanguage': function() { return !navigator.language || navigator.languages.length === 0; },
  'zeroOuterDimensions': function() { return window.outerHeight === 0 && window.outerWidth === 0; }
};
// 若 failedChecks.length > 0：XHR GET /z0f76a1d14fd21a8fb5fd0d03e0fdc3d3cedae52f?...&failedChecks=...
// 否则构建隐藏 form (method="GET", action="/z0f76a1d14fd21a8fb5fd0d03e0fdc3d3cedae52f") 并调用 submit()
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案为基于真实落地 HTML 样本的静态逆向分析档案）。
* **真实下载样本**：
  * **来源池与情报标签**：`MalwareBazaar_Live`（家族分类：`StealthLoader-Phish`）
  * **SHA-256**：`c169def52ddb42d1d8db954e2d8c77a8faad74474df430a146e4373871bd93bf`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/raw_archives/StealthLoader-Phish_c169def52ddb_c169def52ddb42d1d8db954e2d8c77a8faad74474df430a146e4373871bd93bf.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/payloads/StealthLoader-Phish_c169def52ddb42d1.html`
  * **本地历史归档样本路径**：[c169def52ddb42d1d8db954e2d8c77a8faad74474df430a146e4373871bd93bf.html](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c169def52ddb42d1/c169def52ddb42d1d8db954e2d8c77a8faad74474df430a146e4373871bd93bf.html)
