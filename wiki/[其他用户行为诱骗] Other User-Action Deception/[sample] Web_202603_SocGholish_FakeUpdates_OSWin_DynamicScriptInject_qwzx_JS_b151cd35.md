# [sample] SocGholish 水坑异步脚本注入加载器样本（b151cd35）

* **攻击类型**：Web 受损站点脚本注入与假浏览器更新投递 · 植入极简异步 `<script>` 加载器并由远端动态下发诱骗载荷
* **活跃时间与地区**：2026-03-02 首次捕获 · 面向 Windows 平台访问被入侵合法站点的用户；具体受害规模、地域分布与涉案金额未披露
* **涉事软件与样本**：
  * **诱饵样本文件名与体积**：`b151cd35a8aa986bd6bd6f2148fd9ca37e2953e823d658c088923b49e87b4035.js`（JavaScript 脚本，体积 `259` 字节）
  * **恶意家族与情报标签**：`SocGholish-FakeUpdates-JS`（情报标签：`SocGholish`）
  * **外链载荷 URL**：`hxxps://clients[.]dedicatedservicesusa[.]com/49U5SZj3WiCH9wN71uUVa5H3A2uAsFEwjaZdJo64SzvBqA==`
  * **SHA-256**：`b151cd35a8aa986bd6bd6f2148fd9ca37e2953e823d658c088923b49e87b4035`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/raw_archives/SocGholish-FakeUpdates-JS_b151cd35a8aa_b151cd35a8aa986bd6bd6f2148fd9ca37e2953e823d658c088923b49e87b4035.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/payloads/SocGholish-FakeUpdates-JS_b151cd35a8aa986b.js`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：水坑站点植入 `OS: Win` 标识与 `qwzx` 注入器

* **行为序列与强迫交互**：
  1. 攻击者向被入侵合法网站前端资源植入 259 字节首阶段加载脚本，文件首行标注 `OS: Win` 分流标识。
  2. 访客正常浏览受损页面时，脚本在后台静默加载，声明防重入全局标志 `var qwzx=true` 并立即触发匿名自执行函数（IIFE）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（水坑加载器在页面后台静默执行）。

#### 阶段 2：动态创建异步 `<script>` 节点拉取远端载荷

* **行为序列与强迫交互**：
  1. 注入逻辑调用标准 DOM 接口在页面首个 `<script>` 节点前插入异步外部脚本，目标指向 `clients[.]dedicatedservicesusa[.]com` 下的高熵编码路径。
  2. 远端服务端依据请求上下文过滤探测环境，仅向目标浏览器返回二阶段渲染脚本。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（259 字节本地实样不含任何 UI 弹窗或更新诱导文案）。

#### 阶段 3：远端假浏览器更新覆盖层与下游执行边界

* **行为序列与强迫交互**：
  1. 依据 `SocGholish`（FakeUpdates / TA569）家族攻击模式，二阶段远端脚本在满足条件后于当前网页覆盖渲染仿冒浏览器紧急更新页，诱导用户下载并执行后续恶意 `.js`/`.zip` 加载器。
  2. 分析边界说明：本地 259 字节实样仅覆盖首阶段异步脚本注入，不含更新诱导文案或凭据表单；二阶段 UI 表现取决于远端实时响应。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（远端动态下发内容未包含在本地单包样本中）。

---

### 真实样本静态逆向与代码对抗特征

* **极简异步注入架构与防御缓解**：
  * **加载结构**：样本全文明文且体积仅 259 字节，首行为 `OS: Win` 元信息注释，随后通过 `var qwzx=true` 标志位防止重复执行，并借助 `document.createElement('script')`（设置 `async=1`）与 `insertBefore` 从外域拉取二阶段逻辑。
  * **对抗边界与缓解建议**：由于诱导 UI 与恶意载荷完全后置于远端脚本，静态规则难以仅凭单文件文案判定；建议在网关及浏览器侧部署严格的 `Content-Security-Policy`（CSP `script-src` 白名单）阻断未授权外域脚本注入，并对站内静态 JS 实施完整性校验（SRI）与异常脚本节点创建监控。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案基于本地恶意样本静态分析归档）。
* **真实下载样本**：
  * **来源池与家族**：`live_malwarebazaar`（`SocGholish-FakeUpdates-JS`）
  * **SHA-256**：`b151cd35a8aa986bd6bd6f2148fd9ca37e2953e823d658c088923b49e87b4035`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/raw_archives/SocGholish-FakeUpdates-JS_b151cd35a8aa_b151cd35a8aa986bd6bd6f2148fd9ca37e2953e823d658c088923b49e87b4035.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/payloads/SocGholish-FakeUpdates-JS_b151cd35a8aa986b.js`
  * **本地历史归档样本路径**：[b151cd35a8aa986bd6bd6f2148fd9ca37e2953e823d658c088923b49e87b4035.js](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/b151cd35a8aa986b/b151cd35a8aa986bd6bd6f2148fd9ca37e2953e823d658c088923b49e87b4035.js)
