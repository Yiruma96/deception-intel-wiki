# [事件] GoatRAT 伪装 Nubank 安全模块黑幕遮蔽 PIX 自动转账木马

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2023–2024 · 巴西（精准针对 Nubank、Banco Inter、PagBank 用户）
* **涉事软件与样本**：`GoatRAT`（伪装名 `Módulo de Segurança`，分发包 `apk20.apk`，SHA-256 `6583a9b6b83738e0bf2a261fc04483e18772da3241e467fdef37a8e27b1869a7`，C2 `api.goatrat.com:3008`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 通过短链（如 `bit.ly/nubankmodulo`）诱导巴西网银用户侧载伪装成 Nubank 银行安全模块的 `apk20.apk`。 | **【伪装银行安全组件名】**<br>应用标签：「Módulo de Segurança」（权限引导页逐字原话原文未披露） |
| **2. 诱导进入/下载** | 不申请短信读取权限，集中诱导受害者授予「无障碍服务」与「悬浮窗（Overlay）」两项核心权限，启动后台服务向 C2 拉取攻击者 PIX 收款密钥。 | — |
| **3. 端内强迫交互** | 监听前台包名命中 Nubank、Banco Inter 或 PagBank 后，瞬间绘制伪造银行遮蔽黑幕完全盖住真实界面；后台遍历无障碍 UI 树定位葡语输入项 `CPF, CNPJ, celular, e-mail ou aleatória` 与金额框 `0,00`。 | — |
| **4. 盗刷/收割** | 自动填入攻击者 PIX Key 与转账金额，精准点击 `Pagar` 与 `CONFIRMAR` 完成自动化转账后撤除遮蔽窗口。 | — |

### 汇聚信源与样本
* [Cyble: GoatRAT — Android Banking Trojan Variant Targeting Brazilian Banks](https://cyble.com/blog/goatrat-android-banking-trojan-variant-targeting-brazilian-banks/)
* [Zimperium: 2023 Mobile Banking Heists Report (PDF)](https://lp.zimperium.com/hubfs/MAPS_MTD/WP/FIN/2023_Mobile_Banking_Heists_Report.pdf)
