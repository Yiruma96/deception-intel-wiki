# [sample] Windows_202611_Grandoreiro_LATAMBankOverlay_331MB_WordProse_VBS_1a039072（2026-11-10 Grandoreiro 3.31 MB 英文随机词膨胀 VBS 投递实样）

* **攻击类型**：其他用户行为诱骗 · 账单编号伪装投递、海量英文词表注释膨胀与编码载荷动态执行（Initial Access / Execution / Defense Evasion）
* **活跃时间与地区**：2026-11-10 首次捕获（MalwareBazaar 归档，标签 `geo, Grandoreiro, MEX, vbs`） · 面向墨西哥及拉美区域桌面网银场景；具体受害人数与涉案金额未披露
* **涉事软件与样本**：
  * **样本文件名与形态**：原档案/MalwareBazaar 原始交付文件名 `S4KOU20250911_311503QBKAFKXP142_4192_9357-LOFQPag_9HBK2Cop.vbs`（混淆明文 VBScript，实测 `3,313,117` 字节 / `2,138` 行，含 `320` 行非注释代码）
  * **恶意家族与归属**：情报归属 `Grandoreiro`（`Grandoreiro-LATAM-Banker`）
  * **SHA-256**：`1a03907273acd3df86811911e659372e2e94d5da743a59fcec7701973ca0c933`（原始归档 ZIP SHA-256：`673ab64876ad846c949153dedc393dc4726d761a785db3bcc516368f321c1ba2`，体积 `2,149,395` 字节）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Grandoreiro-LATAM-Banker_1a03907273ac_1a03907273acd3df86811911e659372e2e94d5da743a59fcec7701973ca0c933.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Grandoreiro-LATAM-Banker_1a03907273acd3df.vbs`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：账单/参考编号命名投递与海量英文词注释膨胀

* **行为序列与强迫交互**：
  1. 据原档案元数据记录，攻击者以类似业务参考号的长文件名 `S4KOU20250911_..._9HBK2Cop.vbs` 投递脚本诱使用户双击运行。
  2. 脚本内部在 `2,138` 行中穿插超过 `1,800` 行单引号 `'` 开头的随机英文日常词注释（如 `'cotton gray onion back start sock cry...`）及符号杂波行，将短加载器体积膨胀至 `3.31 MB`，以绕过沙箱体积上限并拉低脚本熵值。
* **真实诱骗原话 / 界面文案**：

> **【伪装投递文件名（原档案元数据记录）】**
> * `"S4KOU20250911_311503QBKAFKXP142_4192_9357-LOFQPag_9HBK2Cop.vbs"`

#### 阶段 2：算术辅助解码与多段编码载荷动态分发

* **行为序列与强迫交互**：
  1. 双击运行触发 `wscript.exe` 后，脚本跳过注释行并执行约 `320` 行有效 VBScript 代码，借助算术取模辅助函数（`huafcHps`、`zOYZtRJ`、`EsdTlcuTz`、`SmzabJB`）对多段长编码字符串变量（`EuTGLcA1`、`EuTGLcA2`、`EuTGLcA5`、`EuTGLcA9`，单段长度约 `77–95 KB`）进行解码。
  2. 脚本随后通过 `GetRef("sDgXmEY")`、`Select Case`、`Execute` 与 `CreateObject` 动态调度执行流。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：下游 `Grandoreiro` 网银劫持关联与静态边界

* **行为序列与强迫交互**：
  1. 据原档案及 MalwareBazaar 家族情报标签（`geo, Grandoreiro, MEX, vbs`），该 VBS 投递器用于拉取部署面向拉美/全球网银会话实施桌面全屏覆盖劫持的 `Grandoreiro` 木马。
  2. 静态分析边界说明：本地 `3.31 MB` `.vbs` 仅证实英文词表膨胀、分段编码变量与动态 `GetRef`/`Execute` 分发框架，脚本自身不含明文下载 URL、密码输入框或覆盖层界面代码，实际远端载荷需解码内嵌数据或动态运行后方能进一步核验。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **英文词表膨胀与动态分发框架（提取自本地实样 `1a039072...vbs`，仅列非可运行脱敏骨架）**：
```vbscript
uAOvjrYZ="*?[<]\_="
'cotton gray onion back start sock cry engineer fashion credit ... (海量英文随机词填充注释)
'bd&)B1XhkNH8T0cXPcJkkAvbvSQYRAUT$cU!vkR)... (随机符号杂波注释)
Function huafcHps(svsSNss) : ... : End Function
Function zOYZtRJ(yfBhtBJ) : ... : End Function
' 多段长编码负载变量: EuTGLcA1 (95,582 B), EuTGLcA9 (86,758 B), EuTGLcA2 (78,640 B), EuTGLcA5 (77,418 B)
Set zEYkuHG = GetRef("sDgXmEY")
Select Case GdkDvGdS : Case 1 : zEYkuHG ... : End Select
' 脚本末尾调用 KFcAsnQiR 并结合 CreateObject / Execute 激活解码载荷
```
* **对抗架构与防御缓解**：
  * **架构原理**：使用大容量自然语言英文单词注释伪造正常文本统计特征并突破沙箱扫描体积阈值，将核心负载切片封装并借助 `GetRef`/`Execute` 延迟解析。
  * **防御缓解措施**：限制终端 `.vbs` 文件默认关联 `wscript.exe`；静态检测阶段预先剥离 `'` 注释行与无效文本，聚焦大段编码字面量、`GetRef`/`Execute` 动态执行及 `CreateObject` COM 调用链。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案依据原样本档案记录及本地归档实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/1a03907273acd3df86811911e659372e2e94d5da743a59fcec7701973ca0c933/](https://bazaar.abuse.ch/sample/1a03907273acd3df86811911e659372e2e94d5da743a59fcec7701973ca0c933/)（来源池：`live_malwarebazaar` · 原始交付名 `S4KOU20250911_311503QBKAFKXP142_4192_9357-LOFQPag_9HBK2Cop.vbs` · 归档 ZIP SHA-256：`673ab64876ad846c949153dedc393dc4726d761a785db3bcc516368f321c1ba2`）
  * **SHA-256**：`1a03907273acd3df86811911e659372e2e94d5da743a59fcec7701973ca0c933`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Grandoreiro-LATAM-Banker_1a03907273ac_1a03907273acd3df86811911e659372e2e94d5da743a59fcec7701973ca0c933.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Grandoreiro-LATAM-Banker_1a03907273acd3df.vbs`
  * **本地历史归档路径**：[1a03907273acd3df86811911e659372e2e94d5da743a59fcec7701973ca0c933.vbs](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/1a03907273acd3df/1a03907273acd3df86811911e659372e2e94d5da743a59fcec7701973ca0c933.vbs)
