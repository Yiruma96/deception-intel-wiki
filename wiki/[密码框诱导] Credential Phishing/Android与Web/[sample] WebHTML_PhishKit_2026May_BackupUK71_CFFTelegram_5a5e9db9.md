# [sample] 控制流平坦化 HTML 载荷 Backup_UK__71.html 静态逆向与样本分析（5a5e9db9）

* **攻击类型**：Web 端高混淆 HTML 附件诱骗与动态载荷分发（控制流平坦化 `switch-case` 状态机 · 整数数组位运算 XOR 字符动态解码 · 静态空白 DOM 规避浅层扫描）
* **活跃时间与地区**：2026 年 5 月 7 日捕获（MalwareBazaar 2026 实时样本池 · 原归档文件名 `Backup_UK__71.html` 呈现英国地区备份文件命名诱饵）
* **涉事软件与样本**：
  * **原始交付文件名**：`Backup_UK__71.html`（HTML 体积 `123,592` 字节；与次日样本 `Core_Journal_Office_2028.html` / `a0e40b9c` 同源多态生成）
  * **恶意家族**：`CFF-Telegram-PhishKit`（归属混淆器/套件族）
  * **静态文件特征**：纯 HTML 文本（文件头 `3c68746d6c3e0d0a`，即 `<html>` 加 CRLF），静态无 `<title>`、无 `<input>` 表单、无明文 URL 或品牌字符串
  * **HTML SHA-256**：`5a5e9db94cd200daa3901688ddb2a862f0a9bf96f6515d6a53b82e17dc5d6dcd`
  * **加密归档 ZIP SHA-256**：`b6d931308375afee915c9cdc675d71671f35f0b614a7d68e3cc603b0da78b8a2`
  * **样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/raw_archives/CFF-Telegram-PhishKit_5a5e9db94cd2_5a5e9db94cd200daa3901688ddb2a862f0a9bf96f6515d6a53b82e17dc5d6dcd.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/payloads/CFF-Telegram-PhishKit_5a5e9db94cd200da.html`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以备份文档 HTML 附件形式投递并规避静态网关

* **行为序列与强迫交互**：
  1. 攻击者将经过多态商业混淆器封装的单个 HTML 文件（原归档名 `Backup_UK__71.html`，`123,592` 字节）通过邮件或文件分享渠道投递给目标。
  2. 文件在静态源码层面刻意清空全部 `<body>` 可见元素：零 `<title>`、零明文 `<input type="password">`、零品牌关键字且静态 URL 扫描结果为空，仅在 `<head><script>` 中保留混淆状态机，借此绕过依赖明文关键词或静态表单标签的邮件网关规则。
* **真实诱骗原话 / 界面文案**：原文与静态字节中未暴露明文诱骗文案（界面文字均隐藏在运行期动态解码分支中；仅文件命名 `Backup_UK__71.html` 伪装为区域备份档案）。

#### 阶段 2：浏览器打开触发脱机脚本解码与前置跳转门禁

* **行为序列与强迫交互**：
  1. 受害者双击本地 HTML 附件并在浏览器中打开后，脚本自动进入 `while (true) { switch (_order[_dispatcher++]) ... }` 控制流平坦化状态机。
  2. 解码器 `parseTimerAll` 遍历整数数组并按索引执行位运算与 XOR 解码（如 `parseTimerAll([67, 77, 77, 80, 65])`），在内存中逐段还原属性名、DOM 节点或运行期接口标识，再通过 `window[parseTimerAll([...])]()` 动态分派执行。
  3. 若运行环境满足特定条件分支（`encodeError == parseTimerAll([67, 83, 71, 66, 80, 64, 66])`），脚本先将窗口移出可视屏幕（`window[parseTimerAll([77, 78, 84, 70, 112, 74])](-10000, -10000)`，对应 `moveTo(-10000, -10000)`）并关闭窗口（`window[parseTimerAll([67, 77, 77, 80, 65])]()`，对应 `close()`），以干扰沙箱与人工检查。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（同序列脱机 HTML 门禁机制参照）】**
> * 静态字节核验显示本样本全部界面文本需在浏览器执行 JS 解码后方于运行期生成，静态源码无明文弹窗文字；同类脱机 HTML 诱饵常先渲染「受保护文档查看器」点击门禁，再于点击后展开二阶段表单。

![阶段 2 实景（机制参照 · 同序列脱机 HTML 前置点击门禁）：蓝色虚线卡片显示 Secure Document Viewer 标题、蓝色 Click here to view document 按钮、(Mobile device detected) 提示及底部 Protected content - Do not distribute 字样](../../assets/samples/web/a7184bef3952_offline_browser.png)

#### 阶段 3：动态展开高仿凭据登录框与交互验证

* **行为序列与强迫交互**：
  1. 通过运行期环境判定后，解码后的脚本分支向当前空白 DOM 挂载凭据采集表单或按指令集（`switch (isQueue.taskType)` 涵盖 `case 1–6, 9–11`）加载目标资源与交互界面。
  2. 同类混淆套件在渲染阶段通常呈现预填目标邮箱的企业文档密码验证框，引导受害者输入邮箱口令后点击确认按钮以解锁“受保护文档”。
* **真实诱骗原话 / 界面文案**：原文静态层未包含明文表单文字（实际呈现文本须经运行期动态执行提取）。

![阶段 3 实景（机制参照 · 同序列企业文档密码框）：白底居中输入卡片预填目标邮箱 gri@irbre.com，展示 Enter password 标题、This is a secured Document. Login to Access Document! 提示、Password 输入框、Scanned Document02901.pdf 文件名及蓝色 Download 按钮，底部附 Terms of use 与 Privacy & cookies 页脚](../../assets/samples/web/8f04100e8545_offline_browser.png)

#### 阶段 4：任务分派执行与凭据/数据外传（待运行期完全还原）

* **行为序列与强迫交互**：
  1. 样本尾部调度逻辑在循环中读取远端或解码后的任务对象数组 `addOnceValue`，记录任务标识 `isQueue.id` 后按 `isQueue.taskType`（`case 1`、`2`、`3`、`4`、`5`、`6`、`9`、`10`、`11`）分别执行数据编码入库、URL 拉取、指令拼接与回传确认（`findValue`）。
  2. 原归档情报将其归类为 `CFF-Telegram-PhishKit`（利用 Telegram Bot `sendMessage` 接口回传窃取凭据并重定向）；但就本地静态字节边界而言，静态扫描未发现明文域名或 Telegram API URL，完整的外传端点需在隔离浏览器运行解码后进一步捕获。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **控制流平坦化与整数数组 XOR 动态解码**：
  * 样本头部定义匿名立即执行函数 `parseTimerAll`，通过位运算与索引异或动态拼装字符串：
    ```javascript
    var parseTimerAll = function () {
      var vqj4gPL = 166;
      var findComponent = 207;
      return function (stopWithMessage) {
        if (!stopWithMessage) return "";
        var convertMapMessage = "";
        for (var vgez8 = 0; vgez8 < stopWithMessage.length; vgez8++) {
          var loadTimer = ((findComponent | findComponent) << 5 ^ vqj4gPL << vqj4gPL | vgez8 & vgez8) & 63;
          convertMapMessage += String.fromCharCode(stopWithMessage[vgez8] ^ loadTimer);
        }
        return convertMapMessage;
      };
    }();
    ```
  * 各功能函数内部采用 `var _order = [0, 1, ...]; var _dispatcher = 0; while (true) { switch (_order[_dispatcher++]) { ... } }` 扁平化控制流，打乱反编译与静态控制流图分析。
* **多态变体对比（`5a5e9db9` vs `a0e40b9c`）**：
  * 与次日样本 `Core_Journal_Office_2028.html`（`a0e40b9c`，`136,936` 字节）相比，两者均由同一混淆生成器产出：解码函数名、常量种子与位运算掩码均重新随机化（`parseTimerAll` / `vqj4gPL=166` / `& 63` 对比 `removeNodeTimeout` / `addFile=240` / `& 127`），但尾部均包含相同的窗口移出屏幕（`-10000, -10000`）、关闭窗口与 `taskType` `1–11` `switch` 调度骨架。
* **静态分析边界说明**：样本静态字节中 `has_pwd_input=false`、`<title>` 缺失、明文 `urls` 为空，所有界面表单与网络外传指标均须在动态渲染执行路径后取证。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：暂无独立公开网页分析报告（本档案基于 `MalwareBazaar_Live_2026` 样本库实样静态逆向与同系列机制对比构建）。
* **真实下载样本**：
  * **HTML SHA-256**：`5a5e9db94cd200daa3901688ddb2a862f0a9bf96f6515d6a53b82e17dc5d6dcd`
  * **ZIP 归档 SHA-256**：`b6d931308375afee915c9cdc675d71671f35f0b614a7d68e3cc603b0da78b8a2`
  * **样本总库归档路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/raw_archives/CFF-Telegram-PhishKit_5a5e9db94cd2_5a5e9db94cd200daa3901688ddb2a862f0a9bf96f6515d6a53b82e17dc5d6dcd.zip` · `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/payloads/CFF-Telegram-PhishKit_5a5e9db94cd200da.html`
  * **本地磁盘实体路径**：[5a5e9db94cd200daa3901688ddb2a862f0a9bf96f6515d6a53b82e17dc5d6dcd.html](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/5a5e9db94cd200da/5a5e9db94cd200daa3901688ddb2a862f0a9bf96f6515d6a53b82e17dc5d6dcd.html) · [5a5e9db94cd200daa3901688ddb2a862f0a9bf96f6515d6a53b82e17dc5d6dcd.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/5a5e9db94cd200daa3901688ddb2a862f0a9bf96f6515d6a53b82e17dc5d6dcd.zip)
