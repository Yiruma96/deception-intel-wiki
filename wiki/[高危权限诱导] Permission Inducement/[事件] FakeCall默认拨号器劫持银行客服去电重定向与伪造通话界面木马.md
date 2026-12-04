# [事件] FakeCall 默认拨号器劫持银行客服去电重定向与伪造通话界面木马

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2024–2026 · 韩国与东亚金融用户（监控韩国 SKT 拨号器 `com.skt.prod.dialer` 并向多国扩展）
* **涉事软件与样本**：`FakeCall`（仿冒韩国及各国银行客户端、历史关联包名 `com.secure.assistant`、仿冒原生 `com.android.dialer` 通话界面的 13 个 APK 与 2 个动态 DEX）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 通过低息贷款或账户异常钓鱼短信/网页诱导受害者侧载一阶段 Dropper APK，释放并隐藏二阶段核心载荷图标。 | **【假银行贷款与客服核验诱导】**<br>（Zimperium 报告未公布逐字语音或短信原话） |
| **2. 诱导进入/下载** | 强迫诱导受害者将其设为系统**默认电话应用（Default Dialer）**，并滥用无障碍服务自动点击同意后续系统权限弹窗。 | — |
| **3. 端内强迫交互** | 持续监听所有外呼意图：当受害者主动拨打银行官方客服热线核实时，木马**静默改号将来电重定向至诈骗团伙坐席，同时在屏幕上渲染显示真实银行官方号码的伪造通话界面**。 | — |
| **4. 盗刷/收割** | 假银行坐席配合 Vishing 话术套取银行卡密码与验证码，同时通过 C2 指令窃取短信、通讯录、相册并远程录屏模拟点击盗转资金。 | — |

### 汇聚信源与样本
* [Zimperium zLabs: Mishing in Motion — Uncovering the Evolving Functionality of FakeCall Malware (2024-10-30)](https://zimperium.com/blog/mishing-in-motion-uncovering-the-evolving-functionality-of-fakecall-malware)
* [Zimperium: 2026 Mobile Banking Heist Report (PDF)](https://lp.zimperium.com/hubfs/MAPS/REPORT/FIN/2026%20Mobile%20Banking%20%20Report.pdf)
