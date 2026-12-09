# [sample] APT 2026-07 朝鲜 Lazarus 组织三阶段 Node.js 脱离启动器 stage3_load.js（detached 后台进程派生实样）

* **攻击类型**：APT 国家级定向攻击（假招聘面试代码仓库投毒 · Node.js 混淆三阶段脱离终端后台启动器）
* **活跃时间与地区**：2026-07-15（首次捕获，`live_malwarebazaar`） · Cross-Platform（跨平台开发者工作站） · 原旧档案未披露具体感染规模与涉案金额
* **涉事软件与样本**：伪装载体为开发者面试测试项目（挂载父事件 `[[[APT] Lazarus Operation Dream Job LinkedIn假猎头带毒编程测试攻击]]`）；恶意家族 `Lazarus-Stage3-NodeJS`（情报标签：`ContagiousInterview, DPRK, javascript, js, Lazarus, Loader`）；原始文件名 `stage3_load.js`（`9,809` 字节）；静态未还原明文 C2 URL（受字符串加密遮蔽）；SHA-256 `683a1607808f49446191d775d181ec9cccd1d629fba76e4d416fa54d1cf42630`；样本总库路径 `样本总库_All_Samples/05_APT与其他_APT_and_Other/Cross-Platform/malicious_samples/raw_archives/Lazarus-Stage3-NodeJS_683a1607808f_683a1607808f49446191d775d181ec9cccd1d629fba76e4d416fa54d1cf42630.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Cross-Platform/malicious_samples/payloads/Lazarus-Stage3-NodeJS_683a1607808f4944.js`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：求职面试运行测试代码仓库触发前端阶段（上游入口背景）

* **行为序列与强迫交互**：
  1. 开发者在求职面试场景中运行带毒项目代码仓库，经一/二阶段脚本（如同日捕获的 `stage2_payload.js`，SHA-256 `a3f413338c28c464f0c2b2369f1bc1b203261fae68c808b73c2df782dc4b1c27`）拉起 `stage3_load.js`。
  2. 本样本本体为后台进程派生启动器，自身不包含任何用户界面或社工诱骗文案。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：脱离终端的无痕后台进程派生与静默容错

* **行为序列与强迫交互**：
  1. `stage3_load.js`（`9,809` 字节）解包内置字符串表并执行后台载荷拉起流程。
  2. 脚本调用 Node.js `child_process.spawn` 时显式传入 `detached: true`（混淆写法为 `{'detached':!0x0}`）及 `stdio` 丢弃配置，随后调用 `.unref()` 使子进程完全脱离父开发终端并静默吞掉异常（`catch(D){}`）。
  3. 即使开发者关闭面试测试终端窗口，派生出的后台子进程仍可在系统后台持续运行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：后续窃密载荷驻留边界

* **行为序列与强迫交互**：
  1. 依据归档情报关联，该启动链用于部署后续窃密载荷（如 InvisibleFerret / Python 后门）以窃取源码与加密钱包。
  2. 静态分析边界说明：本样本内嵌的字符串池采用自定义 Base64 轮转混淆，远端下载 URL 与下一阶段具体载荷内容在未动态执行前不可直接静态还原，本地静态验证止步于后台脱离派生机制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **基础文件与结构指标**：纯文本 JavaScript 脚本（`printable_ratio = 1.0`），大小 `9,809` 字节，文件头魔数 `0x636f6e73`。
* **定制字符串表与后台持久化调用特征**：
  * 文件头部包含由 6–10 字符短串组成的自定义 Base64 轮转字符串池（如 `ai=['zMLUAxnO','EfvoB3u',...]`、`DcbMywLS`）。
  * 文件尾部显式存在 `child_process` 派生调用，携带 `{'detached':!0x0}` 与 `stdio` 选项并配合 `.unref()` 及空异常处理 `catch(D){}`，确保测试脚本退出后后台子进程不被终端会话回收。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无新增外部网页 URL（原档案归档来源为 `live_malwarebazaar`，关联事件页：`[[[APT] Lazarus Operation Dream Job LinkedIn假猎头带毒编程测试攻击]]`）。
* **真实下载样本**：
  * 完整 SHA-256：`683a1607808f49446191d775d181ec9cccd1d629fba76e4d416fa54d1cf42630`
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Cross-Platform/malicious_samples/raw_archives/Lazarus-Stage3-NodeJS_683a1607808f_683a1607808f49446191d775d181ec9cccd1d629fba76e4d416fa54d1cf42630.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Cross-Platform/malicious_samples/payloads/Lazarus-Stage3-NodeJS_683a1607808f4944.js`
  * 本地维基归档实样路径：`诱骗类调研wiki/corpus/samples/unpacked/683a1607808f4944/683a1607808f49446191d775d181ec9cccd1d629fba76e4d416fa54d1cf42630.js`
