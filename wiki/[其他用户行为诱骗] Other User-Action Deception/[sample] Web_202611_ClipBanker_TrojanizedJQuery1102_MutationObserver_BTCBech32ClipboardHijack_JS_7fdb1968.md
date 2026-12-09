# [sample] ClipBanker 木马化 jQuery 库与加密货币剪贴板劫持样本（7fdb1968）

* **攻击类型**：Web 前端供应链库篡改与剪贴板劫持（ClipBanker） · 寄生于正版 `jQuery v1.10.2` 末尾篡改用户复制的多链加密货币地址
* **活跃时间与地区**：2026-11-13 首次捕获 · 面向加载受损前端脚本的网页访客与加密资产转账用户；具体受害站点数量与涉案金额未披露
* **涉事软件与样本**：
  * **诱饵样本文件名与体积**：`7fdb1968e2250e20e0d073d905c7dd52614a9c26924e76d641e4030ed7e57637.js`（JavaScript 脚本，原档案亦记为 `.bin`，体积 `97,514` 字节）
  * **伪装载体**：正版 `jQuery v1.10.2` 压缩库外壳
  * **恶意家族与情报标签**：`ClipBanker-TrojanizedJQuery-JS`（标签：`ClipBanker`）
  * **硬编码劫持收款地址**：
    * TRON：`TGYavzGyUMjK99a2wJ3NHCSNUZAQtTm5ho`
    * Ethereum：`0x65b1Df6d5F84A0e6731A3fB9Eaf9aE7881c2F678`
    * Bitcoin Legacy：`1PLVVNquKbW2WDKqjD2HWCc11xNBCCFDGn`
    * Bitcoin Bech32：`bc1qnm90u37nz6kthqk79vzgcrcr4w7h40936j027m`
  * **SHA-256**：`7fdb1968e2250e20e0d073d905c7dd52614a9c26924e76d641e4030ed7e57637`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/raw_archives/ClipBanker-TrojanizedJQuery-JS_7fdb1968e225_7fdb1968e2250e20e0d073d905c7dd52614a9c26924e76d641e4030ed7e57637.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/payloads/ClipBanker-TrojanizedJQuery-JS_7fdb1968e2250e20.js`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：受损站点加载木马化前端依赖库

* **行为序列与强迫交互**：
  1. 攻击者篡改网站托管的第三方前端库文件（`jQuery v1.10.2`），在 90 余 KB 的合法压缩代码末尾静默追加两段剪贴板劫持自执行逻辑。
  2. 访客正常访问相关网页时，浏览器照常初始化 `jQuery` 业务功能，使站点运营方与普通用户难以察觉异常。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（木马代码附着于合法前端库末尾无感加载）。

#### 阶段 2：全局 `copy` 监听与 `MutationObserver` 持久化挂钩

* **行为序列与强迫交互**：
  1. 尾部载荷重写浏览器剪贴板写入接口并注册全局 `copy` 事件处理器，同时在页面加载 1,000ms 后启动 `MutationObserver` 持续监听 `document.body` 的子节点（`childList` 与 `subtree`）变化。
  2. 当单页应用（SPA）动态重绘收款区 DOM 时，监听器自动重新挂载复制拦截逻辑，确保持续生效。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（全程无弹窗或伪造界面）。

#### 阶段 3：毫秒级无声偷换复制的加密钱包地址

* **行为序列与强迫交互**：
  1. 当用户在网页上复制 TRON（`T...`）、以太坊（`0x...`）或比特币（`1...`、`3...`、`bc1q...`、`bc1p...`）收款地址时，脚本拦截默认复制行为并将剪贴板内容替换为攻击者硬编码的对应钱包地址。
  2. 受害者在后续转账页面粘贴地址时若未逐字符核对，资金将直接转入攻击者控制的钱包。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（属于无 UI 交互的透明剪贴板地址篡改行为；样本内亦不含任何登录或密码表单）。

---

### 真实样本静态逆向与代码对抗特征

* **合法库尾注寄生与剪贴板防篡改对抗**：
  * **载体伪装结构**：文件头部完整保留 `/*! jQuery v1.10.2 ... */` 及全部原生库实现（约 93 KB），仅在末尾追加约 4 KB 的劫持逻辑。
  * **双段尾部劫持架构**：尾部实测包含两段叠加的自执行函数（IIFE）：第一段（含中文调试注释）通过覆写 `DataTransfer.prototype.setData` 阻断其他脚本写入剪贴板，并在 `copy` 事件中按正则匹配多链地址进行替换；第二段精简代码再次注册 `copy` 监听器并利用 `MutationObserver` 定时强化挂钩。
  * **防御缓解建议**：网站应为所有引入的第三方脚本启用子资源完整性校验（SRI `integrity` 属性）并对比官方 `jQuery` 校验和；浏览器端及终端安全组件应对脚本拦截 `copy` 事件并调用 `clipboardData.setData` 覆写加密地址模式的行为实施实时告警与阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案基于本地恶意样本静态分析归档）。
* **真实下载样本**：
  * **来源池与家族**：`live_malwarebazaar`（`ClipBanker-TrojanizedJQuery-JS`）
  * **SHA-256**：`7fdb1968e2250e20e0d073d905c7dd52614a9c26924e76d641e4030ed7e57637`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/raw_archives/ClipBanker-TrojanizedJQuery-JS_7fdb1968e225_7fdb1968e2250e20e0d073d905c7dd52614a9c26924e76d641e4030ed7e57637.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/payloads/ClipBanker-TrojanizedJQuery-JS_7fdb1968e2250e20.js`
  * **本地历史归档样本路径**：[7fdb1968e2250e20e0d073d905c7dd52614a9c26924e76d641e4030ed7e57637.js](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/7fdb1968e2250e20/7fdb1968e2250e20e0d073d905c7dd52614a9c26924e76d641e4030ed7e57637.js)
