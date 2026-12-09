# [sample] macOS_MacStealer-Cluster-c003_c003_293dbee4（macOS MacStealer-Cluster-c003 磁盘映像实样：513 KB UDIF 封装容器借软件升级与右键放行序列诱导侧载）

* **攻击类型**：高危权限诱导 · macOS Gatekeeper 侧载绕过（假冒软件/浏览器组件更新 DMG 诱导右键打开）
* **活跃时间与地区**：未披露具体首发活跃时间与受害地域分布（样本收录于 MalwareBazaar macOS 本地核验样本库）
* **涉事软件与样本**：
  * **样本形态与体积**：macOS UDIF DMG 磁盘映像（文件名 `293dbee464d09bdf3fa124e90464c4cbbd64389011bddc89ca33b046b32066a6.dmg`，体积 `512,656` 字节）
  * **所属恶意家族**：`MacStealer-Cluster-c003`
  * **样本哈希**：DMG 实样 SHA-256 `293dbee464d09bdf3fa124e90464c4cbbd64389011bddc89ca33b046b32066a6`
  * **样本总库路径**：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/MacStealer-Cluster-c003_293dbee464d0_293dbee464d09bdf3fa124e90464c4cbbd64389011bddc89ca33b046b32066a6.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/MacStealer-Cluster-c003_293dbee464d09bdf.dmg`
    * 本地解包与归档备份：`诱骗类调研wiki/corpus/samples/unpacked/extra_293dbee464d09bdf/293dbee464d09bdf3fa124e90464c4cbbd64389011bddc89ca33b046b32066a6.dmg`、`无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/293dbee464d09bdf3fa124e90464c4cbbd64389011bddc89ca33b046b32066a6.zip`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪造浏览器组件/软件更新告警引流下载

* **行为序列与强迫交互**：
  1. 在 `MacStealer-Cluster-c003` 所属行为序列的初始引流阶段，攻击者常在网页端伪造浏览器核心组件缺失（如缺少系统字体导致页面乱码）、网络插件升级或 `FileZilla`/常用工具更新提示，诱导受害者下载 `512,656` 字节的恶意 DMG 安装镜像。
  2. 受害者下载并双击挂载该 DMG 后，系统弹出安装器或挂载窗口。
* **真实诱骗原话 / 界面文案**：本样本内层载荷字符串经编译期加密或封装于 UDIF 压缩块内，静态未直接暴露明文对话句子。在同行为序列真实参照页面中，可见伪造浏览器缺失系统字体的诱骗弹窗原话：

> **【同行为序列参照界面文案（非本 SHA-256 静态提取）】**
> * `"System font required"`（需要系统字体）
> * `"Some interface elements cannot be displayed correctly because the required system font is missing. Recommended font package: Segoe UI / Roboto"`（由于缺少所需的系统字体，部分界面元素无法正确显示。推荐字体包：Segoe UI / Roboto）
> * `"You can continue without installing the font, but text rendering may look broken or unreadable."`（您可以在不安装字体的情况下继续，但文字渲染可能会显示异常或无法阅读。）

![阶段 1 实景（同行为序列真实参照）：浏览器乱码网页叠加伪造 System font required 白色弹窗，推荐安装字体包并提供蓝色 Download font 诱导按钮](../../assets/samples/macos/ref_lab_chrome_font_required_lure.png)

#### 阶段 2：触发 macOS Gatekeeper 未公证应用安全阻断

* **行为序列与强迫交互**：
  1. 当受害者尝试从挂载后的 DMG 窗口直接双击运行未经过 Apple 官方公证的应用载荷时，macOS Gatekeeper 默认触发阻断提示，告知用户 Apple 无法验证该应用不含恶意软件，并给出「Done」与蓝色「Move to Trash（移到废纸篓）」选项。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段施害方话术（该拦截界面为 macOS 系统原生安全提示）。

![阶段 2 实景（同行为序列官方系统参照）：macOS Gatekeeper 拦截未公证应用时弹出的 Not Opened 警告弹窗，提示可能损害 Mac 或泄露隐私](../../assets/samples/macos/ref_official_apple_not_opened_alert.png)

#### 阶段 3：引导右键打开或进入「隐私与安全性」点击「仍要打开」绕过拦截

* **行为序列与强迫交互**：
  1. 针对系统的未签名阻断，挂载窗口或安装向导呈现品牌更新与安装引导图文，指示受害者采用「右键点击打开」或进入「系统设置 → 隐私与安全性」点击「仍要打开（Open Anyway）」，从而人工绕过 Gatekeeper 侧载校验。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 挂载窗口或安装向导引导图文指示受害者执行「右键点击打开 / 仍要打开」以绕过系统未公证侧载拦截（内层明文弹窗句子封装于 UDIF 压缩块内，需在运行期界面层捕获）。

![阶段 3 实景（同行为序列官方系统参照）：macOS 系统设置「隐私与安全性」面板，显示被阻止应用提示及“仍要打开（Open Anyway）”按钮](../../assets/samples/macos/ref_official_apple_privacy_security_pane.png)

#### 阶段 4：放行启动主载荷

* **行为序列与强迫交互**：
  1. 受害者完成手动放行后，系统解除对该未公证载荷的隔离阻止并正式启动主载荷，后续转入后台驻留、权限索取或窃密流程（具体运行期弹窗与外传行为受 UDIF 压缩块与编译期加密保护，静态未直接暴露）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **UDIF 容器封装与静态字符串遮蔽**：
  * 实样为 `512,656` 字节的 `.dmg` 磁盘映像文件。
  * 内层二进制载荷字符串经编译期加密或封装于 UDIF 压缩块内，静态扫描阶段未直接暴露明文弹窗句子、域名或命令行，交互式界面文案需在挂载后的运行期界面树（UI）层进行动态捕获与识别。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无新增外部网页报告（本篇为本地 MalwareBazaar 验证样本独立剖析归档；关联主题总梳理见 `[总览] 权限诱骗（Android无障碍与macOS）及macOS密码框诱骗分类与占比总梳理`）。
* **真实下载样本**：
  * 来源池：`MalwareBazaar`（本地 macOS 验证样本库）
  * 完整 SHA-256：`293dbee464d09bdf3fa124e90464c4cbbd64389011bddc89ca33b046b32066a6`
  * 本地样本总库归档路径：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/MacStealer-Cluster-c003_293dbee464d0_293dbee464d09bdf3fa124e90464c4cbbd64389011bddc89ca33b046b32066a6.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/MacStealer-Cluster-c003_293dbee464d09bdf.dmg`
