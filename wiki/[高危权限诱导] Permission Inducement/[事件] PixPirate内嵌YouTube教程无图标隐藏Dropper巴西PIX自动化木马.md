# [事件] PixPirate 内嵌 YouTube 教程无图标隐藏 Dropper 巴西与印度 PIX 自动化木马

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2023–2024 · 巴西（约 70% 感染）与印度（近 20% 感染），波及意大利与墨西哥
* **涉事软件与样本**：`PixPirate`（Downloader `1196c9f7102224eb1334cef1b0b1eab070adb3826b714c5ebc932b0e19bffc55`、无图标隐身 Droppee `d723248b05b8719d5df686663c47d5789c323d04cd74b7d4629a1a1895e8f69a`、拉起 Action `com.ticket.stage.Service`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 经钓鱼短信或被控 WhatsApp 好友群发诱导侧载银行认证应用 Downloader，并内嵌伪装成金融教程的 YouTube 视频手把手指导安装。 | **【伪装银行认证更新与视频教程引导】**<br>（一手报告未披露逐字诱骗原话） |
| **2. 诱导进入/下载** | 以“应用更新”诱骗开启未知来源安装权限，释放**完全无桌面图标**的 Droppee 并通过自定义 Action 隐身启动。 | — |
| **3. 端内强迫交互** | 诱导开启无障碍服务后立即启用反卸载保护、键盘记录、短信拦截删除与全屏遮罩隐藏屏幕操作。 | — |
| **4. 盗刷/收割** | 驱动 ATS 自动篡改并完成巴西 PIX 即时转账，同时自动操控受害者 WhatsApp 向通讯录全部好友与群组转发钓鱼链。 | — |

### 汇聚信源与样本
* [IBM Trusteer: What's Up India? PixPirate Is Back and Spreading via WhatsApp](https://www.ibm.com/think/insights/pixpirate-back-spreading-via-whatsapp)
* [Cleafy Labs: PixPirate — A New Brazilian Banking Trojan](https://www.cleafy.com/cleafy-labs/pixpirate-a-new-brazilian-banking-trojan)
