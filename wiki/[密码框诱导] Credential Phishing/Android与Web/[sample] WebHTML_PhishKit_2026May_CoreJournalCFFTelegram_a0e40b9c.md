# [sample] 控制流平坦化 HTML 载荷 Core_Journal_Office_2028.html 静态逆向与样本分析（a0e40b9c）

* **攻击类型**：Web 端高混淆 HTML 附件诱骗与动态载荷分发（控制流平坦化 `switch-case` 状态机 · 数值数组 XOR 动态解码 · 窗口移出屏幕对抗分析 · 静态空白 DOM 规避检测）
* **活跃时间与地区**：2026 年 5 月 8 日捕获（MalwareBazaar 2026 实时样本池 · 原归档文件名 `Core_Journal_Office_2028.html` 呈现办公期刊文档命名诱饵）
* **涉事软件与样本**：
  * **原始交付文件名**：`Core_Journal_Office_2028.html`（HTML 体积 `136,936` 字节；与前一日样本 `Backup_UK__71.html` / `5a5e9db9` 为同源商业混淆器逐日多态产出）
  * **恶意家族**：`CFF-Telegram-PhishKit`（归属混淆器/套件族）
  * **静态文件特征**：明文 `<html>` 文本（文件头 `3c68746d6c3e0d0a`），静态 DOM 为空，零 `<title>`、零 `<input>`、零明文域名或品牌字符串
  * **HTML SHA-256**：`a0e40b9c3895d8ce0283c07ece42dff634b9a13c882ab326eacb71f84961be35`
  * **加密归档 ZIP SHA-256**：`b168806da97407dc9162b965f09c885d8f072fdbf5e196083fb47c5c89e1f539`
  * **样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/raw_archives/CFF-Telegram-PhishKit_a0e40b9c3895_a0e40b9c3895d8ce0283c07ece42dff634b9a13c882ab326eacb71f84961be35.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/payloads/CFF-Telegram-PhishKit_a0e40b9c3895d8ce.html`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以办公期刊文档名义投递空白 DOM HTML 附件

* **行为序列与强迫交互**：
  1. 攻击者将 `136,936` 字节的单文件 HTML（原归档名 `Core_Journal_Office_2028.html`）作为邮件或即时通讯附件投递给目标。
  2. 文件静态层不保留任何 `<title>`、`<input>` 或 Microsoft/Office 明文品牌关键词，仅在 `<head><script>` 内放置经控制流平坦化处理的 JavaScript 状态机，以规避基于静态表单或关键字匹配的网关检测。
* **真实诱骗原话 / 界面文案**：原文与静态字节中未暴露明文诱骗文案（界面文字均隐藏在运行期动态解码分支中；仅文件名 `Core_Journal_Office_2028.html` 营造办公期刊文档假象）。

#### 阶段 2：浏览器运行期动态解码与窗口移出屏幕对抗

* **行为序列与强迫交互**：
  1. 用户打开该 HTML 附件后，浏览器执行 `<head>` 内嵌套的多重 `while (true) { switch (_order[_dispatcher++]) ... }` 控制流平坦化代码。
  2. 整数数组解码器 `removeNodeTimeout` 根据动态位运算掩码还原字符串，例如 `removeNodeTimeout([99, 110, 107, 117, 109])` 解码为 `"close"`。
  3. 尾部状态机分支根据 `parseStateMessage` 与控制条件，执行 `window["moveTo"](-10000, -10000)` 将窗口移出可见桌面区域并调用 `window["close"]()` 关闭当前窗口，以此实现反沙箱与反人工审查规避。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（同序列脱机 HTML 门禁机制参照）】**
> * 静态字节核验表明本样本界面与网络请求全部于运行期解码生成，静态源码无明文弹窗文字；同类脱机 HTML 附件常先渲染「受保护文档查看器」点击门禁页面，待点击后动态加载认证弹窗。

![阶段 2 实景（机制参照 · 同序列脱机 HTML 前置点击门禁）：蓝色虚线卡片显示 Secure Document Viewer 标题、蓝色 Click here to view document 按钮、(Mobile device detected) 提示及底部 Protected content - Do not distribute 字样](../../assets/samples/web/a7184bef3952_offline_browser.png)

#### 阶段 3：动态渲染 Office/Excel 文档凭据输入模态框

* **行为序列与强迫交互**：
  1. 在正常执行分支下，解码后的脚本在运行期动态向浏览器 DOM 写入高仿办公文档权限校验模态框，或通过 `switch (createWithBuffer.taskType)`（覆盖 `case 1–6, 9–11`）加载目标资源与交互界面。
  2. 同序列仿冒 Office/Excel 凭据诱导页通常以深灰遮罩背景衬托居中白色弹窗，预填受害者企业邮箱地址并提示需要输入密码验证身份方能查看加密文档。
* **真实诱骗原话 / 界面文案**：原文静态层未包含明文表单文字（实际呈现文本须经运行期动态执行提取）。

![阶段 3 实景（机制参照 · 同序列仿冒 Microsoft Excel 文档凭据框）：灰色遮罩居中白色弹窗展示绿色 Excel 图标、Protected from unauthorized access: Sign in with correct email credentials to view Document. 提示、预填邮箱 urs.lustenberger@lgpartner.ch、Enter Password 输入框与深绿色 View File 按钮](../../assets/samples/web/5102722bb679_offline_browser.png)

#### 阶段 4：任务循环分派与凭据外传（待运行期完全还原）

* **行为序列与强迫交互**：
  1. 样本尾部循环遍历解码后的任务数组 `doNewNumber`，记录 `createWithBuffer.id` 并按 `createWithBuffer.taskType` 分支调用编码入库、URL 请求、命令拼接与结果回报函数 `findUser`。
  2. 原归档情报将其标注为 `CFF-Telegram-PhishKit`（通过 Telegram `sendMessage` 接口回传凭据）；但就本地静态字节核验边界而言，静态扫描 `urls` 为空、未见明文 `api.telegram.org` 端点或凭据字段，完整外传链路仍需通过动态运行解码后确认。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **控制流平坦化与数组 XOR 字符串解码器**：
  * 头部自定义字符串解码器 `removeNodeTimeout` 使用 `vixmz` 索引位运算与 `127` 掩码异或还原字符串：
    ```javascript
    var removeNodeTimeout = function () {
      var addFile = 240;
      var vib3x = 105;
      return function (handleListResult) {
        if (!handleListResult) return "";
        var connectQueue = "";
        for (var vixmz = 0; vixmz < handleListResult.length; vixmz++) {
          var vrgke = (vixmz + vixmz | vixmz % vixmz) & 127;
          connectQueue += String.fromCharCode(handleListResult[vixmz] ^ vrgke);
        }
        return connectQueue;
      };
    }();
    ```
  * 其中 `[99, 110, 107, 117, 109]` 经 `removeNodeTimeout` 解码后为 `"close"`，配合尾部状态机执行：
    ```javascript
    window[removeNodeTimeout([109, 109, 114, 99, 92, 101])](-10000, -10000); // window.moveTo(-10000, -10000)
    window[removeNodeTimeout([99, 110, 107, 117, 109])]();                // window.close()
    ```
* **逐日多态特征对比（`a0e40b9c` vs `5a5e9db9`）**：
  * 对比前一日捕获的 `5a5e9db9`（`Backup_UK__71.html`，`123,592` 字节），可见两样本共享完全相同的 `while/switch` 控制流平坦化模板、`taskType` `1–11` 分派结构与窗口移出屏幕逻辑，但每次构建均重新随机化全部变量/函数名（如 `removeNodeTimeout` vs `parseTimerAll`）及解码常量偏移表。
* **静态分析边界说明**：样本静态字节中 `has_pwd_input=false`、静态 DOM 为空且 `urls` 为空，纯静态扫描仅能锁定混淆器结构与窗口操控行为，凭据表单与远端外传地址须依赖运行期 DOM 提取与网络抓包补齐。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：暂无独立公开网页分析报告（本档案基于 `MalwareBazaar_Live_2026` 样本库实样静态逆向与同系列机制对比构建）。
* **真实下载样本**：
  * **HTML SHA-256**：`a0e40b9c3895d8ce0283c07ece42dff634b9a13c882ab326eacb71f84961be35`
  * **ZIP 归档 SHA-256**：`b168806da97407dc9162b965f09c885d8f072fdbf5e196083fb47c5c89e1f539`
  * **样本总库归档路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/raw_archives/CFF-Telegram-PhishKit_a0e40b9c3895_a0e40b9c3895d8ce0283c07ece42dff634b9a13c882ab326eacb71f84961be35.zip` · `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/payloads/CFF-Telegram-PhishKit_a0e40b9c3895d8ce.html`
  * **本地磁盘实体路径**：[a0e40b9c3895d8ce0283c07ece42dff634b9a13c882ab326eacb71f84961be35.html](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a0e40b9c3895d8ce/a0e40b9c3895d8ce0283c07ece42dff634b9a13c882ab326eacb71f84961be35.html) · [a0e40b9c3895d8ce0283c07ece42dff634b9a13c882ab326eacb71f84961be35.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/a0e40b9c3895d8ce0283c07ece42dff634b9a13c882ab326eacb71f84961be35.zip)
