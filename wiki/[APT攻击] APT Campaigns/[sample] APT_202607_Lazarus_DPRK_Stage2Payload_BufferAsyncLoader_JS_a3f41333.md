# [sample] APT 2026-07 朝鲜 Lazarus 组织二阶段 Node.js 异步加载器 stage2_payload.js（精准衔接 stage3_load.js 的多阶段链实样）

* **攻击类型**：APT 国家级定向攻击（假招聘面试代码仓库投毒 · 混淆 Node.js 二阶段异步内存加载器）
* **活跃时间与地区**：2026-07-15（首次捕获，`live_malwarebazaar`） · Cross-Platform（跨平台开发者工作站） · 原旧档案未披露具体感染规模与涉案金额
* **涉事软件与样本**：伪装载体为开发者面试测试项目（挂载父事件 `[[[APT] Lazarus Operation Dream Job LinkedIn假猎头带毒编程测试攻击]]`）；恶意家族 `Lazarus-Stage2-NodeJS`（情报标签：`ContagiousInterview, DPRK, javascript, js, Lazarus, Loader`）；原始文件名 `stage2_payload.js`（`3,521` 字节）；静态未提取到明文 C2 URL（`urls` 为空）；SHA-256 `a3f413338c28c464f0c2b2369f1bc1b203261fae68c808b73c2df782dc4b1c27`；样本总库路径 `样本总库_All_Samples/05_APT与其他_APT_and_Other/Cross-Platform/malicious_samples/raw_archives/Lazarus-Stage2-NodeJS_a3f413338c28_a3f413338c28c464f0c2b2369f1bc1b203261fae68c808b73c2df782dc4b1c27.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Cross-Platform/malicious_samples/payloads/Lazarus-Stage2-NodeJS_a3f413338c28c464.js`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假招聘面试仓库诱导本地执行（上游入口背景）

* **行为序列与强迫交互**：
  1. 依据关联父事件情报，攻击者以假招聘编程测试为诱饵，诱导开发者克隆并运行测试项目仓库。
  2. 本样本 `stage2_payload.js` 本身不包含网页、弹窗或社会工程学界面文案，上游诱饵位于关联招聘工程入口而非该载荷字节内部。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：Node.js 二阶段混淆加载器触发与内存解码

* **行为序列与强迫交互**：
  1. 项目入口钩子在本地 Node.js 环境中拉起 `stage2_payload.js`（`3,521` 字节）。
  2. 脚本采用 `javascript-obfuscator` 旋转字符串数组与 `parseInt` 校验混淆逻辑，利用 Node.js 原生 `Buffer` 与 `async/await` 异步机制解码下一阶段载荷，并通过 `child_process`（传参 `['-e', k]`）及 `eval(k)` 实现内存内执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：衔接三阶段后台持久化与后续窃密（关联链与静态边界）

* **行为序列与强迫交互**：
  1. 该样本与同日捕获的 `stage3_load.js`（SHA-256 `683a1607808f49446191d775d181ec9cccd1d629fba76e4d416fa54d1cf42630`）共同归档于同一多阶段投递链，在后继阶段派生 `detached: true` 后台进程驻留并窃取 `.env`、浏览器凭据与 Web3 助记词。
  2. 静态分析边界说明：本样本的字符串表在静态层面未完全解码且未做动态运行，因此具体远程地址与后继载荷内容未能从本文件字节中直接还原。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **基础文件与容器指标**：纯文本 JavaScript 脚本（`printable_ratio = 1.0`），大小 `3,521` 字节，文件头魔数 `0x2866756e`，落盘 SHA-256 与归档一致。
* **混淆与内存执行结构**：
  * 文件头部呈现典型 `javascript-obfuscator` 特征（字符串数组轮转与 `parseInt` 自校验）。
  * 文件尾部可见 `Buffer` 编解码、`stdio` 配置以及通过 `child_process` 结合 `['-e', k]` 与 `eval(k)` 在内存加载执行的调用骨架；静态明文 URL 数组为空，Lazarus / DPRK 归因与多阶段协同依据外部情报标签及关联父档案确认。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无新增外部网页 URL（原档案归档来源为 `live_malwarebazaar`，关联事件页：`[[[APT] Lazarus Operation Dream Job LinkedIn假猎头带毒编程测试攻击]]`）。
* **真实下载样本**：
  * 完整 SHA-256：`a3f413338c28c464f0c2b2369f1bc1b203261fae68c808b73c2df782dc4b1c27`
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Cross-Platform/malicious_samples/raw_archives/Lazarus-Stage2-NodeJS_a3f413338c28_a3f413338c28c464f0c2b2369f1bc1b203261fae68c808b73c2df782dc4b1c27.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Cross-Platform/malicious_samples/payloads/Lazarus-Stage2-NodeJS_a3f413338c28c464.js`
  * 本地维基归档实样路径：`诱骗类调研wiki/corpus/samples/unpacked/a3f413338c28c464/a3f413338c28c464f0c2b2369f1bc1b203261fae68c808b73c2df782dc4b1c27.js`
