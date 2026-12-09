# [sample] AgentTesla 零外联 HTML 走私本地合成双扩展名 PE 投递样本（P_O_17777211341..pdf.html · 148bfd4d）

* **攻击类型**：Web HTML 走私（HTML Smuggling）与双扩展名可执行体伪装 · 离线内联 Base64 MZ 可执行体、浏览器加载自动触发 Blob 下载及 `..pdf.exe` 双点扩展名欺骗
* **活跃时间与地区**：2024-05-10 首次捕获 · 目标地区、受害规模与涉案金额未在原始样本档案中披露
* **涉事软件与样本**：
  * **诱饵 HTML 文件名与体积**：`P_O_17777211341..pdf.html`（HTML 文档，体积 `220,916` 字节，网页标题 `Execute Script`）
  * **恶意家族与情报标签**：`AgentTesla-HTMLSmuggling`（MalwareBazaar 标签：`AgentTesla, html, HTML-smuggling`）
  * **本地合成释放文件名**：`P_O_17777211341..pdf.exe`
  * **内嵌 PE 载荷元数据**：`164,352` 字节 x64 Windows PE（SHA-256 `0f0161ea115706bca68572a3f088d9f20a870e5e77baa412aabe1628fe120a68`，`.NET Framework 4.5` 程序集，内部文件名 `JHh888.exe` / PDB `JHh888.pdb` / 描述 `DarkProgram`，使用 `Confuser.Core 1.6.0+447341964f` 混淆保护，含 `zk(;h ]x`、`.text`、`.rsrc` 三个节）
  * **外链域名**：无（完全离线，HTML 内无任何外部 URL）
  * **SHA-256**：`148bfd4d5cf5b4221368cec9032ecebc3f543dc9a9f2101dbf3a8f9bc4d841c6`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/raw_archives/AgentTesla-HTMLSmuggling_148bfd4d5cf5_148bfd4d5cf5b4221368cec9032ecebc3f543dc9a9f2101dbf3a8f9bc4d841c6.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/payloads/AgentTesla-HTMLSmuggling_148bfd4d5cf5b422.html`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：采购订单 `.pdf.html` 附件投递与网关绕过

* **行为序列与强迫交互**：
  1. 攻击者将内嵌 Base64 PE 的网页伪装成采购订单（Purchase Order）附件，命名为 `P_O_17777211341..pdf.html` 进行投递。
  2. 由于载荷以文本 Base64 形式内联在 HTML 脚本变量中且页面零外联，邮件网关与网络代理难以直接按二进制可执行附件或恶意下载链接拦截。
* **真实诱骗原话 / 界面文案**：原文未披露投递邮件正文话术。

#### 阶段 2：页面自动拼接 `Blob` 并本地落盘 `..pdf.exe`

* **行为序列与强迫交互**：
  1. 受害者双击打开 `P_O_17777211341..pdf.html` 后，页面 `<body>` 为空，但 `window.onload` 立即调用 `saveAndExecuteBinaryFile()`。
  2. 脚本经 `atob()` 将 `base64Data` 解码为 `Uint8Array`，封装为 `application/octet-stream` Blob 并生成 `blob:` URL，随后动态创建 `<a download="P_O_17777211341..pdf.exe">` 触发 `link.click()` 自动下载。
  3. 触发下载并清理 DOM 与 `revokeObjectURL(url)` 后，页面弹出成功提示弹窗，并设置 `1,000` 毫秒定时器尝试赋址 `window.location.href = url`。
* **真实诱骗原话 / 界面文案**：

> **【HTML 页面标题与下载提示弹窗】**
> * `"Execute Script"`（英语，网页 `<title>`：“执行脚本”）
> * `"Document downloaded successfully!"`（英语，`alert` 弹窗提示：“文档已成功下载！”）

#### 阶段 3：双点双扩展名伪装诱导运行与窃密边界

* **行为序列与强迫交互**：
  1. 在默认隐藏已知文件扩展名的 Windows 资源管理器中，落盘文件 `P_O_17777211341..pdf.exe` 呈现为 `P_O_17777211341..pdf`，诱导受害者误以为已成功下载采购单 PDF 并双击执行。
  2. 一旦执行该 `.NET` 可执行体，释放由 Confuser 保护的下游窃密载荷（依据 MalwareBazaar 情报归类为 `AgentTesla`）。
  3. 静态边界说明：HTML 页面自身无任何登录表单或 `<input type="password">` 控件，完全承担离线走私投递功能。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（嵌入 PE 经混淆保护，未展示可见前端诱饵界面）。

---

### 真实样本静态逆向与代码对抗特征

* **零外联离线 HTML 走私结构**：
  * 页面通过 `window.onload` 全自动将硬编码 MZ PE 头 Base64 字符串转为本地可执行文件，源码中仍保留生成器模板注释：
```javascript
// Function to create a binary file from base64 encoded data
function createBinaryFile() {
    var base64Data = "TVqQAAMAAAAEAAAA..."; // 内联 164,352 字节 .NET PE (JHh888.exe)
    var byteArray = atob(base64Data);
    var array = new Uint8Array(byteArray.length);
    ...
    return array;
}
function saveAndExecuteBinaryFile() {
    var blob = new Blob([createBinaryFile()], { type: 'application/octet-stream' });
    var url = window.URL.createObjectURL(blob);
    var link = document.createElement('a');
    link.href = url;
    link.download = 'P_O_17777211341..pdf.exe';
    ...
    alert('Document downloaded successfully!');
}
window.onload = saveAndExecuteBinaryFile;
```
* **内联 PE 静态元数据摘要**：
  * 解码 `base64Data` 后得到完整 x64 PE 文件（`164,352` 字节，SHA-256 `0f0161ea115706bca68572a3f088d9f20a870e5e77baa412aabe1628fe120a68`），含 `.NET Framework 4.5` 元数据、`JHh888.exe` / `DarkProgram` 标识及 `Confuser.Core 1.6.0+447341964f` 混淆签名。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案为基于真实落地 HTML 样本的静态逆向分析档案）。
* **真实下载样本**：
  * **来源池与情报标签**：`live_malwarebazaar`（家族分类：`AgentTesla-HTMLSmuggling`；原始文件名 `P_O_17777211341..pdf.html`；标签 `AgentTesla, html, HTML-smuggling`）
  * **SHA-256**：`148bfd4d5cf5b4221368cec9032ecebc3f543dc9a9f2101dbf3a8f9bc4d841c6`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/raw_archives/AgentTesla-HTMLSmuggling_148bfd4d5cf5_148bfd4d5cf5b4221368cec9032ecebc3f543dc9a9f2101dbf3a8f9bc4d841c6.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/payloads/AgentTesla-HTMLSmuggling_148bfd4d5cf5b422.html`
  * **本地历史归档样本路径**：[148bfd4d5cf5b4221368cec9032ecebc3f543dc9a9f2101dbf3a8f9bc4d841c6.html](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/148bfd4d5cf5b422/148bfd4d5cf5b4221368cec9032ecebc3f543dc9a9f2101dbf3a8f9bc4d841c6.html)
