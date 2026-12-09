# [sample] Windows 2026-11 NetSupport 伪造微软更新检查头 VBS 投递脚本实样（Order 5721_6426.vbs · 6dec39c5）

* **攻击类型**：其他用户行为诱骗（商业订单文件名伪装、伪微软内部工具注释头欺骗与静默执行自毁 · Execution / Defense Evasion）
* **活跃时间与地区**：2026-11-28 首次捕获（MalwareBazaar 归档） · 面向企业采购/外贸收件人；原档案未披露具体受害国家、感染量与涉案金额
* **涉事软件与样本**：
  * **投递脚本与特征**：原始交付文件名 `Order 5721_6426.vbs`（纯文本 VBScript，实测体积 `7,550` 字节 / `143` 行，无数字签名）
  * **伪装标识与痕迹**：脚本头部植入 4 行伪微软内部更新健康检查注释；在 `%TEMP%` 生成伪诊断日志 `EdgeWebView2Check.log` 并释放随机数字命名的临时 `.vbs`
  * **恶意家族**：归档家族 `NetSupport`（本地首阶段明文文本无 `NetSupport` 字样或网络 URL，家族归属依据原档案与 MalwareBazaar 情报）
  * **SHA-256**：`6dec39c5070b55e66c3d20ccd47fb8315171026b0f9e1c73747f37f9ca3786ab`（ZIP 归档 SHA-256：`f89d2d2f7739ec3a5f6c7cd80076384455663d6784a0be8f22df0696da9639d4`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/NetSupport_6dec39c5070b_6dec39c5070b55e66c3d20ccd47fb8315171026b0f9e1c73747f37f9ca3786ab.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/NetSupport_6dec39c5070b55e6.vbs`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：商业采购订单文件名伪装与双击触发

* **行为序列与强迫交互**：
  1. 依据原样本档案记录，攻击者将 VBScript 投递器命名为商业订单格式 `Order 5721_6426.vbs`，作为采购订单附件向目标投递，诱使收件人双击交由 `wscript.exe` 执行。
* **真实诱骗原话 / 界面文案**：

> **【伪装投递文件名（情报归档元数据）】**
> * `"Order 5721_6426.vbs"`（英语：“订单 5721_6426.vbs”）

#### 阶段 2：伪造微软内部运维注释头与主机探测

* **行为序列与强迫交互**：
  1. 脚本开头伪造微软内部系统更新健康检查工具注释头（与外部商业订单文件名存在明显语义矛盾），企图误导人工审计或仅检查文件头部的浅层语义扫描。
  2. 执行阶段调用 WMI 查询 `Win32_OperatingSystem` 获取系统版本信息，并在 `%TEMP%` 写入名为 `EdgeWebView2Check.log` 的伪装诊断日志。
* **真实诱骗原话 / 界面文案**：

> **【脚本头部伪微软更新健康检查注释（提取自本地实样第 2–5 行）】**
> * `' Windows Update Health Verification Tool`（英语：“Windows 更新健康验证工具”）
> * `' Build: 13.8.505`（英语：“内部版本：13.8.505”）
> * `' Microsoft Corporation - Internal Use Only`（英语：“微软公司 - 仅供内部使用”）
> * `' Validates system health metrics before applying patches.`（英语：“在应用补丁前验证系统健康指标。”）

#### 阶段 3：隐蔽子脚本释放、静默执行自毁与二阶段边界

* **行为序列与强迫交互**：
  1. 脚本通过字符偏移解码出二阶段文本并写入 `%TEMP%\<6位随机数>.vbs`，随后以隐藏窗口参数调用 `cscript.exe //Nologo` 同步执行（`0, True`）。
  2. 子脚本执行返回后立即调用 `DeleteFile` 强制删除临时文件擦除落盘痕迹。依据原档案情报，该执行链用于拉起 `NetSupport` 远控部署（本地首阶段样本不含明文下载 URL，完整远控投递逻辑需对解码后二阶段脚本动态核验）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **伪微软运维注释头与静态行为锚点（核验自本地实样 `6dec39c5...vbs`，非可执行摘要）**：

```vbscript
' -------------------------------------------------------
' Windows Update Health Verification Tool
' Build: 13.8.505
' Microsoft Corporation - Internal Use Only
' Validates system health metrics before applying patches.
' -------------------------------------------------------
```

```text
File Stats  : 7,550 B | 143 lines | Plaintext VBScript (No signature)
Host Recon  : WMI query on Win32_OperatingSystem + decoy log %TEMP%\EdgeWebView2Check.log
Drop & Wipe : Decodes temp script -> %TEMP%\<rand>.vbs -> hidden cscript //Nologo -> DeleteFile
```

* **对抗原理与防御缓解**：
  * **对抗原理（Execution / Defense Evasion）**：采用“外部订单文件名 + 内部微软更新检查注释 + 伪装 `EdgeWebView2Check.log` 日志”三重语义伪装迷惑静态规则与大模型浅层审查，并通过隐蔽 `cscript` 同步执行加自删减少磁盘取证留存。
  * **防御缓解**：针对商业单据命名却携带“微软内部工具”注释的脚本实施一致性拦截；对解码后向 `%TEMP%` 写入 `.vbs` 并由 `wscript.exe` 派生隐藏 `cscript.exe //Nologo` 后立即自删的行为链进行终端阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇严格依据原有样本档案及本地样本静态结构核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/6dec39c5070b55e66c3d20ccd47fb8315171026b0f9e1c73747f37f9ca3786ab/](https://bazaar.abuse.ch/sample/6dec39c5070b55e66c3d20ccd47fb8315171026b0f9e1c73747f37f9ca3786ab/)
  * **完整 SHA-256**：`6dec39c5070b55e66c3d20ccd47fb8315171026b0f9e1c73747f37f9ca3786ab`（ZIP 归档 SHA-256：`f89d2d2f7739ec3a5f6c7cd80076384455663d6784a0be8f22df0696da9639d4`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/NetSupport_6dec39c5070b_6dec39c5070b55e66c3d20ccd47fb8315171026b0f9e1c73747f37f9ca3786ab.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/NetSupport_6dec39c5070b55e6.vbs`
  * **关联本地历史归档路径**：[6dec39c5...vbs](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/6dec39c5070b55e6/6dec39c5070b55e66c3d20ccd47fb8315171026b0f9e1c73747f37f9ca3786ab.vbs)；[6dec39c5...zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/6dec39c5070b55e66c3d20ccd47fb8315171026b0f9e1c73747f37f9ca3786ab.zip)
