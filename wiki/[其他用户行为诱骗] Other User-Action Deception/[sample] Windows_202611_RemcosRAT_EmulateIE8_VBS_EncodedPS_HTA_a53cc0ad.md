# [sample] Windows_202611_RemcosRAT_EmulateIE8_VBS_EncodedPS_HTA_a53cc0ad（2026-11-30 假更新 HTA greatupdate.hta：IE=EmulateIE8 兼容降级与隐藏 PowerShell -ec 下载实样）

* **攻击类型**：其他用户行为诱骗 · 假更新 HTA 投递与 IE8 文档模式降级激活 VBScript 载荷（Initial Access / Execution / Defense Evasion）
* **活跃时间与地区**：2026-11-30 首次捕获（MalwareBazaar 归档，标签 `hta, RemcosRAT`） · 面向 Windows 桌面终端；具体受害地区分布、感染规模与涉案金额未披露
* **涉事软件与样本**：原始交付文件名 `greatupdate.hta`（纯文本 HTML/HTA 载荷，体积 `16,833` 字节） · 恶意家族标注 `RemcosRAT` / `RemcosRAT-IE8-HTA` · 远端二阶段载荷地址与落盘路径（已去活）：`hxxp://87[.]106[.]45[.]44/37/verygoodthings[.]vbE` -> `%TMP%\verygoodthings[.]vbE` · 样本 SHA-256：`a53cc0ad4306012de38c8b0f47a31bc8b6a08d42688f13b56c38eb15ec31910d`（加密归档 ZIP SHA-256：`9ed7beb0de8b19679fa2d855d2c2922341578c455815691bb2f8b67b601aa3c1`，体积 `1,250` 字节） · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/RemcosRAT-IE8-HTA_a53cc0ad4306_a53cc0ad4306012de38c8b0f47a31bc8b6a08d42688f13b56c38eb15ec31910d.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/RemcosRAT-IE8-HTA_a53cc0ad4306012d.hta`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假更新 HTA 投递与 IE8 兼容模式降级

* **行为序列与强迫交互**：
  1. 依据原档案记录，攻击者将 `16,833` 字节载荷命名为 `greatupdate.hta`，以“重要更新”主题诱导用户运行，由系统 `mshta.exe` 直接解释打开。
  2. 文件首部显式声明 `<meta http-equiv="X-UA-Compatible" content="IE=EmulateIE8" >`，强制现代 Windows 中的 `mshta.exe` 回退至 IE8 文档模式，重新启用已被默认禁用的旧版 VBScript 解析引擎；页面本体为空白容器，不含登录表单或密码输入控件。
* **真实诱骗原话 / 界面文案**：

> **【诱饵文件名伪装（源自原档案记录）】**
> * `"greatupdate.hta"`（英语：“重要更新.hta”）

#### 阶段 2：随机标识符混淆 VBScript 触发隐藏 PowerShell

* **行为序列与强迫交互**：
  1. `<sCRiPT lANguAge="vbsCrIpT">` 代码块采用随机大小写混写、超长随机变量名（如 `ISPCanBQiouSvCKMwI...`）、大量连续制表符（`\t`）间隔以及 `ChrW(&H...)` 编码拼接绕过关键字匹配。
  2. 脚本实例化 `WScript.Shell` 后以隐藏窗口参数（`-Ex BYPaSS -NOp -w 1 -ec`）启动 `powershell.exe` 传入 UTF-16LE Base64 编码命令，并立即调用 `sELf.CLOSe` 关闭 HTA 窗口以隐藏运行痕迹。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：拉取加密 VBScript 载荷并部署 `RemcosRAT`

* **行为序列与强迫交互**：
  1. 隐藏执行的 PowerShell 从 `hxxp://87[.]106[.]45[.]44/37/verygoodthings[.]vbE` 下载二阶段脚本至 `%TMP%\verygoodthings[.]vbE` 并直接调起执行。
  2. 依据 MalwareBazaar 归属标签，后续载荷用于部署 `RemcosRAT` 远控木马；注：本地 `.hta` 实样仅涵盖一阶段下载链，远端 `.vbE` 本体未随单包落盘。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **HTA 降级壳与编码命令脱敏锚点（提取自本地实样 `a53cc0ad...hta`，16,833 字节）**：
  * 样本魔数 `3c21444f43545950`（`<!DOCTYP`），经去除连续制表符与解码 `-ec` 参数后结构如下（URL 已去活，仅展示非可执行结构摘要）：

```text
Header      : <!DOCTYPE html> + <meta http-equiv="X-UA-Compatible" content="IE=EmulateIE8" >
Script Tag  : <sCRiPT lANguAge="vbsCrIpT"> + 制表符填充 + 随机大小写长标识符 + ChrW(&H...)
Host Shell  : "ScripT.ShElL" -> PoWERshelL.exE -Ex BYPaSS -NOp -w 1 -ec <528字符Base64>
Decoded -ec : 下载 hxxp://87[.]106[.]45[.]44/37/verygoodthings[.]vbE 至 %TMP%\verygoodthings[.]vbE 并触发执行
Cleanup     : = NoTHinG / sELf.CLOSe
```

* **对抗架构与防御缓解**：
  * **架构原理（执行 / 防御规避）**：通过 `IE=EmulateIE8` 元标签绕过现代浏览器引擎对 VBScript 的默认禁用策略，配合大小写混排、制表符隔断与编码命令消除静态特征。
  * **防御缓解措施**：在邮件与浏览器边界阻断未知来源 `.hta` 文件落地或禁用 `mshta.exe`；静态解析 `.hta` 时先规范化空白字符与大小写再检测 `EmulateIE8` + `vbscript` 组合，并对 `mshta.exe` 派生带 `-ec` 参数的隐藏 `powershell.exe` 实施阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地落盘实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/a53cc0ad4306012de38c8b0f47a31bc8b6a08d42688f13b56c38eb15ec31910d/](https://bazaar.abuse.ch/sample/a53cc0ad4306012de38c8b0f47a31bc8b6a08d42688f13b56c38eb15ec31910d/)
  * **完整 SHA-256**：`a53cc0ad4306012de38c8b0f47a31bc8b6a08d42688f13b56c38eb15ec31910d`（`16,833` 字节；加密归档 ZIP SHA-256：`9ed7beb0de8b19679fa2d855d2c2922341578c455815691bb2f8b67b601aa3c1`，体积 `1,250` 字节）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/RemcosRAT-IE8-HTA_a53cc0ad4306_a53cc0ad4306012de38c8b0f47a31bc8b6a08d42688f13b56c38eb15ec31910d.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/RemcosRAT-IE8-HTA_a53cc0ad4306012d.hta`
  * **关联本地历史归档路径**：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a53cc0ad4306012d\a53cc0ad4306012de38c8b0f47a31bc8b6a08d42688f13b56c38eb15ec31910d.hta`；`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\a53cc0ad4306012de38c8b0f47a31bc8b6a08d42688f13b56c38eb15ec31910d.zip`
