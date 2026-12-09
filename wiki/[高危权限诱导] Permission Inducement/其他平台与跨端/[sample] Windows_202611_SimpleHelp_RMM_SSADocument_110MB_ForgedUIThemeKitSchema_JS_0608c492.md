# [sample] Windows SimpleHelp（0608c492）仿美国社保局文档 SSA-document-878596273.js 伪前端注释稀释实样剖析

* **攻击类型**：高危权限诱导 · Windows JScript 仿政务文档文件名诱饵与巨量伪前端工程注释稀释（关联商业 RMM `SimpleHelp` 滥用家族）
* **活跃时间与地区**：首次捕获日期 `2026-11-24`（来源：MalwareBazaar 在野样本）· 文件名面向美国社会保障局（SSA）英文受众，具体发案规模与实际受害地区未在单包档案中披露
* **涉事软件与样本**：伪装文件名 `SSA-document-878596273.js`（实测体积 `1,101,356` 字节，约 `1.10 MB`，`11,009` 行）；MalwareBazaar 关联家族标签 `SimpleHelp`（归类 `SimpleHelp-RMM-ThemeKitBloat-JS`）；脚本内伪造声明 `CoreView UI Foundation` / `Accessible Component Surface & Theme Kit v3.10.38`（`Target Revision #7975876`）；SHA-256 `0608c4929c29497523521822e8ed93bb6e20e929552557e685245110b5514ff0`（本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/raw_archives/SimpleHelp-RMM-ThemeKitBloat-JS_0608c4929c29_0608c4929c29497523521822e8ed93bb6e20e929552557e685245110b5514ff0.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/payloads/SimpleHelp-RMM-ThemeKitBloat-JS_0608c4929c294975.js`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿美国社保局文书命名与投递诱导

* **行为序列与强迫交互**：
  1. 样本以 `SSA-document-878596273.js` 命名，仿冒美国社会保障局（SSA）电子对账或官方通知文档，诱使受害者误认为这是需打开核验的社保文件而双击执行。
  2. 在同类商业 RMM 投递场景中，攻击者常配套税务/社保/政务文书核验或带外技术协助话术，引导受害者在 Windows 端执行脚本或配合启动远程协助工具。
* **真实诱骗原话 / 界面文案**：

> **【样本投递文件名诱饵】**
> * `"SSA-document-878596273.js"`（美国社会保障局文件-878596273.js）

*(注：本脚本字节内部未包含任何用户可见弹窗话术或 SSA 正文文本。)*

![阶段 1 实景（机制参照）：Windows 远程协助与带外支持诱导场景参考（图中展示 Windows Quick Assist 窗口“Get help”，提示“Let someone you trust view your screen or take control of your PC.”，用于参照以税务/社保文书核查或技术支持为借口引导受害者在 Windows 端启动远程协助或脚本的入口交互形态）](../../assets/samples/windows/ref_lab_win_remote_assist_step1_code.png)

#### 阶段 2：巨量伪前端组件库注释稀释与静态逃逸

* **行为序列与强迫交互**：
  1. 受害者双击 `.js` 后由 Windows Script Host（`wscript.exe`）解析执行。
  2. 脚本内部通篇填充长达 11,000 余行、约 1.10 MB 的伪造前端设计系统注释（`CoreView UI Foundation` 主题规范表，`Section 139` 至 `Section 2115` 周期重复），企图利用高比例正常前端文档文本稀释静态扫描器与轻量模型对脚本的恶意特征判断。
  3. 需要严格区分实测字节边界：本地对 `0608c492...js` 的全文静态核查显示，该文件在注释表结尾仅调用一次未在文件内定义的 `logQueueA5()`，脚本自身字节内并未包含网络 URL、密码输入界面或硬编码的 `SimpleHelp` 下载命令，实际加载逻辑需依赖外部同批组件或上游投放器补全（或作为注释填充空壳样本留档）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的前端诱骗文案（注释内容为面向静态分析器的前端设计规范伪装文本）。

#### 阶段 3：关联商业 RMM 放行提权（机制序列参照）

* **行为序列与强迫交互**：
  1. 依据 MalwareBazaar `SimpleHelp` 家族归因及同类商业 RMM 滥用攻击链，投递脚本落地并拉起预配置合法签名的 `SimpleHelp` 客户端安装程序后，系统将弹出 Windows UAC 授权确认窗。
  2. 因正版商业 RMM 安装包携带合法厂商数字签名（Verified publisher），系统展示常规蓝灰标题栏授权框而非未知发布者黄色高危告警，显著降低受害者点击「Yes」放行系统级安装服务的心理防线。
* **真实诱骗原话 / 界面文案**：本样本静态字节中未见 RMM 安装器或 UAC 提示文本；同序列合法签名安装程序触发的系统 UAC 界面形态如下参照图所示。

![阶段 3 实景（机制参照）：Windows 11 合法签名发布者 UAC 授权确认弹窗（图中展示已验证发布者签名的蓝色/常规标题栏 User Account Control 弹窗，询问“Do you want to allow this app to make changes to your device?”并显示 Verified publisher 与 Yes / No 按钮，用于参照正版商业 RMM 安装器绕过未知发布者黄牌警示后的用户授权界面）](../../assets/samples/windows/ref_official_win11_uac_signed_consent.png)

#### 阶段 4：商业 RMM 客户端上线与远程控制接管（机制序列参照）

* **行为序列与强迫交互**：
  1. 受害者放行正版 `SimpleHelp` 客户端安装后，终端将作为受控端连接至攻击者租用的 SimpleHelp 技师控制台。
  2. 攻击者可在控制面板中直接发起屏幕共享控制（Screen Sharing）、文件传输（File Transfer）与远程命令执行，完成无自建 C2 的持久化端侧接管。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（机制参照）：正版商业 RMM SimpleHelp 技师控制面板实景（画面展示 SimpleHelp 6.0 控制台，左侧显示 All Machines、Online/Offline 设备树，中部列出 LAP14 等受控主机桌面缩略图及操作按钮，底部显示 CPU 55%、Memory 89% 状态条，用于展示受害终端上线后的远程接管能力）](../../assets/samples/windows/official_rmm_simplehelp_ui.png)

---

### 真实样本静态逆向与代码对抗特征

* **文件体积与结构实测**：
  * 本地解包实样 `0608c4929c29497523521822e8ed93bb6e20e929552557e685245110b5514ff0.js` 实测总大小为 `1,101,356` 字节（约 `1.10 MB`，注：样本归档文件名虽标注 `110MB`，实测精确字节为 `1.10 MB`），共 `11,009` 行，全部为可打印 ASCII 字符。
* **伪造前端设计系统注释稀释代码形态**：
  * 脚本首尾由匿名自执行函数包裹，内部主体（第 5 行至第 11007 行）全部为周期性重复的 `CoreView UI Theme Kit` 章节注释，末尾仅存在一行未在文件内定义的 `logQueueA5()` 调用：

```javascript
// GENERATED SCHEMA TABLE: Accessible Component Surface & Theme Kit v3.10.38
// Target Revision #7975876 - CoreView UI Foundation
(function(textDelta2lx) {
    var nodeEntryY7 = this;
    /*
     * Section 139: Color Contrast & Surface Elevation Token Mapping (background, foreground, border)
     * Section 140: Container Flex & Grid Alignment Rule Descriptor (justify-content, align-items, gap)
     ...
     * Section 2114: UI Layout Grid & Component Style Specification Table (margin, padding, flex, border)
     * Section 2115: Responsive Viewport Breakpoint & Typography Scale Reference (rem, em, line-height)
     */
    logQueueA5();
}).call(this, {});
```

* **静态字节能力边界核验**：
  * 经全文字节核验，样本内未检出硬编码 HTTP/HTTPS URL、未检出 WSH `ActiveXObject("WScript.Shell")` / `MSXML2.XMLHTTP` 等下载执行关键字，亦无明文 `SimpleHelp` 或 `SSA` 字符串；其核心静态对抗特征在于利用高度拟真且周期重复的前端工程文档注释块构建约 1.10 MB 注释稀释外壳。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇为 MalwareBazaar 在野样本单包实测逆向归档）
* **真实下载样本**：
  * MalwareBazaar 样本检索（SHA-256：`0608c4929c29497523521822e8ed93bb6e20e929552557e685245110b5514ff0`）：[bazaar.abuse.ch/sample/0608c4929c29497523521822e8ed93bb6e20e929552557e685245110b5514ff0/](https://bazaar.abuse.ch/sample/0608c4929c29497523521822e8ed93bb6e20e929552557e685245110b5514ff0/)
  * 样本总库归档（原始加密归档）：[SimpleHelp-RMM-ThemeKitBloat-JS_0608c4929c29_0608c4929c29497523521822e8ed93bb6e20e929552557e685245110b5514ff0.zip](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/raw_archives/SimpleHelp-RMM-ThemeKitBloat-JS_0608c4929c29_0608c4929c29497523521822e8ed93bb6e20e929552557e685245110b5514ff0.zip)
  * 样本总库归档（解包载荷）：[SimpleHelp-RMM-ThemeKitBloat-JS_0608c4929c294975.js](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/payloads/SimpleHelp-RMM-ThemeKitBloat-JS_0608c4929c294975.js)
  * 调研语料本地路径：[0608c4929c29497523521822e8ed93bb6e20e929552557e685245110b5514ff0.js](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/0608c4929c294975/0608c4929c29497523521822e8ed93bb6e20e929552557e685245110b5514ff0.js)
