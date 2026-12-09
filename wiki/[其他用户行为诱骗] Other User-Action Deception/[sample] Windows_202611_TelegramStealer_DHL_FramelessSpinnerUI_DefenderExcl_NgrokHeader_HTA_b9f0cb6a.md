# [sample] Windows_202611_TelegramStealer_DHL_FramelessSpinnerUI_DefenderExcl_NgrokHeader_HTA_b9f0cb6a（2026-11-28 仿冒德国 DHL 无边框加载提示 HTA 窃密投递实样）

* **攻击类型**：其他用户行为诱骗 · 伪装物流单据 HTA 无边框交互欺骗与远程下载执行（Initial Access / Execution / Defense Evasion）
* **活跃时间与地区**：2026-11-28 首次捕获（MalwareBazaar 归档） · 德语物流单据诱饵面向德语区收件人；具体受害人数与涉案金额未披露
* **涉事软件与样本**：原始交付元数据名 `DHL_Sendungsdokument.hta`（纯文本 HTA，实测 `2,614` 字节） · 恶意家族标注 `TelegramStealer` / `TelegramStealer-DHLUI-HTA` · 仿冒域名与远程载荷路径（已去活）：`hxxps://dhl-paketstatus[.]de/e/09788242efe64dee` -> `%TEMP%\Dokument.exe` · 样本 SHA-256：`b9f0cb6ad1d382c22d5853f03d8378399cd307bb5acc6556940c23da1762dfa8`（归档 ZIP SHA-256：`19a961f2ce7b8f5b0d9b333803e39d9aad027c75655071593c07503430c6c18b`，`1,668` 字节） · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/TelegramStealer-DHLUI-HTA_b9f0cb6ad1d3_b9f0cb6ad1d382c22d5853f03d8378399cd307bb5acc6556940c23da1762dfa8.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/TelegramStealer-DHLUI-HTA_b9f0cb6ad1d382c2.hta`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与物流单据伪装投递

* **行为序列与强迫交互**：
  1. 依据原档案元数据记录，攻击者将恶意 HTA 脚本命名为德语快递单据样式（`DHL_Sendungsdokument.hta`），利用物流单据查收紧迫感诱导收件人双击打开。
  2. 样本内嵌追踪像素占位符（`{{PIXEL}}`），用于在打开阶段向投放端回传开启状态；本阶段未在单包内携带前置邮件正文。
* **真实诱骗原话 / 界面文案**：

> **【伪装投递文件名（原档案元数据记录）】**
> * `"DHL_Sendungsdokument.hta"`（德语：“DHL 发货单据.hta”）

#### 阶段 2：无边框转圈加载弹窗稳住受害者

* **行为序列与强迫交互**：
  1. 用户双击运行后，`mshta.exe` 在屏幕中央渲染出 390×100 深色无边框、无任务栏图标的伪装窗口，配合 CSS 旋转动画营造文档正在解析的视觉假象。
  2. 前台界面全程不包含登录表单或密码输入框，仅通过加载状态文案拖延时间并掩护后台脚本执行。
* **真实诱骗原话 / 界面文案**：

> **【假文档加载界面弹窗文案（提取自本地实样）】**
> * 窗口标题：`"Dokument"`（德语：“文档”）
> * 加载主标题：`"Dokument wird geoeffnet"`（德语：“文档正在打开”）
> * 加载副提示：`"Bitte einen Moment..."`（德语：“请稍候…”）
> * 状态切换文案：`"Starte..."`（德语：“正在启动…”） / `"Fehler"`（德语：“错误”）

#### 阶段 3：后台防御排除与隧道头下载

* **行为序列与强迫交互**：
  1. 后台 JScript 在 `%TEMP%` 生成临时 PowerShell 脚本并以隐藏窗口静默执行，依次尝试为临时目录及目标进程添加本地杀软排除项，降低落地拦截概率。
  2. 随后调用系统内置网络工具附带穿透警告跳过请求头，向仿冒域名 `dhl-paketstatus[.]de` 请求二阶段可执行载荷并写入 `%TEMP%\Dokument.exe`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：体积校验启动与窗口自关闭

* **行为序列与强迫交互**：
  1. 主脚本校验落地文件体积超过阈值（100,000 字节）后，将提示文字短暂切换为启动状态，异步拉起可执行载荷并在约 1.5 秒后自动关闭自身窗口。
  2. 依据原档案情报记录，二阶段载荷归属 `TelegramStealer` 以窃取会话与凭据；实样边界仅覆盖第一阶段 HTA 下载器，远端载荷未随单包落盘。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **对抗架构概念**：
  * **界面掩护与宿主滥用**：通过关闭窗口边框、标题栏与任务栏显示隐藏执行宿主，以轻量级前端状态反馈代替可疑的空白终端，同时利用临时脚本桥接系统工具实现防御规避与载荷拉取。
  * **状态校验与退场控制**：设置下载文件最小体积门限避免拉取错误页后误触发，执行完成后延迟自关闭减少用户察觉。
* **防御缓解措施**：
  * 限制邮件与浏览器下载的 `.hta` 脚本直接由 `mshta.exe` 关联执行，拦截非管理员进程对杀软排除项的静默修改，并对 `mshta.exe` 派生隐藏脚本进程及调用外部下载工具的行为实施阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案依据原样本档案记录及本地归档实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/b9f0cb6ad1d382c22d5853f03d8378399cd307bb5acc6556940c23da1762dfa8/](https://bazaar.abuse.ch/sample/b9f0cb6ad1d382c22d5853f03d8378399cd307bb5acc6556940c23da1762dfa8/)
  * **完整 SHA-256**：`b9f0cb6ad1d382c22d5853f03d8378399cd307bb5acc6556940c23da1762dfa8`（`2,614` 字节；原始归档 ZIP SHA-256：`19a961f2ce7b8f5b0d9b333803e39d9aad027c75655071593c07503430c6c18b`，`1,668` 字节）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/TelegramStealer-DHLUI-HTA_b9f0cb6ad1d3_b9f0cb6ad1d382c22d5853f03d8378399cd307bb5acc6556940c23da1762dfa8.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/TelegramStealer-DHLUI-HTA_b9f0cb6ad1d382c2.hta`
