# [sample] APT_ToDoSwift_BitcoinPDF_f1b3ce96：2024 年 7 月朝鲜 BlueNoroff 有效香港开发者签名伪装比特币研报 PDF 应用实样

* **攻击类型**：国家级 APT 面向 macOS 加密货币与金融从业者的开发者签名伪装投递（以研报日期命名的 `.app` 捆绑包伪装 PDF 文档 + 有效香港企业 `Developer ID Application` 证书绕过 Gatekeeper + 真假双线下载：前台展示 Google Drive 正常诱饵 PDF 掩护，后台拉起外部 C2 二阶段载荷）
* **活跃时间与地区**：2024 年 7 月 16 日首次捕获 · 面向全球加密货币及金融研究从业者的 macOS 终端 · 归档包 `ToDoSwift.zip` 共 11 项（`164,307` 字节），核心 Mach-O 主载荷 `TodoTasks` 体积 `442,528` 字节；原文与样本未披露具体受害机构数量或经济损失金额。
* **涉事软件与样本**：
  * **威胁归因与家族**：朝鲜 **Lazarus / BlueNoroff** · `ToDoSwift`
  * **伪装应用包与主二进制**：外层捆绑包 `Predicting Bitcoin and Altcoins Prices (2024-07-16).app` · 核心二进制 `Contents/MacOS/TodoTasks`（SwiftUI 应用，Universal Fat Mach-O，magic `cafebabe00000002`，体积 `442,528` 字节）
  * **有效 Apple 开发者签名**：`Developer ID Application: Leap World Hongkong Limited (TL684RWA2X)`（CodeDirectory 签名标识 `MasaMatsu.TodoTasks`，`adhoc=false`）
  * **内嵌诱饵与二阶段 C2 地址**：
    * 诱饵 PDF 下载地址：`hxxps://drive[.]usercontent[.]google[.]com/download?id=1xflBpAVQrwIS3UQqynb8iEj6gaCIXczo`（落盘 `/tmp/GoogleMsgStatus.pdf`）
    * 二阶段载荷及 C2：`hxxp://buy2x[.]com/OcMySY5QNkY/ABcTDInKWw/4SqSYtx%2B/EKfP7saoiP/BcA%3D%3D`（落盘 `/tmp/NetMsgStatus`）
    * 伪装 HTTP User-Agent：`mozilla/5.0 (macintosh; intel mac os x 10_15_7) applewebkit/537.36 (khtml, like gecko ms-office;) compatible; chrome/125.0.0.0 safari/537.36`
  * **样本 SHA-256**：主载荷 `f1b3ce96462027644f9caa314d3da745dab139ee1cb14fe508234e76bd686f93`（原始归档包 `4e54b17b73fba53ad6f220b0df9fda8b62a1aecf4110912cb28c1bb11663ce7d`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/ToDoSwift_f1b3ce964620_ToDoSwift.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/ToDoSwift_f1b3ce9646202764.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以比特币及山寨币行情研报 PDF 为名定向投递 `.app` 包

* **行为序列与强迫交互**：
  1. 攻击者针对加密货币从业者及研究分析人员投递压缩归档或应用包，将真正的 macOS 可执行应用包命名为类似金融研报文档的标题 `Predicting Bitcoin and Altcoins Prices (2024-07-16).app`。
  2. 利用 Finder 默认隐藏 `.app` 扩展名或用户对“带日期研报文件”的惯性认知，诱导目标将其视为一份比特币市场价格分析 PDF 报告并双击打开。
* **真实诱骗原话 / 界面文案**：

> **【文件命名伪装文案（实样与归档直出）】**
> * 伪装应用包名称：`Predicting Bitcoin and Altcoins Prices (2024-07-16).app`（预测比特币与山寨币价格（2024-07-16））

#### 阶段 2：滥用有效香港企业 Apple 开发者证书直过 Gatekeeper

* **行为序列与强迫交互**：
  1. 目标双击运行该 `.app` 后，macOS 系统核验主可执行体 `Contents/MacOS/TodoTasks` 的代码签名。
  2. 由于该二进制携带有苹果官方签发的有效企业证书 `Developer ID Application: Leap World Hongkong Limited (TL684RWA2X)`（签名标识 `MasaMatsu.TodoTasks`，非 Ad-Hoc 签名），应用可直接绕过 Gatekeeper 对未签名/未知开发者软件的阻断提示，顺利启动 SwiftUI 主进程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段系统弹窗文案（有效开发者签名使应用可跳过未签名阻断拦截，无需额外诱导点击）。

#### 阶段 3：真假双线执行——前台展示正常 Google Drive 研报，后台拉取二阶段载荷

* **行为序列与强迫交互**：
  1. **合法诱饵 PDF 下载与展示**：应用启动后借助导入的 `NSTask` 与 `NSWorkspace`（`launchAndReturnError:`）机制，指向内部硬编码字段 `googleboturl`，从 Google Drive 地址 `hxxps://drive[.]usercontent[.]google[.]com/download?id=1xflBpAVQrwIS3UQqynb8iEj6gaCIXczo` 获取正常 PDF 文档落盘至 `/tmp/GoogleMsgStatus.pdf` 并打开展示给受害者，以真实可读的研报内容消除目标疑虑（注：静态字节确认上述 URL 与本地路径字符串存在；具体展示渲染交互结合同族 `ToDoSwift` 公开动态分析）。
  2. **静默拉取外部二阶段载荷**：与此同时，程序指向另一硬编码字段 `netboturl`，携带着伪装为 `ms-office` 的浏览器 User-Agent 字符串，向 `hxxp://buy2x[.]com/OcMySY5QNkY/ABcTDInKWw/4SqSYtx%2B/EKfP7saoiP/BcA%3D%3D` 发起请求下载二阶段载荷至 `/tmp/NetMsgStatus`。
* **真实诱骗原话 / 界面文案**：原文未披露诱饵 PDF 正文的逐字内容；前台仅渲染与文件名主题一致的加密货币研报文档画面作为视觉掩护。

#### 阶段 4：子进程拉起二阶段后门与 C2 回连

* **行为序列与强迫交互**：
  1. 应用通过 Mach-O 导入的 `_OBJC_CLASS_$_NSTask`、`_OBJC_CLASS_$_NSWorkspace` 及 `launchAndReturnError:` 接口在后台拉起落地至 `/tmp/NetMsgStatus` 的二阶段恶意载荷并建立回连。
  2. 同族 `ToDoSwift`（`BlueNoroff`）二阶段加密通信会话与后续持久化控机细节依赖服务端下发载荷，未直接固化于当前首阶段 `TodoTasks` 二进制中。
* **真实诱骗原话 / 界面文案**：本阶段均在后台进程静默执行，未向受害者呈现提示文案。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 架构与 Apple 开发者签名链实证**：
  * 主载荷 `Contents/MacOS/TodoTasks`：体积 `442,528` 字节，Universal Fat Mach-O（magic `cafebabe00000002`）。
  * 签名证书：`Developer ID Application: Leap World Hongkong Limited (TL684RWA2X)`，CodeDirectory `signing_id=MasaMatsu.TodoTasks`，`adhoc=false`。
  * 静态链接框架：`SwiftUI`、`Combine`、`CoreData`；导入 ObjC 类与方法：`_OBJC_CLASS_$_NSTask`、`_OBJC_CLASS_$_NSWorkspace`、`launchAndReturnError:`。
* **二进制明文硬编码真假双线 URL 与伪装 UA（实样字节直出）**：
  ```text
  googleboturl
  https://drive.usercontent.google.com/download?id=1xflBpAVQrwIS3UQqynb8iEj6gaCIXczo
  /tmp/GoogleMsgStatus.pdf

  netboturl
  http://buy2x.com/OcMySY5QNkY/ABcTDInKWw/4SqSYtx%2B/EKfP7saoiP/BcA%3D%3D
  /tmp/NetMsgStatus

  mozilla/5.0 (macintosh; intel mac os x 10_15_7) applewebkit/537.36 (khtml, like gecko ms-office;) compatible; chrome/125.0.0.0 safari/537.36
  ```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无外部新增网页报告链接（本篇为本地落盘实样独立逆向剖析；完整战役上下文与同族样本参见仓库同目录 `[APT] KandyKorn与TodoSwift朝鲜Lazarus滥用苹果公证PDF应用定向渗透macOS`）。
* **真实下载样本**：
  * `ToDoSwift` (`TodoTasks`)：Objective-See 公开恶意样本集归档（`ToDoSwift.zip`） | 主载荷 SHA-256 `f1b3ce96462027644f9caa314d3da745dab139ee1cb14fe508234e76bd686f93`（归档包 SHA-256 `4e54b17b73fba53ad6f220b0df9fda8b62a1aecf4110912cb28c1bb11663ce7d`）| 本地路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/ToDoSwift_f1b3ce964620_ToDoSwift.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/ToDoSwift_f1b3ce9646202764.bin`
