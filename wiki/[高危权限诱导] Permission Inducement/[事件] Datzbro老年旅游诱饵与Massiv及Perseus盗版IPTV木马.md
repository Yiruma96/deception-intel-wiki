# [事件] Datzbro 老年旅游诱饵与 Massiv、Perseus 盗版球赛 IPTV 木马

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2025–2026 · 澳洲、新加坡、马来西亚、英国、西班牙、意大利及土耳其（Android）
* **涉事软件与样本**：Datzbro RAT（含中文调试符与构建器流出）、Massiv（IPTV 伪装设备接管木马）、Perseus（基于 Phoenix/Cerberus 演进的记事记录型 DTO 木马，常由 Zombinder 捆绑于盗版体育直播 App）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | • **Datzbro 老年社交线**：在 Facebook 批量建立由 AI 生成配图的「中老年活力旅游团 / 舞蹈聚会（active senior trips）」兴趣小组，吸引澳大利亚、新马、英加等地老年人留言报名；<br>• **Massiv / Perseus 免费球赛线**：借欧冠决赛、世界杯等热门赛事，通过免费盗版体育直播搜索页推广非官方 IPTV 电视直播应用。 | **【社交活动诱惑 / 免费赛事直播】**<br>以报名线下老年旅游活动或免费观看高清足球赛事直播为诱饵吸引目标。 |
| **2. 诱导进入/下载** | • Datzbro 诈骗客服通过 Messenger 或 WhatsApp 私信受害老人，发送侧载链接要求下载指定「活动报名/会员 App」；<br>• Massiv 与 Perseus 利用 Zombinder 将木马捆绑在真实可用的第三方 IPTV 播放器 APK 中，降低用户对侧载安装的戒心。 | — |
| **3. 端内强迫交互** | 应用安装后结合 Zombinder 解包机制绕过 Android 13+ 受限设置拦截，弹出伪装成播放器解码组件或活动签到所需的系统权限引导框，强迫开启无障碍服务（Accessibility Service）。 | **【功能解锁与组件伪装】**<br>诱导开启无障碍服务以「正常加载直播频道」或「完成活动注册」。 |
| **4. 盗刷/收割** | 获授无障碍后，Datzbro、Massiv 与 Perseus 通过半透明/黑屏遮罩隐藏屏幕动态，实时记录锁屏密码、银行登录输入与备忘录敏感信息（Perseus 专门抓取记事数据），并由攻击者远程接管手机操作银行 App 完成盗转。 | — |

### 汇聚信源与样本
* [ThreatFabric: Datzbro — RAT Hiding Behind Senior Travel Scams (2025-09-30)](https://www.threatfabric.com/blogs/datzbro-rat-hiding-behind-senior-travel-scams)
* [ThreatFabric: Massiv — When Your IPTV App Terminates Your Savings (2026-02-19)](https://www.threatfabric.com/blogs/massiv-when-your-iptv-app-terminates-your-savings)
* [ThreatFabric: Perseus — DTO Malware That Takes Notes (2026-03-19)](https://www.threatfabric.com/blogs/perseus-dto-malware-that-takes-notes)
* [ThreatFabric: Own Goal? Piracy as an Attack Vector to Target Football Fans (2026-06-04)](https://www.threatfabric.com/blogs/own-goal-piracy-as-an-attack-vector-to-target-football-fans)
