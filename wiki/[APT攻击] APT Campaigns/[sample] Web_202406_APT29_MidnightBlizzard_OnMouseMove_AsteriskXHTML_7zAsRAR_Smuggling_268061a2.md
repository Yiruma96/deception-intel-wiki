# [sample] APT29 Midnight Blizzard 星号白字 XHTML 走私与 1px 信标回传实样（268061a2）

* **攻击类型**：APT 定向鱼叉与 Web HTML 走私 · 星号白字隐藏编码载荷、`onmousemove` 交互门控、Windows 平台围栏校验、7-Zip 伪装 RAR 离线走私下载及 1px 信标回传
* **活跃时间与地区**：2024-06-11（MalwareBazaar 捕获） · 俄罗斯对外情报局（SVR）`APT29`（Midnight Blizzard / Cozy Bear）面向外交与政企目标定向投递 · 原文未披露具体发案数与感染量
* **涉事软件与样本**：
  * **原始样本形态**：`d5e1609876a258d6a1a9a4336bf0b3cc.html`（`4,024` 字节 XHTML） · 恶意家族：`APT29-HTMLSmuggling`
  * **离线合成诱饵归档（报告解码记录）**：`06.06.2024.rar`（内层 Base64 解码首 6 字节 `37 7A BC AF 27 1C`，系 7-Zip 归档伪装 `.rar` 扩展名）
  * **1px 跟踪信标端点**：`hxxp://194[.]180[.]191[.]15/ods/j02/j02`（本地实样尾部编码区还原）/ `hxxp://194[.]180[.]191[.]15/ods[.]06[.]06`（原归档记录）
  * **SHA-256**：`268061a244d56a5347ae66364f6a1cf6ab5654d19086fae6d5607b95d8fc793c`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/raw_archives/APT29-HTMLSmuggling_268061a244d5_268061a244d56a5347ae66364f6a1cf6ab5654d19086fae6d5607b95d8fc793c.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/payloads/APT29-HTMLSmuggling_268061a244d56a53.html`（关联档案库：[268061a244d56a5347ae66364f6a1cf6ab5654d19086fae6d5607b95d8fc793c.html](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/268061a244d56a53/268061a244d56a5347ae66364f6a1cf6ab5654d19086fae6d5607b95d8fc793c.html)）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：鱼叉邮件引导打开白字星号混淆 XHTML 页面

* **行为序列与强迫交互**：
  1. 攻击者通过外交或政企主题鱼叉邮件投递或引导受害者打开 4,024 字节的 XHTML 页面 `d5e1609876a258d6a1a9a4336bf0b3cc.html`。
  2. 页面正文将待解码的 Base64 载荷以白色字体（`style="color:#fff"`）隐藏于网页中，并在字符间逐字符插入星号 `*` 进行混淆；在无人工鼠标交互的自动化沙箱环境中，页面视觉上完全空白且不触发解码。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段鱼叉邮件具体诱导话术（网页视觉呈白字隐藏状态，无可见文字）。

#### 阶段 2：鼠标移动人类交互门控与 Windows 平台围栏校验

* **行为序列与强迫交互**：
  1. 当真实受害者在浏览器中移动鼠标触发页面 `onmousemove` 事件时，内嵌脚本清除星号并解码执行 Base64 隐藏载荷。
  2. 解码后的二阶段脚本首先校验浏览器 `navigator['platform']` 属性，仅放行 `Win32`、`Win64`、`Windows` 或 `WinCE` 环境，若非 Windows 平台则直接调用 `die()` 中止投递。
* **真实诱骗原话 / 界面文案**：本阶段后台静默校验，无面向用户的提示文案。

#### 阶段 3：浏览器端离线走私下载日期归档并回传 1px 上线信标

* **行为序列与强迫交互**：
  1. 通过平台校验后，脚本利用 `data:application/x-rar-compressed;base64,...` 在浏览器本地离线合成并自动触发下载日期命名压缩包 `06.06.2024.rar`（内层载荷头部魔数 `37 7A BC AF 27 1C` 实为 7-Zip 格式伪装 `.rar` 后缀）。
  2. 同时在页面末尾动态创建 `1px×1px` 隐形 `<img>` 像素信标访问远端服务端 `194[.]180[.]191[.]15`，向攻击者精确回报载荷已在真实 Windows 浏览器落地，诱使目标用户进一步解压并执行内部载荷。
* **真实诱骗原话 / 界面文案**：

> **【下载诱饵文件名伪装】**
> * `06.06.2024.rar`（借日期归档文件名诱导目标解压查阅）

---

### 真实样本静态逆向与代码对抗特征

* **4 KB XHTML 走私结构与反分析机制（实样 `268061a2...html`，4,024 字节）**：
  * **隐蔽存储与交互门控**：载荷正文使用白色字体 `color:#fff` 配合逐字符 `*` 插入混淆，绑定 `onmousemove` 事件作为人工交互门控，通过去除星号并解码 Base64 还原运行逻辑。
  * **平台围栏与离线归档走私**：解码区执行 `navigator['platform']` 白名单判断（`Win32`/`Win64`/`Windows`/`WinCE`），构造 `data:application/x-rar-compressed;base64` 数据链接触发下载 `06.06.2024.rar`（`N3q8rycc` 对应 7-Zip 头），并在尾部注入 `1px×1px` `<img>` 请求 `hxxp://194[.]180[.]191[.]15/ods/j02/j02` 上报回执。
  * **分析边界说明**：本地归档仅含 4,024 字节 XHTML 页面本身，未单独留存走私合成的压缩包内层二进制文件（如 LNK/DLL 侧载载荷），该部分仅据编码特征识别归档格式。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇依据原样本归档记录及本地实样静态核验整理，关联母页 `wiki/[APT攻击] APT Campaigns/[APT] APT29（Midnight Blizzard）假欧洲外交酒会邀请与WineLoader侧载.md`）
* **真实下载样本**：
  * 来源：MalwareBazaar（首次捕获：`2024-06-11`） · SHA-256：`268061a244d56a5347ae66364f6a1cf6ab5654d19086fae6d5607b95d8fc793c`
  * 本地样本总库原始归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/raw_archives/APT29-HTMLSmuggling_268061a244d5_268061a244d56a5347ae66364f6a1cf6ab5654d19086fae6d5607b95d8fc793c.zip`
  * 本地样本总库解包实样：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/payloads/APT29-HTMLSmuggling_268061a244d56a53.html`
  * 本地档案库路径：[268061a244d56a5347ae66364f6a1cf6ab5654d19086fae6d5607b95d8fc793c.html](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/268061a244d56a53/268061a244d56a5347ae66364f6a1cf6ab5654d19086fae6d5607b95d8fc793c.html)（原始加密归档：[268061a244d56a5347ae66364f6a1cf6ab5654d19086fae6d5607b95d8fc793c.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/268061a244d56a5347ae66364f6a1cf6ab5654d19086fae6d5607b95d8fc793c.zip)）
