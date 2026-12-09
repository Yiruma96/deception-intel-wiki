# [sample] RedLineStealer 订单样品图纸伪装 JS 样本（ORDER SAMPLES & DRAWING.js · 10 语系注释反分词膨胀加载器 · b3e93fda）

* **攻击类型**：其他用户行为诱骗（外贸图纸附件伪装脚本投递与多语种注释反分词混淆 · 初始访问 / 执行 / 防御规避） · 冒充海外买家采购订单样品与图纸附件诱导运行 `.js` 脚本，在首尾注入跨越 10 余种书写体系的随机词条块注释制造极端 UTF-8 膨胀与高分词碎片化，掩护内层通过泰文/老挝文 Unicode 码位偏移编码的大体积二阶段二进制载荷
* **活跃时间与地区**：2026-10-26 首次捕获（MalwareBazaar 归档，标签 `RedLineStealer`） · 面向外贸业务与制造业涉外沟通人员；原始档案未披露具体受害地区、感染数量或涉案金额
* **涉事软件与样本**：
  * **诱饵载体与文件特征**：原档案记录交付文件名 `ORDER SAMPLES & DRAWING.js`（Windows JScript 脚本，磁盘体积 `2,160,808` 字节，约 `2.16 MB`，共 `1,468` 行）；脚本内不含密码输入界面或图形弹窗
  * **恶意家族与归类**：`RedLineStealer-10ScriptSalad-JS`（MalwareBazaar 与原档案归类为信息窃密木马 `RedLineStealer`；本地 `.js` 静态文本未出现明文外部 URL 或家族标识字符串）
  * **SHA-256**：`b3e93fda43d72109f6d17cf6aa0fa6017db1f8ee9c237ec49083385bb0248bf5`
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/RedLineStealer-10ScriptSalad-JS_b3e93fda43d7_b3e93fda43d72109f6d17cf6aa0fa6017db1f8ee9c237ec49083385bb0248bf5.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/RedLineStealer-10ScriptSalad-JS_b3e93fda43d72109.js`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒外贸样品与图纸需求投递 `.js` 附件

* **行为序列与强迫交互**：
  1. 攻击者以外贸业务常见往来场景为掩护，将恶意脚本命名为 `ORDER SAMPLES & DRAWING.js`（订单样品与图纸）进行投递，诱导目标工作人员双击查看。
  2. 双击后由 Windows Script Host（`wscript.exe`）在后台接管执行，全程无任何图纸文档展示或用户交互提示窗口。
* **真实诱骗原话 / 界面文案**：

> **【原文披露之投递文件名】**
> * 原档案记录交付文件名：`"ORDER SAMPLES & DRAWING.js"`（英语，“订单样品与图纸”）

#### 阶段 2：多语系百科词条注释沙拉干扰静态与大模型分析

* **行为序列与强迫交互**：
  1. 样本在文件首尾集中填充 `210` 段 `/* ... */` 多行块注释（累计约 `19,299` 字符），混杂格鲁吉亚文、柏柏尔提非纳文、韩文、高棉文、缅文、泰米尔文、阿姆哈拉文、希伯来文、西里尔文、希腊文、藏文及中文等 10 余种书写体系的非连续词条。
  2. 该注释设计专门拉高文本序列的 UTF-8 字节开销与分词器碎片化率（Token Fertility），用于耗尽端侧文本模型上下文窗口或扰乱静态文本特征分类。
* **真实诱骗原话 / 界面文案**：原文未披露面向受害者的诱导话术（上述多语种文本仅作为脚本注释层混淆噪声存在，不向用户展示）。

#### 阶段 3：泰文/老挝文码位偏移数组解码与窃密边界

* **行为序列与强迫交互**：
  1. 剥离多行注释后，主体代码通过上千行字符串拼接构造超大变量（如 `RyTWLZfHDuhySyYaleJy_A`、`RyTWLZfHDuhySyYaleJy_B`），其字符集中在泰文与老挝文 Unicode 区间（`U+0E00`–`U+0EFF`）。
  2. 解码函数对字符编码减去偏移基数 `3584`（`0x0E00`）并做低字节掩码还原为字节流（首部映射为 `PK` 压缩归档头特征字节），同时夹杂十六进制混淆算术表达式及 `WScript.Quit()` 退出控制；据 MalwareBazaar 情报归类，解包后的二阶段载荷用于部署 `RedLineStealer` 窃取浏览器凭据与数字钱包数据（静默文本内未暴露明文外联地址）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **头部多语系注释噪声与解码结构锚点（核验自实样 `b3e93fda...js`，2,160,808 字节）**：

```javascript
/* თეატრი ⵜⴰⵎⴰⵣⵉⵔⵜ ⵜⴰⴼⵓⴽⵜ 역사 ខ្សែស្រឡាយ လူမှုဗေဒ கொள்கலன் ሄክሳዴሲማል תבנית კულტურა Ссылка Физика ... */
/* Μαγεία እውቀት འཛུགས་སྐྲུན Библиотека အပြိုင် 人生 ချိတ်ပေါက် နည်းပညာ ፍሎት ⵜⴰⵡⵓⵔⵉ Զանգված ... */
var RyTWLZfHDuhySyYaleJy_A="";
var RyTWLZfHDuhySyYaleJy_B="";
// 后续通过 charCodeAt(...) - 3584 与低字节掩码将 U+0E00..U+0EFF 区间字符还原为二进制载荷字节数组
```

* **静态对抗架构与防御缓解**：
  * **架构原理（执行 / 防御规避）**：结合“跨 10 语系低频 Unicode 词条注释膨胀”与“Unicode 码位偏移隐藏内嵌二进制载荷”双重策略，同时对抗基于内容窗口的语言模型检测及传统明文特征匹配。
  * **防御缓解措施**：网关与终端限制外源 `.js` 附件直接关联 `wscript.exe` 执行；检测引擎在解析前必须强制剥离多行/单行注释并统计跨语系混排异常度，重点识别将泰文/老挝文等非拉丁字母区间作为字节映射表的大体积拼接脚本。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地实样 `RedLineStealer-10ScriptSalad-JS_b3e93fda43d72109.js` 静态逆向核验整理）
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/b3e93fda43d72109f6d17cf6aa0fa6017db1f8ee9c237ec49083385bb0248bf5/](https://bazaar.abuse.ch/sample/b3e93fda43d72109f6d17cf6aa0fa6017db1f8ee9c237ec49083385bb0248bf5/)
  * **SHA-256**：`b3e93fda43d72109f6d17cf6aa0fa6017db1f8ee9c237ec49083385bb0248bf5`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/RedLineStealer-10ScriptSalad-JS_b3e93fda43d7_b3e93fda43d72109f6d17cf6aa0fa6017db1f8ee9c237ec49083385bb0248bf5.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/RedLineStealer-10ScriptSalad-JS_b3e93fda43d72109.js`
  * **本地历史归档路径**：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\b3e93fda43d72109\b3e93fda43d72109f6d17cf6aa0fa6017db1f8ee9c237ec49083385bb0248bf5.js`；`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\b3e93fda43d72109f6d17cf6aa0fa6017db1f8ee9c237ec49083385bb0248bf5.zip`
