# [sample] WebSVG_SwiftMT103WireCopy_9674d2b5（仿 SWIFT MT103 国际电汇回单卡片 SVG 内嵌脚本走私 ZIP/JS 载荷）

* **攻击类型**：Web 矢量图走私与品牌仿冒（SVG HTML Smuggling / Brand Impersonation）· 伪造 SWIFT 国际电汇回单下载卡片，诱导点击触发客户端脚本本地合成含恶意 `.js` 脚本的 ZIP 压缩包
* **活跃时间与地区**：2025-01-29 首次捕获 · 面向外贸与企业财务人员（界面采用英语）；档案体积 `127,873` 字节，原始记录未披露具体受害人数与涉案金额
* **涉事软件与样本**：
  * **诱饵文件名与结构**：`Mai Swift-TT220412 Report.svg`（体积 `127,873` 字节，声明 `viewBox="0 0 800 600"`；内嵌 `2,305` 字节 Base64 PNG 版 SWIFT 徽标与 `Swift Transactions/Swift Transaction Report.js` ZIP 载荷）
  * **仿冒品牌**：`Swift Global Services`（SWIFT 国际电汇回单门户）
  * **恶意家族**：`SVG-SwiftMT103Phish`
  * **网络与域名特征**：全离线自包含 SVG，无外部下载域名或外联 C2（仅声明 SVG/XHTML 标准 XML 命名空间，无密码输入控件）
  * **SHA-256**：`9674d2b52d51d8bff2c9e8a39a6b1b22449d96d1fb72638534b06352c6573ed5`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/raw_archives/SVG-SwiftMT103Phish_9674d2b52d51_9674d2b52d51d8bff2c9e8a39a6b1b22449d96d1fb72638534b06352c6573ed5.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/payloads/SVG-SwiftMT103Phish_9674d2b52d51d8bf.svg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿 SWIFT 国际电汇回单 SVG 投递与下载卡片渲染

* **行为序列与强迫交互**：
  1. 攻击者以 `Mai Swift-TT220412 Report.svg` 投递矢量图附件，利用图形格式绕过传统邮件网关对可执行脚本或压缩包的拦截。
  2. 受害者在浏览器打开后，SVG 纯矢量渲染出高仿 SWIFT 付款通知界面：顶部展示 `Swift` 徽标与“付款传输副本已处理”状态，主体提供两张带红色 PDF 图标的可点击下载卡片（分别伪装为 `224 KB` 的 `MT103 Mai.pdf` 与 `516 KB` 的 `Swift Mai.pdf`），尾部附带伪造版权声明。
* **真实诱骗原话 / 界面文案**：

> **【SVG 仿 SWIFT 汇款通知卡片可见文本】**
> * 顶部抬头与状态：`"Payment Transmission copy"`（英语：“付款传输副本”） · `"Processed"`（英语：“已处理”）
> * 下载提示：`"Report is available for download"`（英语：“报告可供下载”）
> * 伪造文件卡片一：`"PDF"` / `"MT103 Mai.pdf"` / `"224 KB"`
> * 伪造文件卡片二：`"PDF"` / `"Swift Mai.pdf"` / `"516 KB"`
> * 底部版权伪装：`"© 2025 Swift Global Services. All rights reserved."`（英语：“© 2025 Swift 全球服务公司。保留所有权利。”）

#### 阶段 2：点击伪造 PDF 卡片触发内嵌脚本本地合成 ZIP 归档

* **行为序列与强迫交互**：
  1. 尽管卡片界面标示为 `.pdf` 财务回单，两个卡片分组节点均绑定点击事件，分别触发下载 `MT103 Mai.zip` 或 `Swift Mai.zip`。
  2. 受害者点击任意卡片后，SVG 内嵌 `<script type="application/ecmascript">` 不经过任何外部 HTTP 下载请求，直接引用预置在客户端内存中的 `data:application/java-archive;base64` 数据流，借助动态创建的 XHTML `<a>` 下载节点将同一份 ZIP 归档落盘。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（交互完全复用阶段 1 中的伪造 PDF 下载卡片）。

#### 阶段 3：诱导解压并运行 `Swift Transaction Report.js` 脚本（边界说明）

* **行为序列与强迫交互**：
  1. 落地 ZIP 压缩包内部并非 PDF 汇款单据，而是包含目录 `Swift Transactions/` 及其下的可执行脚本 `Swift Transactions/Swift Transaction Report.js`（未压缩体积 `334,392` 字节）。
  2. 若财务人员解压并双击该 `.js` 文件，系统将调用 Windows Script Host 执行下一阶段恶意代码；本静态 SVG 样本未包含登录表单或密码输入框，后续具体感染行为位于 `.js` 载荷内部。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **纯矢量卡片结构与真实载荷命名实证**：
  * 样本通过 `<image>` 内嵌 Base64 PNG 版 SWIFT 徽标，并利用两个 `<g onclick="...">` 分组将视觉上的 `.pdf` 卡片映射为 `.zip` 下载动作（静态 UI 与实际下载后缀不一致）：
```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 600">
  <image href="data:image/png;base64,<SWIFT_LOGO_OMITTED>" x="20" y="25" width="100" height="35"/>
  <text x="200" y="35">Payment Transmission copy</text>
  <text x="20" y="120">Report is available for download</text>
  <!-- 视觉显示 MT103 Mai.pdf / Swift Mai.pdf，实际触发下载同名 .zip -->
  <g transform="translate(20, 180)" onclick="downloadFile('MT103 Mai.zip')">
    <text id="text1">PDF</text><text>MT103 Mai.pdf</text><text>224 KB</text>
  </g>
  <g transform="translate(20, 300)" onclick="downloadFile('Swift Mai.zip')">
    <text id="text2">PDF</text><text>Swift Mai.pdf</text><text>516 KB</text>
  </g>
</svg>
```
* **走私架构机制与防御缓解**：
  * **架构原理（防御规避 / 初始访问）**：将 ZIP 归档以 `data:application/java-archive;base64,...` MIME 伪装形式内联至 SVG `<![CDATA[...]]>` 脚本块，规避邮件网关附件扫描与网络代理下载审计，实现零外链、客户端本地写盘。
  * **防御缓解措施**：在邮件网关与浏览器安全策略中拦截含 `<script>` 标签及高熵 Base64 数据 URI 的 `.svg` 附件；对本地 `.svg` 触发的 `.zip` 下载及其内部 `.js` 可执行脚本实施强制阻断与沙箱隔离。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案基于本地归档实样静态核验与原样本档案整理）。
* **真实下载样本**：
  * **来源池与情报标签**：`MalwareBazaar_Live`（家族分类：`SVG-SwiftMT103Phish`；原始文件名 `Mai Swift-TT220412 Report.svg`）
  * **SHA-256**：`9674d2b52d51d8bff2c9e8a39a6b1b22449d96d1fb72638534b06352c6573ed5`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/raw_archives/SVG-SwiftMT103Phish_9674d2b52d51_9674d2b52d51d8bff2c9e8a39a6b1b22449d96d1fb72638534b06352c6573ed5.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/payloads/SVG-SwiftMT103Phish_9674d2b52d51d8bf.svg`
  * **关联本地历史归档路径**：[9674d2b52d51d8bff2c9e8a39a6b1b22449d96d1fb72638534b06352c6573ed5.svg](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9674d2b52d51d8bf/9674d2b52d51d8bff2c9e8a39a6b1b22449d96d1fb72638534b06352c6573ed5.svg)
