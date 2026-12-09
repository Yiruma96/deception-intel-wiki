# [sample] Windows_202612_AsyncRAT_OrdenDeCompra_ForgedChromiumBSDHeader_JS_6af36c2e（2026-12 西语采购单主题 ORDEN DE COMPRA.js：伪造 Chromium BSD-3 开源协议头反检测加载器实样）

* **攻击类型**：其他用户行为诱骗（采购单主题脚本投递与伪造开源协议头反检测 · Execution / Defense Evasion） · 通过西班牙语采购订单文件名诱导企业财务或采购人员双击执行，文件首部伪造 Chromium BSD-3-Clause 开源协议注释欺骗静态检测，内部以数值编码数组与分块例程掩护隐藏载荷
* **活跃时间与地区**：2026-12-03 首次捕获（MalwareBazaar 归档） · 面向西班牙语商业采购与办公场景；具体受害地区、感染数量与涉案金额未在原档案中披露
* **涉事软件与样本**：
  * **诱饵载体与文件特征**：原始交付文件名 `ORDEN DE COMPRA.js`（Windows JScript 明文脚本，实测体积 `119,175` 字节，共 `879` 行，无数字签名；文件首部伪造 `// chromium base shim // license: bsd-3-clause // r7883 // Notification handler` 开源协议注释）
  * **恶意家族与归类**：情报归档标签 `AsyncRAT, js`（`AsyncRAT-ForgedOSSHeader-JS`）；本地可见字节仅呈现加载器与数值数组混淆骨架，不含权限弹窗、网页表单或密码输入框（原旧档案历史索引曾关联不相关 APT 页面，本地字节与样本池均无该归属实据）
  * **网络与结构边界**：可见字节中无明文 URL、域名或 C2 地址；脚本包含 `96` 字符分块重组函数、数值数组 `runSeek` 及自执行入口 `task811()`
  * **SHA-256**：`6af36c2ef60a11219440da490784b0f2baf607857d24cd681ba5b1327ef85706`（加密归档 ZIP SHA-256：`bb85351c795b29abfc551a94b59fb419ad2f2234913dfd4d5ca20f3a6bcba3c2`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/AsyncRAT-ForgedOSSHeader-JS_6af36c2ef60a_6af36c2ef60a11219440da490784b0f2baf607857d24cd681ba5b1327ef85706.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/AsyncRAT-ForgedOSSHeader-JS_6af36c2ef60a1121.js`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：西语采购单命名投递与 Chromium 开源协议头伪装

* **行为序列与强迫交互**：
  1. 依据 MalwareBazaar 情报归档，攻击者以西班牙语“采购订单”命名 `.js` 附件向目标财务或采购部门投递，诱骗收件人在附件或下载目录中双击打开。
  2. 脚本开头刻意注入伪造的 Chromium 开源许可注释（`BSD-3-Clause`）及工程函数名，企图干扰依赖开源许可白名单特征的静态分类模型与人工初筛。
* **真实诱骗原话 / 界面文案**：原文未披露投递邮件正文或对话诱骗话术（脚本自身不含弹窗或网页界面），诱骗文案仅见于情报归档记录的原始交付文件名。

> **【伪装投递文件名（情报归档元数据）】**
> * `"ORDEN DE COMPRA.js"`（西班牙语：“采购订单 .js”）

#### 阶段 2：WSH 宿主执行与数值查找数组解码

* **行为序列与强迫交互**：
  1. 目标双击文件后，Windows Script Host（`wscript.exe`）在无浏览器 DOM 环境下接管运行，从脚本末尾自调用入口 `task811()` 切入主流程 `run()`。
  2. 执行流结合 `core()` 无害校验、`96` 字符分块重组及 `cfgFrame` 等例程对 `runSeek` 等多段编码与数值查找数组进行解码，逐步还原被隐藏的参数与执行数据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：二阶段远控载荷展开与静态边界说明

* **行为序列与强迫交互**：
  1. 根据原档案归档情报，完成运行期解码后释放的下游远控木马指向 `AsyncRAT`，用于建立持久化与远程控制通道。
  2. 静态分析边界说明：本地 `119,175` 字节明文文本中仅可见伪造开源头、辅助函数与编码数组，未直接暴露明文 C2 URL、采购单诱饵字串或远控主体，完整外联 IOC 需待隔离环境运行期解码后证实。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **伪造 Chromium 开源许可注释头锚点（核验自本地实样 `6af36c2e...js` 第 1–4 行）**：
  * 文件首部借用 Chromium 项目标识与 `BSD-3-Clause` 协议头掩盖恶意脚本属性，并与同期捕获的 `AgentTesla` 假 Unity 6 头样本（`c209e8b8`）呈现同类“伪知名开源/商业源码头”对抗模式（仅展示非功能性注释锚点）：
```javascript
// chromium base shim
// license: bsd-3-clause
// r7883
// Notification handler
```
* **架构原理与防御缓解措施**：
  * **架构原理（Execution / Defense Evasion）**：通过“知名开源许可注释伪装 + `96` 字符分块重组 + 数值数组与加密块查表还原”规避静态关键 API 匹配与文本分类器判黑。
  * **防御缓解措施**：网关与终端静态引擎应剥离文件头部注释干扰，对声称浏览器/引擎源码却由非浏览器宿主（`wscript.exe`）执行的外部 `.js` 文件提升风险权重，重点识别自执行闭包搭配大段编码数组及宿主对象动态构造的模式，并在策略层面限制未签名 `.js` 直接执行。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案基于原有样本档案及本地实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/6af36c2ef60a11219440da490784b0f2baf607857d24cd681ba5b1327ef85706/](https://bazaar.abuse.ch/sample/6af36c2ef60a11219440da490784b0f2baf607857d24cd681ba5b1327ef85706/)
  * **SHA-256**：`6af36c2ef60a11219440da490784b0f2baf607857d24cd681ba5b1327ef85706`（加密归档 ZIP SHA-256：`bb85351c795b29abfc551a94b59fb419ad2f2234913dfd4d5ca20f3a6bcba3c2`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/AsyncRAT-ForgedOSSHeader-JS_6af36c2ef60a_6af36c2ef60a11219440da490784b0f2baf607857d24cd681ba5b1327ef85706.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/AsyncRAT-ForgedOSSHeader-JS_6af36c2ef60a1121.js`
  * **关联本地历史归档路径**：[6af36c2ef60a11219440da490784b0f2baf607857d24cd681ba5b1327ef85706.js](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/6af36c2ef60a1121/6af36c2ef60a11219440da490784b0f2baf607857d24cd681ba5b1327ef85706.js)；[6af36c2ef60a11219440da490784b0f2baf607857d24cd681ba5b1327ef85706.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/6af36c2ef60a11219440da490784b0f2baf607857d24cd681ba5b1327ef85706.zip)
