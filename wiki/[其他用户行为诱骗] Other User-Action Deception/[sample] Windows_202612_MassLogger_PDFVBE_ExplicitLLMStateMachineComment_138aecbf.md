# [sample] Windows 2026-12 MassLogger（moo890234.pdf.VBE 伪编码双扩展状态机与加密 PowerShell 加载实样 · 138aecbf）

* **攻击类型**：其他用户行为诱骗 · `.pdf.VBE` 双扩展名伪装投递、状态机脚手架与加密内存加载（Execution / Defense Evasion）
* **活跃时间与地区**：2026-12-03 首次捕获（MalwareBazaar 归档，标签 `MassLogger, vbe`） · 面向 Windows 终端；具体受害地区、感染数量与涉案金额未在原档案披露
* **涉事软件与样本**：
  * **诱饵文件名与载体**：原始交付文件名 `moo890234.pdf.VBE`（体积 `221,937` 字节 / `186` 行；虽以 `.VBE` 命名，但文件头魔数为 `0x4f707469` 即明文 `Option Explicit`，并非 `#@~^` 开头的 `VBScript.Encode` 编码文件；无数字签名）
  * **归档家族与边界说明**：`MassLogger-LLM-VBE`（MalwareBazaar 标签：`MassLogger, vbe`；注：样本内不含密码框或假登录覆盖层 UI，亦无硬编码 C2 URL）
  * **落盘与加载指标**：临时脚本路径 `C:\Temp\<8位大写随机>.ps1`、启动参数 `powershell.exe -nop -ep bypass -file`、内层容器标识 `PS Secure Loader v2 - Authenticated Engine`（`AES-256-CBC + HMAC-SHA384 + Deflate`）
  * **SHA-256**：`138aecbfa74a2132c4183773e659856b24d86f1915f443d418ca886d0d686f75`（本地加密归档 ZIP SHA-256：`c45644c3d4bb148e71413f9dc13db564f6cf4dcd04debc10c1a43cf281428d6a`，体积 `155,451` 字节）
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/MassLogger-LLM-VBE_138aecbfa74a_138aecbfa74a2132c4183773e659856b24d86f1915f443d418ca886d0d686f75.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/MassLogger-LLM-VBE_138aecbfa74a2132.vbe`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：`.pdf.VBE` 双扩展名文档伪装与扩展名错配

* **行为序列与强迫交互**：
  1. 攻击者以 `moo890234.pdf.VBE` 命名投递样本，利用 Windows 默认隐藏已知文件扩展名后的 `.pdf` 视觉错觉诱骗用户双击。
  2. 虽然扩展名为 `.VBE`，文件实际内容为明文 `Option Explicit` VBScript，用于绕过仅依据 `.vbe` 特征或 `#@~^` 编码头进行解码分流的静态检测逻辑。
* **真实诱骗原话 / 界面文案**：

> **【诱饵文件名伪装（源自原档案记录）】**
> * `"moo890234.pdf.VBE"`（利用 `.pdf` 假象掩盖 `.VBE` 脚本扩展名）

#### 阶段 2：状态机管线调度与 Base64 写入临时 `.ps1`

* **行为序列与强迫交互**：
  1. 脚本头部保留工程化架构注释（`REGISTRY-DRIVEN STATE MACHINE (prototype-object style, VBScript-safe)` 等），使用 `Scripting.Dictionary` 作为共享状态袋 `S`，并按 `Pipeline` 数组顺序通过 `ExecuteGlobal` 分发 `Prepare -> Decode -> Invoke -> Cleanup`。
  2. `Prepare` 确保 `C:\Temp\` 存在并生成 8 位随机大写 `.ps1` 路径；`Decode` 借助 `MSXML2.DOMDocument`（`bin.base64`）与 `ADODB.Stream`（UTF-8）将内嵌巨型 Base64 字符串还原落盘。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：隐藏 PowerShell 加密内存解包与痕迹清理

* **行为序列与强迫交互**：
  1. `Invoke` 通过 `WScript.Shell.Run` 以隐藏窗口同步执行 `powershell.exe -nop -ep bypass -file "<临时.ps1>"`，执行完毕后由 `Cleanup` 立即删除临时文件。
  2. 内层解码所得 PowerShell 外壳自标 `PS Secure Loader v2 - Authenticated Engine`，采用 `Base64 -> AES-256-CBC + HMAC-SHA384 -> Deflate` 验证并解密 `$B64_Payload` 为内存 `ScriptBlock` 执行。
  3. 静态分析边界说明：外层脚本与内层加密容器均未以明文暴露 C2 域名或凭据采集模块，其 `MassLogger` 家族归属源自 MalwareBazaar 情报标签，且内嵌工程规范注释不足以单独证明代码生成来源。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **工程化状态机注释与两级加载框架（提取自本地实样 `138aecbf...vbe`，非可执行摘要）**：

```text
' =====================================================================
'  REGISTRY-DRIVEN STATE MACHINE  (prototype-object style, VBScript-safe)
'  Flow: prepare -> decode/write -> invoke -> cleanup
' =====================================================================
'  Pipeline      : Prepare -> Decode (MSXML2/ADODB.Stream) -> Invoke (hidden PS1) -> Cleanup
'  Inner Header  : # PS Secure Loader v2 - Authenticated Engine
'                  # Base64 -> AES-256-CBC + HMAC-SHA384 -> Deflate -> ScriptBlock
```

* **对抗架构与防御缓解**：
  * **架构原理（Execution / Defense Evasion）**：通过双扩展名掩盖脚本属性、`.vbe` 扩展名与明文 `Option Explicit` 错配规避编码器解析假设，并以工整无混淆的状态机脚手架嵌套 `AES-256-CBC + HMAC-SHA384` 加密 PowerShell 载荷消除静态特征。
  * **防御缓解措施**：拦截 `.pdf.vbe`/`.pdf.vbs` 类双扩展名脚本交付与执行；在静态解析中按文件头而非扩展名识别明文 VBScript，并监测 `wscript.exe` 在 `C:\Temp\` 写入随机 `.ps1`、隐藏运行 `powershell.exe` 后随即删文件的行为链。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地实样 `MassLogger-LLM-VBE_138aecbfa74a2132.vbe` 静态结构核验整理）
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/138aecbfa74a2132c4183773e659856b24d86f1915f443d418ca886d0d686f75/](https://bazaar.abuse.ch/sample/138aecbfa74a2132c4183773e659856b24d86f1915f443d418ca886d0d686f75/)
  * **完整 SHA-256**：`138aecbfa74a2132c4183773e659856b24d86f1915f443d418ca886d0d686f75`（`221,937` 字节；加密归档 ZIP SHA-256：`c45644c3d4bb148e71413f9dc13db564f6cf4dcd04debc10c1a43cf281428d6a`，体积 `155,451` 字节）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/MassLogger-LLM-VBE_138aecbfa74a_138aecbfa74a2132c4183773e659856b24d86f1915f443d418ca886d0d686f75.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/MassLogger-LLM-VBE_138aecbfa74a2132.vbe`
