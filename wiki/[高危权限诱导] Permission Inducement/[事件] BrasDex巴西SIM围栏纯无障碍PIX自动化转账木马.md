# [事件] BrasDex 巴西 SIM 卡地理围栏纯无障碍 PIX 自动化转账木马

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2022–2024 · 巴西（硬编码校验巴西 SIM 卡，并波及澳大利亚与波兰）
* **涉事软件与样本**：`BrasDex`（`com.mydocs.documents`，伪装 `Santander Atualização` `b549733ed3b77d97c7b2f9f651f22abc4df50899c01612a28ec6809d1a2c0040`、`GoogleDocs XML APK` `7747a9912e2605b64430a27e3c5af3556c26b4cb04c7242ca4e2cad5b6b33363`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 与桌面端木马 Casbaneiro 共用投放基础设施，伪装成银行更新组件（`Santander Atualização`）或文档工具诱导受害者侧载安装；冷启动严格校验 SIM 卡归属地，非巴西 SIM 卡直接静默退出。 | **【伪装银行官方升级包名称】**<br>应用显示名：「Santander Atualização」 / 「GoogleDocs XML APK」（界面逐字原话原文未披露） |
| **2. 诱导进入/下载** | 强迫诱导开启无障碍服务权限，随后向 C2（`brasdex.com`）拉取按 Itaú、Nubank、Bradesco、CAIXA、PicPay 等各家银行定制的 JSON 格式 ATS 自动化转账脚本与钱骡 CPF/手机号。 | — |
| **3. 端内强迫交互** | 摒弃传统登录覆盖层，纯靠无障碍节点监听目标银行 App 启动，实时记录输入密码（`PW` 事件）与账户余额；一旦时机成熟，按 `stageId` 顺序匹配 `textC-Pix. Item`、`textCL-cpf` 节点，必要时调用 `template` 遮蔽屏幕。 | — |
| **4. 盗刷/收割** | 在合法银行 App 内全自动点击 PIX 转账、填入钱骡标识与金额并回填窃取密码，无需 MFA 即完成秒级资金划转。 | — |

### 汇聚信源与样本
* [ThreatFabric: BrasDex — A New Brazilian ATS Android Banker with Ties to Desktop Malware](https://www.threatfabric.com/blogs/double-trouble-in-latam)
* [Zimperium: 2023 Mobile Banking Heists Report (PDF)](https://lp.zimperium.com/hubfs/MAPS_MTD/WP/FIN/2023_Mobile_Banking_Heists_Report.pdf)

### 实测在野样本逆向剖析（直接挂载）
- [BrasDex (`com.ourselves.resort` / `3b668051`) — Auto.js引擎冷启动全屏TYPE_ACCESSIBILITY_OVERLAY与waitForEnabled(-1)死循环实测逆向](samples/[sample]%20BrasDex_com.ourselves.resort_3b668051.md)
