# [sample] WebSVG_ClickBlobTab_2026Apr_InteractiveBlobPhish_837a3d2d（仿哥伦比亚司法系统点击触发 Blob 动态造页与加密 ZIP 走私 SVG 实样）

* **攻击类型**：HTML 走私与客户端动态造页诱骗（SVG 容器封装点击门控 `blob:` HTML 合成 + 伪造司法文书下载引导加密恶意 ZIP 投递）
* **活跃时间与地区**：2026-04-13（MalwareBazaar 首次捕获）· 面向西班牙语/哥伦比亚受众（仿冒哥伦比亚司法机构 `Rama Judicial` 与总检察院 `Fiscalía General de la Nación`，页面标注波哥大地址与 `Octubre 8 2025`）· SVG 载体体积 1,039,684 字节，解码后内嵌加密 ZIP 载荷内含 2,463,739 字节 `.js` 脚本
* **涉事软件与样本**：伪装机构为哥伦比亚司法系统（`Rama Judicial República de Colombia` / `Portal de Consulta Ciudadana` / `Fiscalía General de la Nación` / `Superintendencia de Justicia - RIDJ`）；恶意家族归类 `SVG-ClickBlob-Phish`；原始归档交付名 `837a3d2da109d9889fd481898f042f5d67664b83185d15a01a6f95799c8d3644.bin`；下载投递压缩包名 `CERT_Oficio_ZIP0020269960004502.zip`（内含加密脚本 `_pdf_ZIP000202630021579999321014552.js`，页面展示解压密码 `0413`）；载体零静态外部 URL；实样 SHA-256 `837a3d2da109d9889fd481898f042f5d67664b83185d15a01a6f95799c8d3644`（加密归档包 SHA-256 `33f174c4583bc4e3a3636ced083643a094d93eba76c5b3ada669ab512893b4df`）；本地样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/raw_archives/SVG-ClickBlob-Phish_837a3d2da109_837a3d2da109d9889fd481898f042f5d67664b83185d15a01a6f95799c8d3644.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/payloads/SVG-ClickBlob-Phish_837a3d2da109d988.svg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高仿司法门户 SVG 落地页渲染与点击诱导

* **行为序列与强迫交互**：
  1. 攻击者向目标投递 1.04 MB（`1,039,684` 字节）自包含 SVG 文件。浏览器打开该 SVG 后，通过内联 Base64 PNG 底图渲染高仿哥伦比亚司法系统“公民查询门户（Portal de Consulta Ciudadana）”页面，顶部包含最高司法委员会、最高法院、宪法法院等五色机构栏及国徽标识。
  2. 页面中央显示醒目的 `DESCARGAR DOCUMENTO`（下载文档）标题及总检察院信息，并将整个根文档光标样式设为 `cursor: pointer`，诱导受害者点击页面任意位置下载所谓的司法诉讼文书。
  3. 在无人工点击触发时，该 SVG 既不渲染输入框，也不发起任何网络外联，甚至静态提取不出任何钓鱼 URL，以此规避自动化沙箱与被动网关扫描。
* **真实诱骗原话 / 界面文案**：

> **【SVG 一阶段伪造司法门户界面文案】**
> * `"Consejo Superior de la Judicatura | Corte Suprema de Justicia | Consejo de Estado | Corte Constitucional | Comisión Nacional de Disciplina Judicial"`（哥伦比亚五大司法机构顶部导航条）
> * `"Portal de Consulta Ciudadana — Sistema de Información Judicial"`（公民查询门户——司法信息系统）
> * `"PROCESALES — DESCARGAR DOCUMENTO"`（诉讼文件——下载文档）
> * `"Fiscalia General de la Nación | Diagonal 22G No. 52-01, Bogotá D.C. | Línes Nacional: 122"`（总检察院地址与全国热线）

![阶段 1 实景（本机实拍）：仿哥伦比亚司法机构公民查询门户 SVG 渲染图（SHA-256 前缀 837a3d2da109），可见顶部五色司法机构栏、RAMA JUDICIAL 国徽徽标、Portal de Consulta Ciudadana 蓝底横幅与 DESCARGAR DOCUMENTO 诱导文字](../../assets/samples/web/837a3d2da109_offline_browser.png)

#### 阶段 2：用户点击门控解码与 `blob:` 新标签页动态生成

* **行为序列与强迫交互**：
  1. SVG 页面加载时通过自执行脚本对两段索引重排数组（`_jHsGajSgvC` 与 `_QhWaXwrcDk`）执行乱序还原、Base64 解码以及循环密钥 XOR 解密（密钥 `_UYsnZEcjXd = "XOtfoNEhKLkK"`），在内存中拼装出完整二阶段 HTML 文档字符串 `html`。
  2. 一旦受害者真实点击页面，全局注册的 `document.addEventListener("click", ...)` 事件处理器即被触发，在浏览器客户端本地调用 `new Blob([html], {type:"text/html"})` 与 `URL.createObjectURL(blob)` 生成临时本地地址 `blob:null/...`，并通过 `window.open(url, "_blank")` 弹出全新标签页展示二阶段载荷页面。
* **真实诱骗原话 / 界面文案**：本阶段为前端脚本静默解码与 `blob:` 页面拉起过程，无额外独立弹窗提示。

#### 阶段 3：二阶段“司法文书下载”进度伪装与加密恶意 ZIP 自动投递

* **行为序列与强迫交互**：
  1. 新打开的 `blob:` 标签页自称“司法监管局——综合司法数据网络（SUPERINTENDENCIA DE JUSTICIA - RIDJ）”，展示伪造的案件卷宗编号 `FGN-2027-206012`。
  2. 页面加载 `1061ms` 后自动启动伪造进度条（`Procesando Documentos Oficiales`），从 `0%` 推进至 `100% completado`，随后隐藏进度条并显示“下载成功完成（Descarga Completada Exitosamente）”提示。
  3. 进度条结束 `200ms` 后，脚本调用 `download_1029a05d8df24c36()` 将内嵌分片数组 `frags_3b02ef03a8480693` 重组为内存中的加密 ZIP 压缩包，并自动触发浏览器下载 `CERT_Oficio_ZIP0020269960004502.zip`（内部包含 2,463,739 字节加密脚本 `_pdf_ZIP000202630021579999321014552.js`）。
  4. 随后页面展示“安全信息（Informacion de Seguridad）”卡片，以大号字体向受害者给出解压密码 `0413`，诱骗受害者手动输入密码解压并双击运行压缩包内的 `.js` 恶意脚本。
* **真实诱骗原话 / 界面文案**：

> **【二阶段 Blob 页面伪造司法查询与解压密钥引导文案】**
> * `"SUPERINTENDENCIA DE JUSTICIA — Jurisdiccion Nacional — Red Integrada de Datos Judiciales - RIDJ"`（司法监管局——国家管辖区——综合司法数据网络）
> * `"Consulta de Procesos Judiciales | Numero de Radicado: FGN-2027-206012"`（司法案件查询 | 案卷登记号：FGN-2027-206012）
> * `"Procesando Documentos Oficiales — Iniciando descarga... Verificando integridad de archivos..."`（正在处理官方文件——正在开始下载…正在验证文件完整性…）
> * `"Descarga Completada Exitosamente — Los documentos oficiales han sido procesados correctamente"`（下载成功完成——官方文件已正确处理）
> * `"Para acceder a los documentos protegidos, utilice la siguiente clave de seguridad: 0413"`（要访问受保护的文档，请使用以下安全密钥：0413）
> * `"Importante: Conserve esta clave para acceder a su documentacion oficial. Esta clave es unica y no podra ser recuperada posteriormente."`（重要提示：请保存此密钥以访问您的官方文件。该密钥唯一，此后将无法找回。）

---

### 真实样本静态逆向与代码对抗特征

* **超长随机十六进制 `data-*` 属性与 `<![CDATA[` 脚本混淆**：`<svg>` 根元素头部填充大量 128 字符长十六进制 `data-*` 属性增加静态熵值并干扰结构特征提取，内嵌 PNG 底图后于 `<script><![CDATA[ ... ]]></script>` 中采用索引映射表还原与固定密钥 XOR 解密二阶段 HTML：

```javascript
var _UYsnZEcjXd = "XOtfoNEhKLkK";
function _r() {
    var t = new Array(1842);
    for (var i = 0; i < 1842; i++) {
        t[_QhWaXwrcDk[i]] = _jHsGajSgvC[i];
    }
    return t.join('');
}
function _x(bytes, key) {
    var out = [];
    for (var i = 0; i < bytes.length; i++) {
        out.push(bytes[i] ^ key.charCodeAt(i % key.length));
    }
    return new Uint8Array(out);
}
```

* **点击事件门控的 `Blob` URL 新标签页拉起**：通过 `document.addEventListener("click", ...)` 将动态网页构建严格门控在真实鼠标点击之后，规避无交互沙箱：

```javascript
document.documentElement.style.cursor = "pointer";
document.addEventListener("click", function(e) {
    e.stopPropagation();
    var blob = new Blob([html], {type:"text/html"});
    var url = URL.createObjectURL(blob);
    window.open(url, "_blank");
});
```

* **二阶段内存垃圾填充与加密 ZIP 走私**：解码生成的 HTML 内部包含 `frags_3b02ef03a8480693` 分片 Base64 数组与随机噪声生成器（`generarBasuraAvanzada`），实测还原出的 ZIP（加密标志 `0x9`）内含 `2,463,739` 字节的 `_pdf_ZIP000202630021579999321014552.js`，并通过 `MutationObserver` 强制锁定下载文件名为 `CERT_Oficio_ZIP0020269960004502.zip`：

```javascript
const D = 'CERT_Oficio_ZIP0020269960004502' + "." + EXTENSION_ARCHIVO; // "zip"
...
document.getElementById("key_1ead473ebedb590d").innerText = "0413";
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页分析报告（本案为 MalwareBazaar 在野捕获单包实样本地静态逆向归档）
* **真实下载样本**：
  * MalwareBazaar 在野捕获实样（捕获日期 `2026-04-13`，解包 SVG SHA-256：`837a3d2da109d9889fd481898f042f5d67664b83185d15a01a6f95799c8d3644`；加密归档包 SHA-256：`33f174c4583bc4e3a3636ced083643a094d93eba76c5b3ada669ab512893b4df`）
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/raw_archives/SVG-ClickBlob-Phish_837a3d2da109_837a3d2da109d9889fd481898f042f5d67664b83185d15a01a6f95799c8d3644.zip` 与 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/payloads/SVG-ClickBlob-Phish_837a3d2da109d988.svg`
