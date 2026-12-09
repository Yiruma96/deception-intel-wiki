# [sample] Windows_SimpleHelp_RMM_WordIcon_UNC_WSF_HTA_202604_b0caf70b（2026-04 SimpleHelp RMM 前置诱饵 Document.hta：高仿 Word 加载界面与 UNC 远程脚本实样）

* **攻击类型**：其他用户行为诱骗（Initial Access / Execution / Defense Evasion） · 高仿 Microsoft Word 加载界面 HTA 文档伪装与公网 SMB UNC 远程脚本拉起
* **活跃时间与地区**：2026-04-23 首次捕获（MalwareBazaar 归档，关联标注 `SimpleHelp-RMM-Abuse`） · 面向企业办公场景的 Windows 终端；具体波及国家、感染数量与涉案金额未披露
* **涉事软件与样本**：
  * **记录交付文件名与体积**：`Document.hta`（明文 HTML Application 文件，实测体积 `1,079` 字节；加密归档 ZIP 体积 `943` 字节）
  * **伪装标识与系统组件**：窗口标题 `Microsoft Office Document`、`APPLICATIONNAME="Microsoft Word"`，借用本地 `Office16\WINWORD.EXE` 路径作为应用图标；运行期调用 `WScript.Shell` 静默执行远端脚本
  * **恶意家族标注**：`SimpleHelp-RMM-Abuse`（注：1,079 字节 HTA 自身为阶段一文档诱饵加载器，未直接包含 SimpleHelp 安装包字节；商业远控滥用链条归因源自原档案与父级事件关联）
  * **远端共享执行端点（已去活）**：`\\144[.]126[.]148[.]231\share\run[.]wsf`
  * **样本 SHA-256**：`b0caf70b59a8de975ee97cc9b230b5e61331a138b3310377f4fad8c14a556d9b`（加密归档 ZIP SHA-256：`4c53e642156bb0ee3afdbad81f63d8d1aa1dfba2a998d65c665b56832dbe7dbc`）
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/SimpleHelp-RMM-Abuse_b0caf70b59a8_b0caf70b59a8de975ee97cc9b230b5e61331a138b3310377f4fad8c14a556d9b.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/SimpleHelp-RMM-Abuse_b0caf70b59a8de97.hta`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：Word 文档附件伪装与高仿真加载窗口稳控

* **行为序列与强迫交互**：
  1. 依据原档案记录，攻击者投递伪装为常规办公文档的 `Document.hta` 附件。
  2. 受害者双击后，系统调用 `mshta.exe` 渲染 HTA 窗口：窗口标题设为 `Microsoft Office Document`，直接引用本地安装路径中的 `WINWORD.EXE` 图标，并在界面居中呈现 Segoe UI 字体与微软蓝（`#0078d4`）旋转加载圈，模拟文档正在打开的状态以稳住受害者。
* **真实诱骗原话 / 界面文案**：

> **【HTA 假冒 Word 加载界面原话（提取自本地实样 HTML 正文）】**
> * `"Microsoft Office Document"`（窗口标题：“Microsoft Office 文档”）
> * `"Opening Document..."`（界面主标题：“正在打开文档...”）
> * `"Please wait while Microsoft Office loads your document."`（界面提示语：“请稍候，Microsoft Office 正在加载您的文档。”）

#### 阶段 2：隐藏执行公网 UNC 远程脚本与窗口自毁

* **行为序列与强迫交互**：
  1. 页面加载事件触发内嵌 VBScript，通过 `WScript.Shell` 以静默批处理模式且隐藏窗口的方式拉起远端公网裸 IP 共享目录上的 `run[.]wsf`。
  2. 执行调用下发后脚本立刻执行 `Self.Close` 关闭伪装加载窗口，使受害者误以为文档打开失败或程序闪退，降低排查警觉。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段额外诱骗话术。

#### 阶段 3：商业合法远控（RMM）部署归因

* **行为序列与强迫交互**：
  1. 依据原档案及关联 APT 事件档案记录，远端 `run[.]wsf` 负责二阶段落地安装合法商业数字签名的 `SimpleHelp` 远控客户端代理，借合法运维软件签名规避后续主机查杀。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Office 加载页拟态与无落地 SMB 远程执行结构（提取自本地实样静态核验，已省略可执行脚本调用）**：
  * **界面伪装与执行轮廓**：全文件 `1,079` 字节为完全明文 HTML/VBScript，未施加混淆或加密，主要特征包括高仿 Fluent 风格 CSS 动画与跨进程 UNC 脚本拉起：

```html
<!-- 窗口属性借用本地 WINWORD.EXE 图标；界面绘制 #0078d4 旋转加载圈 -->
<HTA:APPLICATION APPLICATIONNAME="Microsoft Word"
  ICON="C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE" ... />
<!-- Window_OnLoad 阶段：调用 WScript.Shell 隐藏静默拉起 \\144[.]126[.]148[.]231\share\run[.]wsf 并立即 Self.Close -->
```

  * **对抗原理与防御缓解措施**：攻击者将诱饵界面伪装（Office 图标与加载等待文案）与无落地远程执行（经公网 SMB UNC 路径直接执行 `.wsf` 并即时关窗）结合，后续借合法 RMM 工具驻留。防御侧应在邮件入口禁止 `.hta` 附件投递，在终端侧对 `mshta.exe` 派生 `wscript.exe` 访问外网 SMB 共享（TCP 445）的行为实时阻断，并管控非授权商业 RMM 客户端的静默安装。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地落盘实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/b0caf70b59a8de975ee97cc9b230b5e61331a138b3310377f4fad8c14a556d9b/](https://bazaar.abuse.ch/sample/b0caf70b59a8de975ee97cc9b230b5e61331a138b3310377f4fad8c14a556d9b/)（来源池：`live_malwarebazaar` · 记录交付名 `Document.hta`）
  * **完整 SHA-256**：`b0caf70b59a8de975ee97cc9b230b5e61331a138b3310377f4fad8c14a556d9b`（加密归档 ZIP SHA-256：`4c53e642156bb0ee3afdbad81f63d8d1aa1dfba2a998d65c665b56832dbe7dbc`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/SimpleHelp-RMM-Abuse_b0caf70b59a8_b0caf70b59a8de975ee97cc9b230b5e61331a138b3310377f4fad8c14a556d9b.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/SimpleHelp-RMM-Abuse_b0caf70b59a8de97.hta`
  * **关联本地历史归档路径**：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\b0caf70b59a8de97\b0caf70b59a8de975ee97cc9b230b5e61331a138b3310377f4fad8c14a556d9b.hta`；`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\b0caf70b59a8de97\b0caf70b59a8de975ee97cc9b230b5e61331a138b3310377f4fad8c14a556d9b.zip`
