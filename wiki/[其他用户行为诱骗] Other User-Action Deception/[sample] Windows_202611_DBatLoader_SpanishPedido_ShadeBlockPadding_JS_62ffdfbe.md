# [sample] Windows_202611_DBatLoader_SpanishPedido_ShadeBlockPadding_JS_62ffdfbe（2026-11-16 DBatLoader/ModiLoader 西语订单诱饵与 UTF-8 渐变方块注释膨胀 JScript 实样）

* **攻击类型**：其他用户行为诱骗 · 外贸订单附件诱导、UTF-8 渐变方块视觉填充与重度混淆 JScript 投递（Initial Access / Execution / Defense Evasion）
* **活跃时间与地区**：2026-11-16 首次捕获（MalwareBazaar 归档） · 面向西班牙语外贸订单业务场景；具体受害人数与涉案金额未披露
* **涉事软件与样本**：
  * **样本文件名与形态**：原档案/MalwareBazaar 原始交付文件名 `Pedido - A26 - 0200030334 .JS`（`.JS` 扩展名前插入空格；本地落盘文件以哈希命名，明文 JScript，体积 `3,718,993` 字节 / `2,397` 行）
  * **恶意家族与投递关联**：情报归属 `DBatLoader`（又名 `ModiLoader` / `NatsoLoader`；原档案标注下游用于投递 `FormBook` / `Remcos` / `AgentTesla`）
  * **SHA-256**：`62ffdfbe43579a97a52d713e232784870f5638ee32a0f71d1fb8e55404cd1951`（原始归档 ZIP SHA-256：`fce67670b84e20edea870977b23d07f692391541fe577a9fb4d950a8fa0160cf`，体积 `1,191,417` 字节）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/DBatLoader-ModiLoader-JS_62ffdfbe4357_62ffdfbe43579a97a52d713e232784870f5638ee32a0f71d1fb8e55404cd1951.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/DBatLoader-ModiLoader-JS_62ffdfbe43579a97.js`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：西语外贸订单附件命名伪装与投递

* **行为序列与强迫交互**：
  1. 据原档案及 MalwareBazaar 元数据记录，攻击者以外贸订单号命名脚本并在 `.JS` 扩展名前插入空格（`Pedido - A26 - 0200030334 .JS`），投递给西班牙语商贸目标，诱导业务人员双击查看订单详情。
  2. 本地实样为无界面纯后台 JScript，不含网页登录框、假密码弹窗或系统提示框。
* **真实诱骗原话 / 界面文案**：

> **【伪装投递文件名（原档案元数据记录）】**
> * `"Pedido - A26 - 0200030334 .JS"`（西班牙语：“订单 - A26 - 0200030334 .JS”，扩展名前嵌入多余空格以弱化脚本特征）

#### 阶段 2：UTF-8 渐变方块头部填充与超长 Unicode 串膨胀规避

* **行为序列与强迫交互**：
  1. 脚本第 1–8 行嵌入多字节 UTF-8 渐变阴影方块注释（`/* ░▒▓█▓▒░... */`）与 Emoji 标语，制造视觉干扰并拉高静态扫描解析成本。
  2. 正文通过超大 Unicode 混淆字符串数组（第 860 行达 `2,144,771` 字符）与海量 `\u263D` 填充串（第 1537 行达 `1,366,281` 字符）将载荷整体膨胀至 `3.72 MB`，稀释关键字密度与常规检测权重。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：`wscript.exe` 解析混淆执行流与静态分析边界

* **行为序列与强迫交互**：
  1. 用户双击触发后，`wscript.exe` 跳过注释块执行内嵌十六进制算术索引解码逻辑，并实例化 `ActiveXObject` 推进后续载荷释放。
  2. 静态分析边界说明：本地明文字节可确证重度标识符替换、Unicode 填充与 COM 对象调用，但未直接暴露明文下载 URL 或 C2 地址；`DBatLoader` 家族归属及二阶段 `FormBook`/`AgentTesla` 投递链依据原档案情报记录。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **方块注释填充与混淆标识结构（提取自本地实样 `62ffdfbe...js`，仅列非可运行脱敏骨架）**：
```javascript
// =========================================
/* ░▒▓█▓▒░▒▓█▓▒░... (UTF-8 渐变方块注释与 Emoji 标语块，第 1–8 行) */
// =========================================
// 标识符前缀混淆 + 十六进制算术常量解码调用（第 10–2397 行）
var CBETIGBQIWEYOMNS0000D7 = CBETIGBQIWEYOMNS000196;
// 第 860 行 (2,144,771 B): Unicode 变音符词表数组 ['CBETIGBQIWEYOMNSlimpet...', ...]
// 第 1524 行: new ActiveXObject(CBETIGBQIWEYOMNS000171)
// 第 1537 行 (1,366,281 B): 大量 '\u263D' 字符填充串
// 第 2387–2395 行: CBETIGBQIWEYOMNS0000D7(0x3*0xa22+0x1f5f+-0x1*0x3cab) 与 'CBETIGBQIWEYOMNSsunflowerΔΖΘ...'
```
* **对抗架构与防御缓解**：
  * **架构原理**：联合多字节非 ASCII 注释块、超长 Unicode 变音符词表与算术索引混淆，规避基于固定字节长度上限和浅层关键字匹配的静态检测。
  * **防御缓解措施**：网关与终端限制非签名 `.js` 脚本默认由 `wscript.exe` 打开；静态解析前执行注释剥离、Unicode 填充归一与常量算术折叠，监控 `wscript.exe` 异常创建 COM 对象及派生后台进程。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案依据原样本档案记录及本地归档实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/62ffdfbe43579a97a52d713e232784870f5638ee32a0f71d1fb8e55404cd1951/](https://bazaar.abuse.ch/sample/62ffdfbe43579a97a52d713e232784870f5638ee32a0f71d1fb8e55404cd1951/)（来源池：`live_malwarebazaar` · 原始交付名 `Pedido - A26 - 0200030334 .JS` · 归档 ZIP SHA-256：`fce67670b84e20edea870977b23d07f692391541fe577a9fb4d950a8fa0160cf`）
  * **SHA-256**：`62ffdfbe43579a97a52d713e232784870f5638ee32a0f71d1fb8e55404cd1951`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/DBatLoader-ModiLoader-JS_62ffdfbe4357_62ffdfbe43579a97a52d713e232784870f5638ee32a0f71d1fb8e55404cd1951.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/DBatLoader-ModiLoader-JS_62ffdfbe43579a97.js`
  * **本地历史归档路径**：[62ffdfbe43579a97a52d713e232784870f5638ee32a0f71d1fb8e55404cd1951.js](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/62ffdfbe43579a97/62ffdfbe43579a97a52d713e232784870f5638ee32a0f71d1fb8e55404cd1951.js)
