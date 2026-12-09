# [sample] WebSVG_MaerskBillOfLadingBlob_bc2db918（仿马士基海运提单 SVG 多语种假进度提示并走私 ZIP/JS 载荷后跳转官网掩护）

* **攻击类型**：Web 矢量图走私与品牌仿冒（SVG HTML Smuggling / Brand Impersonation）· 伪造马士基海运提单多语种生成进度界面，延迟客户端 Blob 合成含恶意 `.js` 脚本的 ZIP 压缩包并在完成后跳转官网掩人耳目
* **活跃时间与地区**：2025-08-20 首次捕获（内嵌提单日期 `Aug18` / 关联文件名 `2025-08-18`）· 面向全球多语种外贸与航运业务人员（内置英语、西班牙语、法语、德语、中文、日语、俄语、阿拉伯语及葡萄牙语共 9 种语言自动本地化适配）；原始档案未披露具体受害人数与涉案金额
* **涉事软件与样本**：
  * **诱饵文件名与结构**：`MAEU109755452_Bill_of_Lading_2025-08-18.svg`（源自原始档案记录，本地磁盘按哈希命名；体积 `121,850` 字节，画布 `900×120`，内嵌多语种文案字典、客户端 Base64 ZIP 数据及初始隐藏的下载完成提示组）
  * **仿冒品牌**：马士基航运（`Maersk` / `MAERSKLINE`，海运提单编号 `MAEU109755452`）
  * **恶意家族**：`SVG-MaerskBlobSmuggle`
  * **客户端释放归档与内含脚本**：`DOWNLOADED_MAEU109755452_Aug18_MAERSK.zip`（压缩包内含可执行脚本 **`MAEU109755452_Aug18_MAERSKLINE.js`**，未压缩体积 `219,650` 字节 / 压缩体积 `86,752` 字节，采用 `FluxFramework` 变量与正则符号剔除式 `eval` 混淆壳）
  * **外部资源与掩护域名**：PDF 图标外链 `hxxps://cdn-icons-png[.]flaticon[.]com/512/337/337946.png`；下载完成 4 秒后跳转马士基官方网站 `hxxps://www[.]maersk[.]com/`（全过程无密码输入框、系统权限申请或外部载荷下载请求）
  * **SHA-256**：`bc2db918859eb52855cf825b90ed58fa8071d3cb61421900ea707fdc80d5d628`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/raw_archives/SVG-MaerskBlobSmuggle_bc2db918859e_bc2db918859eb52855cf825b90ed58fa8071d3cb61421900ea707fdc80d5d628.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/payloads/SVG-MaerskBlobSmuggle_bc2db918859eb528.svg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿马士基海运提单 SVG 投递与多语种自动生成等待渲染

* **行为序列与强迫交互**：
  1. 攻击者以马士基提单号命名 `.svg` 矢量图附件（`MAEU109755452_Bill_of_Lading_2025-08-18.svg`），借助图形格式规避常规邮件安全网关对可执行脚本或压缩包的拦截。
  2. 受害者在浏览器打开该 `.svg` 后，脚本监听 `DOMContentLoaded` 并调用 `getLocale()` 读取浏览器系统语言（`navigator.language` / `navigator.userLanguage`），自动将界面切换为对应的 9 种内置语种之一，渲染“正在准备运输文件、将自动下载”的状态提示；此时底部包含 PDF 图标和成功确认文案的 `<g id="download-msg">` 组初始保持 `visibility="hidden"` 隐藏。
* **真实诱骗原话 / 界面文案**：

> **【SVG 首屏等待界面文本（英语默认与内置简体中文实录）】**
> * 英语默认界面 (`en`)：`"Preparing Your Shipment Document..."`（英语：“正在准备您的运输文件...”） · `"Please wait while we generate your file. It will download automatically."`（英语：“请稍候，我们正在生成您的文件。它会自动下载。”）
> * 内置简体中文 (`zh`) 适配文案：「正在准备您的运输文件...」 · 「请稍候，我们正在生成您的文件。它会自动下载。」（源码字典同时内置 `es / fr / de / ja / ru / ar / pt` 对应译文）

#### 阶段 2：5 秒延迟静默解码并借客户端 Blob 走私释放 ZIP 压缩包

* **行为序列与强迫交互**：
  1. 页面停留 `5000` 毫秒后，内嵌 `<script type="application/ecmascript">` 将硬编码在脚本常量 `encoded` 中的 Base64 数据通过 `base64ToArrayBuffer()` 还原为字节数组，并刻意声明 MIME 类型为 `application/pdf` 构造客户端 `Blob` 对象。
  2. 脚本动态创建一个不可见的 XHTML `<a>` 节点（`display: none`）并绑定 `URL.createObjectURL(blob)`，模拟用户点击触发自动下载，在无任何外网载荷传输的条件下将 `DOWNLOADED_MAEU109755452_Aug18_MAERSK.zip` 写入受害者本地下载目录。
* **真实诱骗原话 / 界面文案**：原文及本样本未披露本阶段额外弹窗话术（下载动作由定时器与隐藏 `<a>` 节点自动触发）。

#### 阶段 3：显露伪造 PDF 下载完成确认提示并跳转马士基官网掩护

* **行为序列与强迫交互**：
  1. 下载触发后，脚本保持顶部等待提示可见，同时将 `id="download-msg"` 组属性切换为 `visibility="visible"`，在绿色对勾 `✅` 旁展示由 `flaticon[.]com` 加载的 PDF 图标与绿色加粗文件名 `Shipment_Document.pdf`，向受害者制造已获取合法 PDF 提单的视觉错觉。
  2. 文件落盘 `4000` 毫秒后，脚本执行 `window.location.href` 重定向至马士基真实官方网站 `hxxps://www[.]maersk[.]com/`，利用正规航运官网页面消除受害者疑虑。
* **真实诱骗原话 / 界面文案**：

> **【隐藏组显露后的伪造 PDF 下载确认文案（样本源码实录）】**
> * 英语默认界面 (`en`)：`"✅ Thank you! Your file Shipment_Document.pdf has been downloaded!"`（英语：“✅ 谢谢！您的文件 Shipment_Document.pdf 已下载！”）
> * 内置简体中文 (`zh`) 适配文案：「✅ 谢谢！您的文件 Shipment_Document.pdf 已下载！」

#### 阶段 4：诱导解压执行高混淆 `.js` 脚本载荷（静态边界说明）

* **行为序列与强迫交互**：
  1. 落地本地的 `DOWNLOADED_MAEU109755452_Aug18_MAERSK.zip` 内部并无 PDF 提单文件，仅封装了一枚未压缩体积 `219,650` 字节的脚本文件 `MAEU109755452_Aug18_MAERSKLINE.js`。
  2. 该 `.js` 脚本采用符号字符穿插与正则剔除后动态求值（`FluxFramework` + `eval`）的高混淆封装；若外贸人员误将该文件当作电子单据解压并双击运行，将由 Windows Script Host（`wscript.exe`）执行下一阶段恶意载荷。当前分析仅在离线静态边界下核验 SVG 容器结构与内层 ZIP/JS 元数据，未运行内层混淆脚本。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **隐显切换 UI 结构与延迟走私骨架**：
  * 样本利用初始 `visibility="hidden"` 的 `<g id="download-msg">` 配合外部正常图标资源与假 PDF 文件名进行视觉欺骗，并在脚本内使用 `translations` 多语种字典与 `setTimeout` 异步触发下载与官网回跳：
```xml
<svg xmlns="http://www.w3.org/2000/svg" width="900" height="120" xmlns:xlink="http://www.w3.org/1999/xlink">
  <text id="initial-text1" x="10" y="25">Preparing Your Shipment Document...</text>
  <text id="initial-text2" x="10" y="50">Please wait while we generate your file. It will download automatically.</text>
  <g id="download-msg" visibility="hidden">
    <text x="10" y="75">✅</text>
    <text id="thankyou-text" x="40" y="75"></text>
    <image x="210" y="51" width="24" height="24"
           xlink:href="hxxps://cdn-icons-png[.]flaticon[.]com/512/337/337946.png" alt="PDF icon"/>
    <text id="filename-text" x="240" y="75">Shipment_Document.pdf</text>
    <text id="downloaded-text" x="460" y="75"></text>
  </g>
  <script type="application/ecmascript"><![CDATA[
    /* 内置 9 语种本地化字典 translations + getLocale() */
    /* 5000ms 后解码 Base64 ZIP 载荷并生成 type: "application/pdf" 的 Blob 触发下载 */
    /* 随后将 download-msg 设为 visible，4000ms 后跳转 hxxps://www[.]maersk[.]com/ */
  ]]></script>
</svg>
```
* **机制架构与防御缓解**：
  * **防御规避与初始访问架构**：通过内联 Base64 归档与客户端 `Blob` 合成实现零外部载荷流量的离线投递，并结合延迟执行、多语言社工适配、视觉扩展名伪装（`.pdf` 提示 vs `.zip` 实落盘）以及最终跳转真实品牌官网降低受害者与网关警觉。
  * **端侧防御建议**：拦截携带 `<script>` 与大段 Base64 编码数据的 `.svg` 邮件附件或本地文件渲染；对由本地 `.svg` 页面派生的 `blob:` 下载链接及压缩包内含 `.js` 可执行脚本实施强制沙箱隔离与阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案基于本地归档实样静态核验与原样本档案整理）。
* **真实下载样本**：
  * **来源池与情报标签**：`MalwareBazaar_Live`（家族分类：`SVG-MaerskBlobSmuggle`；关联文件名 `MAEU109755452_Bill_of_Lading_2025-08-18.svg`）
  * **SHA-256**：`bc2db918859eb52855cf825b90ed58fa8071d3cb61421900ea707fdc80d5d628`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/raw_archives/SVG-MaerskBlobSmuggle_bc2db918859e_bc2db918859eb52855cf825b90ed58fa8071d3cb61421900ea707fdc80d5d628.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/payloads/SVG-MaerskBlobSmuggle_bc2db918859eb528.svg`
  * **本地历史归档样本路径**：[bc2db918859eb52855cf825b90ed58fa8071d3cb61421900ea707fdc80d5d628.svg](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/bc2db918859eb528/bc2db918859eb52855cf825b90ed58fa8071d3cb61421900ea707fdc80d5d628.svg)
