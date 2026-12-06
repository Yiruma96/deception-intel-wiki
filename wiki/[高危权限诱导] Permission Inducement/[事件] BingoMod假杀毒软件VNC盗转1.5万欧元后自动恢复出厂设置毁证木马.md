# [事件] BingoMod 假杀毒软件 VNC 盗转 1.5 万欧元后自动触发恢复出厂设置毁证木马

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2024–2025 · 意大利零售银行用户（单笔转账最高 15,000 欧元，内置英/意/罗三语）
* **涉事软件与样本**：`BingoMod`（伪装 `APP Protection`、`Antivirus Cleanup`、`Chrome Update` `com.djokovic.chromeupdate`、`SicurezzaWeb`、`WebSecurity` `com.ccandroid.suite`，Cleafy MD5 `8b173081ea73ee0ed223d5703bb5fcd1`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 通过短信钓鱼诱导受害者侧载伪装成杀毒清理软件或浏览器更新的 APK。 | **【以应用正常运行为由索要无障碍权限】**<br>（一手报告未披露逐字诱骗原话） |
| **2. 诱导进入/下载** | 诱导开启无障碍与设备管理员权限后自解压载荷，利用无障碍**自动点击同意 Media Projection 录屏授权弹窗**开启实时 VNC。 | — |
| **3. 端内强迫交互** | 实时记录按键、账户余额与短信 TAN 验证码，由操作员远程人工触发覆盖层并操控手机银行发起即时 SEPA 大额转账。 | — |
| **4. 盗刷/收割** | 资金到手瞬间，立即下发设备管理员 `<WIPE>` 指令擦除外部存储，并经 VNC 进入系统设置**执行完整恢复出厂设置彻底销毁取证痕迹**。 | — |

### 实测在野样本逆向剖析（直接挂载）

| 家族 / 实测包名 | SHA-256 | 深度逆向提取的诱骗话术、权限与代码特征 | 单包详情 |
| :--- | :--- | :--- | :--- |
| `BingoMod` / `p50f9cd20.pe806e63b.pe1a3069b` | `1faeeec49012ef73...` | 真机动态 UTG 实测：3 步触发无障碍 + 本地 HTML 单按钮 `Prosegui` 拒权死锁 + 泄露调试名 `AnroidRAA` + 盗刷后自动恢复出厂设置 | [查看完整逆向](./samples/%5Bsample%5D%20BingoMod_p50f9cd20.pe806e63b_1faeeec4.md) |

### 汇聚信源与样本
* [Cleafy Labs: BingoMod — The New Android RAT That Steals Money and Wipes Data (2024-07)](https://www.cleafy.com/cleafy-labs/bingomod-the-new-android-rat-that-steals-money-and-wipes-data)
