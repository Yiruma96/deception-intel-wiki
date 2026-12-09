# [sample] Windows_202612_AsyncRAT_ColombianCourt_KLINES_JS_To_VBS_ab823147（2026-12 哥伦比亚法院传票主题 JS：1.48 MB KLINES 噪声填充与跨脚本引擎静默释放实样）

* **攻击类型**：其他用户行为诱骗（司法传票主题脚本投递与跨引擎静默释放 · Execution / Defense Evasion） · 以哥伦比亚法院传票案号命名 `.js` 诱导双击触发，利用约 `1.48 MB` 合成 VBScript 噪声数组掩护尾部投放逻辑，在临时目录写入 `.vbs` 并以静默无窗参数接力执行
* **活跃时间与地区**：2026-12-03 首次捕获（MalwareBazaar 归档） · 诱饵命名面向哥伦比亚西班牙语司法场景；具体受害规模、感染数量与涉案金额未在原档案中披露
* **涉事软件与样本**：
  * **诱饵载体与文件特征**：原始交付文件名 `Citación de Despacho – RAD 73001119014920258613218 – Actuación.js`（Windows JScript 明文脚本，实测体积 `1,484,001` 字节约 `1.48 MB`，共 `38,247` 行，无数字签名；原旧档案标签曾误记为 `148MB`，实测为 `1.48 MB`）
  * **恶意家族与归类**：情报归档标签 `AsyncRAT, js`（`AsyncRAT-JS2VBS-CourtLure`）；无权限弹窗或网页密码输入界面（原旧档案历史索引曾关联不相关 APT 页面，本地字节与公开样本池均无该归属依据）
  * **运行期落盘与代码特征**：释放目标 `%TEMP%\WindowsKX.vbs`；外层由超大数组 `KLINES`（含数万行合成 `Dim`/`Const` 变量与英文注释噪声）构成；尾部通过拆分 COM 对象字符串写入临时 `.vbs` 并以 `wscript.exe //b //nologo` 静默启动；无明文 URL
  * **SHA-256**：`ab82314758c26b54895f3749b90b676c568e5d816846c7f02cec19c74b7e4992`（加密归档 ZIP SHA-256：`4635add0f5027238d50d0d058d7313cdd1852d286f6f8bc6690430d62bdbaeb4`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/AsyncRAT-JS2VBS-CourtLure_ab82314758c2_ab82314758c26b54895f3749b90b676c568e5d816846c7f02cec19c74b7e4992.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/AsyncRAT-JS2VBS-CourtLure_ab82314758c26b54.js`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：哥伦比亚法院传票命名恐吓投递

* **行为序列与强迫交互**：
  1. 依据 MalwareBazaar 情报归档，攻击者以包含精确司法案号（`RAD 73001119014920258613218`）的西班牙语法院传票名称封装 `.js` 脚本，利用法律威慑迫使收件人双击查看。
  2. 本地脚本文件本身为纯文本 JScript 投放器，不包含任何弹窗提示、法院正文文本或网页登录框。
* **真实诱骗原话 / 界面文案**：原文未披露投递邮件正文或对话诱骗话术，诱骗文案仅见于情报归档记录的原始交付文件名。

> **【伪装投递文件名（情报归档元数据）】**
> * `"Citación de Despacho – RAD 73001119014920258613218 – Actuación.js"`（西班牙语：“法院办公室传票通知 – 案号 RAD 73001119014920258613218 – 司法程序文书 .js”）

#### 阶段 2：`KLINES` 巨型噪声数组拼接与跨引擎写盘释放

* **行为序列与强迫交互**：
  1. 受害者双击运行 `.js` 后，`wscript.exe` 首先加载超过 `3.8 万` 行的 `KLINES` 字符串数组，其中主体填充以 `Dim g*`、`Dim zx*`、`Const kz*` 及短词注释构成的无副作用 VBScript 噪声代码，将真正投递逻辑推移至文件最末 5 行。
  2. 进入尾部执行段后，脚本以字符串拼接方式绕过关键字检测并初始化文件系统与 Shell 对象，向 `%TEMP%\WindowsKX.vbs` 写入拼接后的 `KLINES` 内容（内置最多 `15` 次写入重试）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：静默二次派生 `wscript.exe` 与远控边界

* **行为序列与强迫交互**：
  1. 写入完成后，外层 JScript 通过静默参数（`//b //nologo`）与隐藏窗口标志启动 `wscript.exe` 执行 `%TEMP%\WindowsKX.vbs`，完成从 JScript 到 VBScript 的跨脚本引擎接力。
  2. 静态分析边界说明：外层 `.js` 尾部释放链已通过本地字节实证，但 `KLINES` 主体及归档情报所指 `AsyncRAT` 下游远控行为在当前可见切片中未暴露明文 C2 URL 或远控代码，需结合完整解码链进一步确认。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **`KLINES` 合成 VBScript 噪声填充特征（核验自本地实样 `ab823147...js` 头部锚点）**：
  * 文件前部连续数万行全部为无副作用 VBScript 变量声明与随机英文研发词表注释，以此淹没文件末尾仅占数行的真正文件释放与执行语句（仅展示非功能性噪声头部锚点）：
```javascript
var KLINES = [
"",
"' axis rule hook debug table range 755",
"Dim g3 : g3 = \"branch mode 294\"",
"Dim zx4 : zx4 = Array(10, 33, 17)",
"Const kz11 = 687"
// ... 累计约 3.8 万行合成噪声，尾部接续向 %TEMP%\WindowsKX.vbs 写盘并静默调用 wscript.exe 执行
```
* **架构原理与防御缓解措施**：
  * **架构原理（Execution / Defense Evasion）**：通过 `1.48 MB` 合成低熵噪声数组规避静态截断扫描与熵值异常检测，并利用“JScript 写盘临时 `.vbs` + 无标牌批处理静默参数二次拉起 `wscript.exe`”割裂单一脚本引擎的分析上下文。
  * **防御缓解措施**：静态扫描引擎必须执行全文件尾部与去噪解析，直接识别跨语言脚本数组中嵌有大量 `Dim`/`Const` 并伴随写盘与隐藏启动参数的结构；终端防护应对 `wscript.exe` 向 `%TEMP%` 写入 `.vbs` 并再次派生 `wscript.exe //b` 的递归自启动链实施阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案基于原有样本档案及本地实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/ab82314758c26b54895f3749b90b676c568e5d816846c7f02cec19c74b7e4992/](https://bazaar.abuse.ch/sample/ab82314758c26b54895f3749b90b676c568e5d816846c7f02cec19c74b7e4992/)
  * **SHA-256**：`ab82314758c26b54895f3749b90b676c568e5d816846c7f02cec19c74b7e4992`（加密归档 ZIP SHA-256：`4635add0f5027238d50d0d058d7313cdd1852d286f6f8bc6690430d62bdbaeb4`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/AsyncRAT-JS2VBS-CourtLure_ab82314758c2_ab82314758c26b54895f3749b90b676c568e5d816846c7f02cec19c74b7e4992.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/AsyncRAT-JS2VBS-CourtLure_ab82314758c26b54.js`
  * **关联本地历史归档路径**：[ab82314758c26b54895f3749b90b676c568e5d816846c7f02cec19c74b7e4992.js](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/ab82314758c26b54/ab82314758c26b54895f3749b90b676c568e5d816846c7f02cec19c74b7e4992.js)；[ab82314758c26b54895f3749b90b676c568e5d816846c7f02cec19c74b7e4992.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/ab82314758c26b54895f3749b90b676c568e5d816846c7f02cec19c74b7e4992.zip)
