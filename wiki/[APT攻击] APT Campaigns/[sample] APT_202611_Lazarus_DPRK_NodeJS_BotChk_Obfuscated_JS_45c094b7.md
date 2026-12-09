# [sample] APT 2026-11 朝鲜 Lazarus 组织 Node.js 定向渗透模块 botchk.js（字符串数组移位混淆实样）

* **攻击类型**：APT 国家级供应链/定向渗透（假招聘面试代码仓库投毒 · 高度混淆跨平台 Node.js 恶意模块）
* **活跃时间与地区**：2026-11-17（首次捕获，`live_malwarebazaar`） · Cross-Platform（通吃 Windows / macOS / Linux 开发者工作站） · 原旧档案未披露具体感染规模与涉案金额
* **涉事软件与样本**：伪装为正常项目辅助检测脚本 `botchk.js`（`49,855` 字节，挂载父事件 `[[[APT] Lazarus Operation Dream Job LinkedIn假猎头带毒编程测试攻击]]`）；恶意家族 `Lazarus-ContagiousInterview-JS`（情报标签：`apt, DPRK, js, Lazarus`）；静态未还原明文 C2 URL（`urls` 为空）；SHA-256 `45c094b760d91635e58bd5e73baa9ca21ba081f97492dca1e066627fadde2590`；样本总库路径 `样本总库_All_Samples/05_APT与其他_APT_and_Other/Cross-Platform/malicious_samples/raw_archives/Lazarus-ContagiousInterview-JS_45c094b760d9_45c094b760d91635e58bd5e73baa9ca21ba081f97492dca1e066627fadde2590.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Cross-Platform/malicious_samples/payloads/Lazarus-ContagiousInterview-JS_45c094b760d91635.js`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高薪招聘测试项目诱导开发者本地运行（上游入口背景）

* **行为序列与强迫交互**：
  1. 依据关联情报标签与父事件，攻击者常以 Web3 / AI 远程职位面试为诱饵，向目标开发者发送包含恶意模块的测试代码仓库（如 GitHub / Bitbucket 项目）。
  2. `botchk.js` 本身为面向后台运行的 Node.js 模块，不含面向终端用户的界面或诱骗文案。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：本地启动脚本激活高度混淆 Node.js 骨架

* **行为序列与强迫交互**：
  1. 受害者本地执行项目依赖安装或测试命令（如 `npm install` / `node botchk.js`）后，脚本以 `'use strict'` 严格模式启动。
  2. 脚本首先进入 `javascript-obfuscator` 生成的字符串数组移位自校验环，动态还原内部索引表。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：网络与文件能力调用及后续窃密边界

* **行为序列与强迫交互**：
  1. 静态核验可见脚本引入 Node.js 原生 `https`、`http`、`fs` 模块以及 `process` 运行时接口，并在 `main()` 执行失败时通过 `process.exit(1)` 退出，具备完整的跨平台文件读写与网络通信骨架。
  2. 静态分析边界说明：受高强度字符串移位混淆所限，C2 地址、下载落盘路径及具体窃密逻辑尚未在静态层完全还原（情报侧将其关联至 `.env` 与浏览器钱包窃密链，但仅凭静态字节尚不能直接证实具体外联目标）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **基础文件指标**：纯文本 Node.js 脚本（`printable_ratio = 1.0`），大小 `49,855` 字节，SHA-256 与归档记录一致。
* **混淆与模块骨架实证**：
  * 脚本头部包含 `'use strict'` 声明及典型 `javascript-obfuscator` 字符串数组移位自校验循环结构（`const _0x140e2c=_0x1515; while(!![]){... shift()/push()}`）。
  * 静态骨架可见 `https`、`http`、`fs` 模块引用与 `main()` 异常退出处理 `process.exit(1)`；由于未做动态运行解密，提取出的明文 `urls` 与 UI 密码命中均为空。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无新增外部网页 URL（原档案归档来源为 `live_malwarebazaar`，关联事件页：`[[[APT] Lazarus Operation Dream Job LinkedIn假猎头带毒编程测试攻击]]`）。
* **真实下载样本**：
  * 完整 SHA-256：`45c094b760d91635e58bd5e73baa9ca21ba081f97492dca1e066627fadde2590`
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Cross-Platform/malicious_samples/raw_archives/Lazarus-ContagiousInterview-JS_45c094b760d9_45c094b760d91635e58bd5e73baa9ca21ba081f97492dca1e066627fadde2590.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Cross-Platform/malicious_samples/payloads/Lazarus-ContagiousInterview-JS_45c094b760d91635.js`
  * 本地维基归档实样路径：`诱骗类调研wiki/corpus/samples/unpacked/45c094b760d91635/45c094b760d91635e58bd5e73baa9ca21ba081f97492dca1e066627fadde2590.js`
